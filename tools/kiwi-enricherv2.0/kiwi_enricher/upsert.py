#!/usr/bin/env python3
"""upsert.py — execute process_kiwi's emitted v1.4 merge SQL against treverra-dev.

The SQL itself is produced verbatim by skills/.../process_kiwi.py (the parity
contract: INSERT … ON CONFLICT … DO UPDATE with the union/dedup/5-day-TTL merge,
two region rows per destination, $cj$ dollar-quoted JSON, RETURNING cache_key/rc/
is_insert). This module only ships it to Postgres via psycopg2.

Connection: SUPABASE_DEV_DB_URL (the Supabase session-pooler URI). The service-role
key cannot open a PG socket, so this DSN is required for --execute.

HARD GUARDS:
  - dev only: the DSN must contain the dev project ref or we refuse to connect.
  - the DSN is NEVER printed or logged (not in errors, not in summaries).
  - --dry-run is the default everywhere; --execute must be explicit.
"""
import argparse
import os
import sys

from . import cache_api, config

DSN_ENV = "SUPABASE_DEV_DB_URL"

# v2.0 post-run cleanup: once ALL upserts in a run succeed (and only with
# --execute), expired kiwi-sourced cache rows are deleted on the same
# dev-ref-guarded connection. Skipped entirely if any upsert failed.
CLEANUP_SQL = (
    "DELETE FROM search_cache "
    "WHERE results @> '[{\"source\":\"kiwi\"}]'::jsonb "
    "AND window_end < current_date;"
)


class UpsertError(Exception):
    pass


def _password_of(dsn):
    """Extract the literal password from a postgres URI (no decoding). For guards only."""
    try:
        userinfo = dsn.split("://", 1)[1].rsplit("@", 1)[0]
        return userinfo.split(":", 1)[1] if ":" in userinfo else ""
    except (IndexError, ValueError):
        return ""


def get_dsn(env=None, dev_ref=None):
    """Fetch + dev-guard the DSN. Returns the DSN string (caller must not log it)."""
    env = env or os.environ
    dsn = env.get(DSN_ENV)
    if not dsn:
        raise UpsertError(
            f"{DSN_ENV} not set — required for --execute. It is the Supabase "
            "session-pooler URI (dashboard → Connect). The service-role key cannot "
            "drive psycopg2."
        )
    pw = _password_of(dsn)
    if pw.startswith("[") and pw.endswith("]") and "PASSWORD" in pw.upper():
        raise UpsertError(
            f"{DSN_ENV} still contains the dashboard placeholder password "
            "(e.g. [YOUR-PASSWORD]). Substitute the real DB password from "
            "Supabase → Project Settings → Database."
        )
    if dev_ref and dev_ref not in dsn:
        # Dev-only hard guard. We do NOT echo the DSN in the message.
        raise UpsertError(
            f"refusing to connect: {DSN_ENV} does not reference the dev project "
            f"({dev_ref}). This service writes to treverra-dev ONLY."
        )
    return dsn


def dsn_to_kwargs(dsn):
    """Parse a postgres:// URI into psycopg2 connect kwargs.

    The password is taken LITERALLY (not percent-decoded), so a dashboard password
    containing URL-reserved chars works without the user having to encode it. Other
    components are percent-decoded per URI rules.
    """
    if not (dsn.startswith("postgres://") or dsn.startswith("postgresql://")):
        return {"dsn": dsn}  # assume a libpq keyword/value string
    from urllib.parse import unquote
    rest = dsn.split("://", 1)[1]
    userinfo, hostpart = rest.rsplit("@", 1)
    user, password = (userinfo.split(":", 1) + [None])[:2]
    hostport, _, dbq = hostpart.partition("/")
    dbname, _, query = dbq.partition("?")
    host, _, port = hostport.partition(":")
    kw = {"host": host, "user": unquote(user)}
    if password is not None:
        kw["password"] = password  # literal — see docstring
    if port:
        kw["port"] = port
    if dbname:
        kw["dbname"] = unquote(dbname)
    for kv in query.split("&"):
        if "=" in kv:
            k, v = kv.split("=", 1)
            kw[k] = unquote(v)
    return kw


def execute_sql_files(sql_paths, dsn, log=None, cleanup=False):
    """Run each SQL file (one INSERT…ON CONFLICT statement) in its own commit.

    Stops at the first failing file (matches the skill's stop-on-error runbook).
    Returns (results, deleted_expired): results is a list of
    {file, rows:[(cache_key, rc, is_insert), ...]} for successes; deleted_expired
    is the CLEANUP_SQL rowcount (None when cleanup is off or skipped).
    Raises UpsertError on the first failure, carrying the partial results —
    cleanup NEVER runs unless every file succeeded.
    """
    import psycopg2  # imported lazily so --dry-run needs no driver

    log = log or (lambda m: None)
    done = []
    conn = None
    try:
        try:
            conn = psycopg2.connect(connect_timeout=30, **dsn_to_kwargs(dsn))
        except Exception as e:
            # psycopg2's auth/host error text is host/user/db only (no password),
            # so it's safe to surface — it makes misconfig diagnosable.
            raise UpsertError(f"psycopg2 connect failed: {type(e).__name__}: {e}") from None
        for path in sql_paths:
            with open(path, "r", encoding="utf-8") as f:
                sql = f.read()
            try:
                with conn.cursor() as cur:
                    cur.execute(sql)
                    rows = cur.fetchall() if cur.description else []
                conn.commit()
            except Exception as e:
                conn.rollback()
                err = UpsertError(f"{os.path.basename(path)}: execute failed: {type(e).__name__}: {e}")
                err.done = done
                raise err
            done.append({"file": path, "rows": rows})
            summary = ", ".join(f"{r[0]}→{r[1]}rows{'(ins)' if r[2] else '(upd)'}" for r in rows)
            log(f"upserted {os.path.basename(path)}: {summary}")
        deleted = None
        if cleanup:
            # All upserts succeeded — sweep expired kiwi rows on the same conn.
            try:
                with conn.cursor() as cur:
                    cur.execute(CLEANUP_SQL)
                    deleted = cur.rowcount
                conn.commit()
                log(f"cleanup: deleted {deleted} expired kiwi cache row(s)")
            except Exception as e:
                conn.rollback()
                raise UpsertError(
                    f"cleanup delete failed (all upserts committed): {type(e).__name__}: {e}"
                ) from None
        return done, deleted
    finally:
        if conn is not None:
            conn.close()


def run(sql_paths, env=None, dev_ref=None, dry_run=True, log=None):
    """Dry-run prints each SQL file; --execute ships them. Returns a result dict."""
    log = log or (lambda m: print(f"[upsert] {m}", file=sys.stderr))
    sql_paths = [p for p in sql_paths if os.path.isfile(p)]
    if not sql_paths:
        log("no SQL files to process")
        return {"executed": False, "files": [], "results": [], "deleted_expired": None}

    if dry_run:
        total_bytes = 0
        for p in sql_paths:
            size = os.path.getsize(p)
            total_bytes += size
            log(f"DRY-RUN would execute {os.path.basename(p)} ({size} bytes)")
        log(f"DRY-RUN: {len(sql_paths)} SQL file(s), {total_bytes} bytes total — nothing written")
        log("DRY-RUN: would also delete expired kiwi rows (window_end < current_date)")
        return {"executed": False, "files": sql_paths, "results": [], "deleted_expired": None}

    dsn = get_dsn(env=env, dev_ref=dev_ref)
    results, deleted = execute_sql_files(sql_paths, dsn, log=log, cleanup=True)
    return {"executed": True, "files": sql_paths, "results": results,
            "deleted_expired": deleted}


def main(argv=None):
    ap = argparse.ArgumentParser(description="Execute process_kiwi's emitted merge SQL (dev only)")
    ap.add_argument("sql", nargs="*", help="SQL file paths (or use --sql-dir)")
    ap.add_argument("--sql-dir", help="directory to glob upsert_*.sql from")
    ap.add_argument("--execute", action="store_true", help="actually run (default is --dry-run)")
    ap.add_argument("--env", default=os.path.join(config.ROOT, ".env"))
    args = ap.parse_args(argv)

    cfg = config.load()
    env = dict(cache_api.load_dotenv(args.env))
    env.update(os.environ)

    sql_paths = list(args.sql)
    if args.sql_dir:
        import glob
        sql_paths += sorted(glob.glob(os.path.join(args.sql_dir, "**", "upsert_*.sql"), recursive=True))

    try:
        run(sql_paths, env=env, dev_ref=cfg.dev_project_ref, dry_run=not args.execute)
        return 0
    except UpsertError as e:
        print(f"ERROR: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
