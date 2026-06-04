#!/usr/bin/env python3
"""orchestrate.py — kiwi-enricher main.

M2 scope: parse config + corridors → compute window → staleness self-gate →
fire 3 calls per (origin × selected corridor) with good-citizen pacing → results
to disk + per-origin manifests (the input process_kiwi.py consumes in M3).

Modes:
  --plan                 gate decision per corridor with reasons; NO calls, NO writes.
                         (--cache-snapshot FILE plans offline from a freshness JSON.)
  --corridor IATA        manual one-off: bypass the gate, run exactly this corridor live.
  (default / --run)      gate → fire calls for every REFRESH corridor.

Good-citizen policy: concurrency <= config.concurrency, 1–2s jitter between calls,
client-level backoff on 429/5xx, abort the whole run after N consecutive failures.

HARD GUARD: this milestone never writes to Supabase. The normalize+upsert path is M3.
"""
import argparse
import datetime
import json
import os
import queue
import subprocess
import sys
import threading
from concurrent.futures import ThreadPoolExecutor, as_completed

from . import cache_api, config, gate, upsert
from .mcp_client import KiwiMCPClient, MCPError, ContractError
from .windows import compute_window

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
TREVERRA_ROOT = os.path.dirname(os.path.dirname(ROOT))  # tools/kiwi-enricher → tools → Treverra
RESULTS_DIR = os.path.join(ROOT, "results")
DEFAULT_ENV = os.path.join(ROOT, ".env")
RUNS_LOG = os.path.join(ROOT, "runs.log")

# CI-readable exit codes (documented in README). 0 = success; anything else fails CI.
EXIT_OK = 0
EXIT_USAGE = 2        # bad args / unknown corridor / missing inputs
EXIT_CONTRACT = 3     # search-flight schema drift — aborted before any calls
EXIT_RUNTIME = 4      # process_kiwi or upsert error
EXIT_ABORT = 5        # consecutive-failure ceiling hit mid-run
DEFAULT_PROCESS_KIWI = os.path.join(
    TREVERRA_ROOT, "skills", "kiwi-cache-enricher", "scripts", "process_kiwi.py"
)


def resolve_process_kiwi(env):
    """Locate the skill's process_kiwi.py (reused verbatim). Env override wins."""
    p = env.get("KIWI_PROCESS_KIWI_PATH") or DEFAULT_PROCESS_KIWI
    if not os.path.isfile(p):
        raise SystemExit(
            f"ERROR: process_kiwi.py not found at {p}. Set KIWI_PROCESS_KIWI_PATH "
            "or ensure skills/kiwi-cache-enricher/scripts/process_kiwi.py is present."
        )
    return p


class AbortRun(Exception):
    """Raised when the run hits the consecutive-failure ceiling."""


class CallSpec:
    __slots__ = ("origin_city", "origin_code", "iata", "center_idx", "center_date", "out_path")

    def __init__(self, origin_city, origin_code, iata, center_idx, center_date, out_path):
        self.origin_city = origin_city
        self.origin_code = origin_code
        self.iata = iata
        self.center_idx = center_idx
        self.center_date = center_date
        self.out_path = out_path

    @property
    def label(self):
        return f"{self.origin_code}:{self.iata}:c{self.center_idx}"


def _count_itineraries(text):
    try:
        start = min(i for i in (text.find("{"), text.find("[")) if i >= 0)
        obj, _ = json.JSONDecoder().raw_decode(text[start:])
    except (ValueError, json.JSONDecodeError):
        return None
    if isinstance(obj, list):
        return len(obj)
    if isinstance(obj, dict):
        for k in ("data", "itineraries", "results"):
            if isinstance(obj.get(k), list):
                return len(obj[k])
    return None


def _log(msg):
    print(f"[orchestrate] {msg}", file=sys.stderr)


def _looks_like_payload(path):
    """True if the file exists and its first non-space char starts a JSON value.
    Guards against stale `fetch failed` / empty stubs entering a manifest."""
    try:
        if not os.path.isfile(path) or os.path.getsize(path) == 0:
            return False
        with open(path, "r", encoding="utf-8", errors="replace") as f:
            head = f.read(64).lstrip()
        return head[:1] in ("[", "{")
    except OSError:
        return False


# --- env -------------------------------------------------------------------

def resolve_env(env_path):
    """Merge real os.environ over a .env file (real env wins)."""
    merged = dict(cache_api.load_dotenv(env_path))
    merged.update(os.environ)
    return merged


# --- gate ------------------------------------------------------------------

def fetch_freshness(cfg, env, snapshot=None):
    if snapshot:
        return gate.load_snapshot(snapshot)
    url = env.get("SUPABASE_DEV_URL")
    key = env.get("SUPABASE_DEV_SERVICE_ROLE_KEY")
    if not url or not key:
        raise SystemExit(
            "ERROR: SUPABASE_DEV_URL / SUPABASE_DEV_SERVICE_ROLE_KEY not set "
            "(needed for the live gate). Provide them via .env or --cache-snapshot."
        )
    return cache_api.newest_na_updated_at(url, key, timeout=cfg.timeout_seconds)


def print_plan(cfg, window, decisions):
    print(f"=== kiwi-enricher plan — {datetime.date.today().isoformat()} ===")
    print(f"window T={window.target.isoformat()}  bucket={window.bucket}  "
          f"centers={[c.isoformat() for c in window.centers]}  flex=±{cfg.flex}")
    print(f"cadence={cfg.cadence_days}d  origins={cfg.origins}")
    print(f"{'IATA':<5} {'ACTION':<8} {'AGE':>7}  REASON")
    refresh = 0
    for d in decisions:
        age = "    -  " if d.age_days is None else f"{d.age_days:6.1f}d"
        print(f"{d.iata:<5} {d.action:<8} {age}  {d.reason}")
        if d.should_refresh:
            refresh += 1
    print(f"---  {refresh}/{len(decisions)} corridors selected for refresh")


# --- call firing -----------------------------------------------------------

def build_specs_and_manifests(cfg, window, corridors, run_dir):
    """Build the flat CallSpec list + one manifest dict per origin."""
    specs = []
    manifests = {}
    for origin_city in cfg.origins:
        code = cfg.origin_code(origin_city)
        odir = os.path.join(run_dir, code)
        raw_dir = os.path.join(odir, "raw")
        os.makedirs(raw_dir, exist_ok=True)
        dests = []
        for c in corridors:
            files = []
            for idx, center in enumerate(window.centers):
                p = os.path.join(raw_dir, f"{c.iata.lower()}_c{idx}.txt")
                files.append(p)
                specs.append(CallSpec(origin_city, code, c.iata, idx, center, p))
            dests.append({"dest": c.iata, "files": files})
        manifests[code] = {
            "prefix": code,
            "origin_city": origin_city,
            "window_start": window.window_start_iso,
            "window_end": window.window_end_iso,
            "origins": cfg.origin_iata_gate(origin_city),
            "destinations": dests,
            "out_dir": odir,
        }
    return specs, manifests


def _default_client_factory(cfg):
    return KiwiMCPClient(
        timeout=cfg.timeout_seconds,
        max_retries=cfg.max_retries,
        jitter_range=cfg.jitter_seconds,
    )


def fire_calls(cfg, window, specs, client_factory=None):
    """Fire all CallSpecs with bounded concurrency, jitter, and abort policy.

    Returns (results, stats). results maps out_path → itinerary count.
    Raises AbortRun on the consecutive-failure ceiling, ContractError on schema drift.
    client_factory(cfg)→client is injectable for tests.
    """
    factory = client_factory or _default_client_factory
    n = cfg.concurrency
    clients = []
    for i in range(n):
        c = factory(cfg)
        if i == 0:
            info, _tools, h = c.connect_and_verify()  # contract gate (aborts on drift)
            srv = info.get("serverInfo", {}) if isinstance(info, dict) else {}
            _log(f"contract OK (hash {h[:12]}…)  server={srv.get('name')} v{srv.get('version')}")
        else:
            c.initialize()
            c.initialized()
        clients.append(c)

    pool = queue.Queue()
    for c in clients:
        pool.put(c)

    abort = threading.Event()
    lock = threading.Lock()
    stats = {"ok": 0, "fail": 0, "consec": 0, "skipped": 0}
    results = {}

    def work(spec):
        if abort.is_set():
            return spec, None, "aborted"
        client = pool.get()
        try:
            client.jitter_sleep()
            text = client.search_flight_text(
                spec.origin_city, spec.iata, spec.center_date,
                flex=cfg.flex, curr=cfg.curr, sort=cfg.sort,
            )
            with open(spec.out_path, "w", encoding="utf-8") as f:
                f.write(text)
            return spec, _count_itineraries(text), None
        except (MCPError, OSError) as e:
            # Remove any stale payload at this path so a prior run's bad file
            # can't survive into the manifest as a "complete" dest.
            try:
                if os.path.exists(spec.out_path):
                    os.remove(spec.out_path)
            except OSError:
                pass
            return spec, None, str(e)
        finally:
            pool.put(client)

    with ThreadPoolExecutor(max_workers=n) as ex:
        futs = [ex.submit(work, s) for s in specs]
        for fut in as_completed(futs):
            spec, n_itin, err = fut.result()
            with lock:
                if err == "aborted":
                    stats["skipped"] += 1
                elif err:
                    stats["fail"] += 1
                    stats["consec"] += 1
                    _log(f"FAIL {spec.label}: {err}")
                    if stats["consec"] >= cfg.consecutive_failure_abort and not abort.is_set():
                        abort.set()
                        _log(f"ABORT: {stats['consec']} consecutive failures")
                else:
                    stats["ok"] += 1
                    stats["consec"] = 0
                    results[spec.out_path] = n_itin
                    _log(f"ok   {spec.label}  itineraries={n_itin}")

    if abort.is_set():
        err = AbortRun(
            f"aborted after {cfg.consecutive_failure_abort} consecutive failures "
            f"(ok={stats['ok']} fail={stats['fail']} skipped={stats['skipped']})"
        )
        err.stats = stats
        err.results = results
        raise err
    return results, stats


def write_manifests(manifests, results):
    """Write each origin's manifest.json, pruning dests whose 3 files weren't all written."""
    written = []
    for code, man in manifests.items():
        kept = []
        for d in man["destinations"]:
            if all(_looks_like_payload(f) for f in d["files"]):
                kept.append(d)
            else:
                _log(f"manifest {code}: dropping {d['dest']} (incomplete/invalid files)")
        out = dict(man)
        out["destinations"] = kept
        path = os.path.join(man["out_dir"], "manifest.json")
        with open(path, "w", encoding="utf-8") as f:
            json.dump(out, f, indent=2)
        written.append({"code": code, "path": path, "out_dir": man["out_dir"],
                        "n_dests": len(kept), "dests": [d["dest"] for d in kept]})
    return written


# --- normalize (process_kiwi, verbatim) + upsert ---------------------------

def run_process_kiwi(process_kiwi_path, manifest_path, out_dir, dests):
    """Invoke the skill's process_kiwi.py via its CLI (verbatim reuse).

    Returns (stdout, sql_paths) for THIS run's dests only — we derive the SQL
    paths from the manifest's dests rather than globbing, so stale upsert_*.sql
    from earlier corridors in the same (shared) window run-dir are never re-run.
    Raises RuntimeError on nonzero exit.
    """
    proc = subprocess.run(
        [sys.executable, process_kiwi_path, "--manifest", manifest_path, "--out-dir", out_dir],
        capture_output=True, text=True,
    )
    if proc.returncode != 0:
        raise RuntimeError(
            f"process_kiwi.py exit {proc.returncode}: {proc.stderr.strip() or proc.stdout.strip()}"
        )
    sql_paths = [os.path.join(out_dir, f"upsert_{d.lower()}.sql") for d in dests]
    sql_paths = [p for p in sql_paths if os.path.isfile(p)]
    return proc.stdout, sql_paths


def process_and_upsert(cfg, written, env, dry_run, process_kiwi_path):
    """Run process_kiwi over each origin's manifest, then dry-run/execute the SQL."""
    all_sql = []
    for w in written:
        if w["n_dests"] == 0:
            _log(f"process_kiwi[{w['code']}]: no dests, skipping")
            continue
        stdout, sql_paths = run_process_kiwi(process_kiwi_path, w["path"], w["out_dir"], w["dests"])
        print(stdout, end="")  # process_kiwi's own per-dest summary table
        all_sql.extend(sql_paths)
        _log(f"process_kiwi[{w['code']}]: {len(sql_paths)} SQL file(s) emitted")

    if not all_sql:
        _log("no SQL emitted — nothing to upsert")
        return {"sql_files": [], "executed": False, "results": []}

    res = upsert.run(all_sql, env=env, dev_ref=cfg.dev_project_ref, dry_run=dry_run, log=_log)
    return {"sql_files": all_sql, "executed": res["executed"], "results": res["results"]}


def run_corridors(cfg, window, corridors, run_dir):
    """Fire calls for the given corridors and write manifests. Returns a summary."""
    os.makedirs(run_dir, exist_ok=True)
    specs, manifests = build_specs_and_manifests(cfg, window, corridors, run_dir)
    _log(f"firing {len(specs)} calls "
         f"({len(corridors)} corridors × {len(cfg.origins)} origins × {len(window.centers)} centers), "
         f"concurrency={cfg.concurrency}")
    aborted = False
    try:
        results, stats = fire_calls(cfg, window, specs)
    except AbortRun as e:
        _log(str(e))
        aborted = True
        results = getattr(e, "results", {})
        stats = getattr(e, "stats",
                        {"ok": 0, "fail": 0, "consec": cfg.consecutive_failure_abort, "skipped": 0})
    written = write_manifests(manifests, results)
    requested = [c.iata for c in corridors]
    ok = sorted({d for w in written for d in w["dests"]})
    failed = [c for c in requested if c not in ok]
    return {
        "run_dir": run_dir,
        "corridors": requested,
        "ok_corridors": ok,
        "failed_corridors": failed,
        "calls_fired": len(specs),
        "stats": stats,
        "manifests": written,
        "aborted": aborted,
    }


def append_runs_log(summary, upsert_result, dry_run):
    """One line per run: timestamp, corridors ok/failed, rows upserted, status."""
    ts = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    rows = sum(r[1] for f in upsert_result.get("results", []) for r in f["rows"])
    if summary["aborted"]:
        status = "ABORTED"
    elif dry_run:
        status = "DRYRUN"
    elif summary["failed_corridors"]:
        status = "PARTIAL"
    else:
        status = "OK"
    ok = ",".join(summary["ok_corridors"]) or "-"
    failed = ",".join(summary["failed_corridors"]) or "-"
    line = (f"{ts} status={status} "
            f"corridors={len(summary['corridors'])} ok={ok} failed={failed} "
            f"calls={summary['calls_fired']} "
            f"call_ok={summary['stats']['ok']} call_fail={summary['stats']['fail']} "
            f"rows_upserted={rows if upsert_result.get('executed') else 0} "
            f"run_dir={os.path.basename(summary['run_dir'])}\n")
    with open(RUNS_LOG, "a", encoding="utf-8") as f:
        f.write(line)
    return line.strip()


# --- CLI -------------------------------------------------------------------

def main(argv=None):
    ap = argparse.ArgumentParser(description="kiwi-enricher orchestrator")
    ap.add_argument("--plan", action="store_true", help="print gate decisions; no calls, no writes")
    ap.add_argument("--corridor", metavar="IATA", help="run exactly one corridor live, bypassing the gate")
    ap.add_argument("--cache-snapshot", metavar="FILE", help="plan offline from a freshness JSON snapshot")
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--dry-run", dest="dry_run", action="store_true", default=True,
                      help="emit SQL to disk + summary, do NOT write to Supabase (default)")
    mode.add_argument("--execute", dest="dry_run", action="store_false",
                      help="execute the emitted SQL against treverra-dev (requires SUPABASE_DEV_DB_URL)")
    ap.add_argument("--config", default=config.DEFAULT_CONFIG)
    ap.add_argument("--corridors", default=config.DEFAULT_CORRIDORS)
    ap.add_argument("--env", default=DEFAULT_ENV)
    ap.add_argument("--run-dir", default=None, help="override the run output directory")
    args = ap.parse_args(argv)

    cfg = config.load(args.config, args.corridors)
    window = compute_window(cfg)
    env = resolve_env(args.env)

    # --- plan-only ---
    if args.plan:
        freshness = fetch_freshness(cfg, env, snapshot=args.cache_snapshot)
        decisions = gate.plan(cfg.corridors, freshness, gate.now_utc(), cfg.cadence_days)
        print_plan(cfg, window, decisions)
        return 0

    process_kiwi_path = resolve_process_kiwi(env)
    run_dir = args.run_dir or os.path.join(RESULTS_DIR, f"run_{window.bucket}")

    # --- single corridor (manual override; no gate read) ---
    if args.corridor:
        c = cfg.corridor(args.corridor)
        if c is None:
            print(f"ERROR: {args.corridor} not in corridors.md", file=sys.stderr)
            return EXIT_USAGE
        selected = [c]
    else:
        # --- full self-gated run ---
        freshness = fetch_freshness(cfg, env, snapshot=args.cache_snapshot)
        decisions = gate.plan(cfg.corridors, freshness, gate.now_utc(), cfg.cadence_days)
        print_plan(cfg, window, decisions)
        selected = [cfg.corridor(d.iata) for d in decisions if d.should_refresh]
        if not selected:
            _log("nothing stale — no calls fired")
            return EXIT_OK

    try:
        summary = run_corridors(cfg, window, selected, run_dir)
    except ContractError as e:
        print(f"CONTRACT ABORT: {e}", file=sys.stderr)
        return EXIT_CONTRACT
    except MCPError as e:
        print(f"MCP INIT ERROR (no calls made): {e}", file=sys.stderr)
        return EXIT_RUNTIME

    rc = EXIT_OK
    upsert_result = {"sql_files": [], "executed": False, "results": []}
    try:
        upsert_result = process_and_upsert(
            cfg, summary["manifests"], env, args.dry_run, process_kiwi_path
        )
    except (RuntimeError, upsert.UpsertError) as e:
        print(f"PROCESS/UPSERT ERROR: {e}", file=sys.stderr)
        rc = EXIT_RUNTIME

    _report(summary, upsert_result)
    log_line = append_runs_log(summary, upsert_result, args.dry_run)
    _log(f"runs.log << {log_line}")

    if summary["aborted"]:
        return EXIT_ABORT
    # A partial run (some corridors dropped, but no abort) stays GREEN: the
    # self-gate retries those corridors tomorrow. Only systemic failures fail CI.
    return rc


def _report(summary, upsert_result):
    s = summary["stats"]
    print(f"=== run summary — {os.path.basename(summary['run_dir'])} ===")
    print(f"corridors: {summary['corridors']}")
    print(f"calls fired: {summary['calls_fired']}  ok={s['ok']} fail={s['fail']} skipped={s['skipped']}")
    for w in summary["manifests"]:
        print(f"manifest[{w['code']}]: {w['n_dests']} dests {w['dests']} → {w['path']}")
    n_sql = len(upsert_result["sql_files"])
    if upsert_result["executed"]:
        rows = [r for f in upsert_result["results"] for r in f["rows"]]
        print(f"upsert: EXECUTED {n_sql} SQL file(s), {len(rows)} cache rows written")
        for r in rows:
            print(f"   {r[0]}  rc={r[1]}  {'insert' if r[2] else 'update'}")
    else:
        print(f"upsert: DRY-RUN — {n_sql} SQL file(s) on disk, nothing written")
    if summary["aborted"]:
        print("STATUS: ABORTED (consecutive-failure ceiling)")


if __name__ == "__main__":
    sys.exit(main())
