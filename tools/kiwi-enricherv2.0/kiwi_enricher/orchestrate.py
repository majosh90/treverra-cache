#!/usr/bin/env python3
"""orchestrate.py — kiwi-enricher v2.0 main.

Two phases per run:
  Phase A — FAN-OUT (Tier 1, EVERY run, no staleness gate): one anchor-indexed
            7-day window per day (windows.compute_fanout_window), ONE call per
            (origin IATA × Tier 1 corridor) at the single window center.
            Origin ramp: the first `ramp_days_8_origins` days after the anchor
            use only the first 8 of fanout.origins_iata, then all 15.
  Phase B — LEGACY SWEEP (Tier 2): the v1 behavior unchanged — staleness
            self-gate, city origins, 3 centers, T+56 window.

Modes:
  --plan                 fan-out window summary + Tier 2 gate decisions; NO calls,
                         NO writes. The only mode that tolerates a SET-ON-GO-LIVE
                         anchor. (--cache-snapshot FILE plans offline.)
  --corridor IATA        manual one-off: Tier 1 IATA → single-corridor fan-out for
                         today's window; Tier 2 IATA → legacy single corridor.
  (default / --run)      Phase A for all Tier 1, then Phase B for stale Tier 2.

Good-citizen policy: concurrency <= config.concurrency (1 — reported Kiwi limit
is 1 req/sec), 1–2s jitter between calls, client-level backoff on 429/5xx, abort
the whole run after N consecutive failures (an aborted Phase A skips Phase B).

HARD GUARD: writes target treverra-dev only (see upsert.py). After a fully
successful --execute, expired kiwi cache rows are deleted (upsert.CLEANUP_SQL).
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
from .windows import compute_window, compute_fanout_window, fanout_cycle_day

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
TREVERRA_ROOT = os.path.dirname(os.path.dirname(ROOT))  # tools/kiwi-enricherv2.0 → tools → Treverra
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
    TREVERRA_ROOT, "skills", "kiwi-cache-enricherv2.0", "scripts", "process_kiwi.py"
)


def resolve_process_kiwi(env):
    """Locate the skill's process_kiwi.py (v2.0 parser, reused verbatim). Env override wins."""
    p = env.get("KIWI_PROCESS_KIWI_PATH") or DEFAULT_PROCESS_KIWI
    if not os.path.isfile(p):
        raise SystemExit(
            f"ERROR: process_kiwi.py not found at {p}. Set KIWI_PROCESS_KIWI_PATH "
            "or ensure skills/kiwi-cache-enricherv2.0/scripts/process_kiwi.py is present."
        )
    return p


class AbortRun(Exception):
    """Raised when the run hits the consecutive-failure ceiling."""


class CallSpec:
    __slots__ = ("origin_city", "origin_code", "iata", "center_idx", "center_date", "out_path")

    def __init__(self, origin_city, origin_code, iata, center_idx, center_date, out_path):
        self.origin_city = origin_city   # flyFrom — Tier 2: city name; Tier 1: origin IATA
        self.origin_code = origin_code
        self.iata = iata
        self.center_idx = center_idx
        self.center_date = center_date
        self.out_path = out_path

    @property
    def label(self):
        return f"{self.origin_code}:{self.iata}:c{self.center_idx}"


def ramp_origins(origins, days_since_anchor, ramp_days_8_origins):
    """Fan-out origin ramp: first 8 origins for days [0, ramp_days), then all."""
    if days_since_anchor < ramp_days_8_origins:
        return list(origins[:8])
    return list(origins)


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
    print(f"=== kiwi-enricher Tier 2 (legacy) plan — {datetime.date.today().isoformat()} ===")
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
    print(f"---  {refresh}/{len(decisions)} Tier 2 corridors selected for refresh")


def print_fanout_plan(cfg, today):
    """Plan view for Phase A. Tolerates the SET-ON-GO-LIVE placeholder anchor."""
    print(f"=== kiwi-enricher Tier 1 (fan-out) plan — {today.isoformat()} ===")
    anchor = cfg.fanout_anchor
    if anchor is None:
        print(f"anchor={config.ANCHOR_PLACEHOLDER} — fan-out window NOT computable. "
              "Set fanout.anchor in config.yaml to the date of the first scheduled "
              "run before go-live. (Only --plan tolerates the placeholder.)")
        return
    window = compute_fanout_window(
        today, anchor, start_offset=cfg.fanout_start_offset_days,
        window_width=cfg.fanout_window_width_days, cycle_len=cfg.fanout_cycle_len,
    )
    k = fanout_cycle_day(today, anchor, cfg.fanout_cycle_len)
    days = (today - anchor).days
    origins = ramp_origins(cfg.fanout_origins_iata, days, cfg.fanout_ramp_days_8_origins)
    print(f"anchor={anchor.isoformat()}  day={days}  k={k}  bucket={window.bucket}  "
          f"center={window.centers[0].isoformat()}  flex=±{cfg.fanout_flex}")
    print(f"origins ({len(origins)}{' — RAMP' if len(origins) < len(cfg.fanout_origins_iata) else ''}): "
          f"{','.join(origins)}")
    print(f"corridors ({len(cfg.tier1)}): {','.join(c.iata for c in cfg.tier1)}")
    print(f"---  {len(origins) * len(cfg.tier1)} fan-out calls would fire (every run, no gate)")


# --- call firing -----------------------------------------------------------

def build_specs_and_manifests(cfg, window, corridors, run_dir):
    """Tier 2 (legacy): flat CallSpec list + one manifest dict per origin city."""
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
            "ttl_gate_days": cfg.fanout_ttl_gate_days,
            "destinations": dests,
            "out_dir": odir,
        }
    return specs, manifests


def build_fanout_specs_and_manifest(cfg, window, corridors, origins, run_dir, k):
    """Tier 1 (fan-out): ONE CallSpec per (origin IATA × corridor), one manifest.

    flyFrom is the origin IATA string; the single call per pair targets the
    window's single center date. The manifest's `origins` gate is ALL configured
    fan-out IATAs (it is the flyFrom filter in process_kiwi, not the fired set).
    """
    raw_dir = os.path.join(run_dir, "raw")
    os.makedirs(raw_dir, exist_ok=True)
    specs = []
    dests = []
    for c in corridors:
        files = []
        for origin in origins:
            p = os.path.join(raw_dir, f"{c.iata.lower()}_{origin.lower()}.txt")
            files.append(p)
            specs.append(CallSpec(origin, origin.lower(), c.iata, 0, window.centers[0], p))
        dests.append({"dest": c.iata, "files": files})
    manifest = {
        "prefix": f"fanout_{window.today.strftime('%Y%m%d')}_k{k}",
        "window_start": window.window_start_iso,
        "window_end": window.window_end_iso,
        "origins": list(cfg.fanout_origins_iata),  # ALL 15 — the flyFrom gate
        "ttl_gate_days": cfg.fanout_ttl_gate_days,
        "destinations": dests,
        "out_dir": run_dir,
    }
    return specs, manifest


def _default_client_factory(cfg):
    return KiwiMCPClient(
        timeout=cfg.timeout_seconds,
        max_retries=cfg.max_retries,
        jitter_range=cfg.jitter_seconds,
    )


def fire_calls(cfg, window, specs, client_factory=None, flex=None):
    """Fire all CallSpecs with bounded concurrency, jitter, and abort policy.

    Returns (results, stats). results maps out_path → itinerary count.
    Raises AbortRun on the consecutive-failure ceiling, ContractError on schema drift.
    client_factory(cfg)→client is injectable for tests. flex defaults to cfg.flex
    (Tier 1 passes cfg.fanout_flex).
    """
    factory = client_factory or _default_client_factory
    flex_val = cfg.flex if flex is None else flex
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
            c.tool_name = clients[0].tool_name  # reuse the name the contract gate resolved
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
                flex=flex_val, curr=cfg.curr, sort=cfg.sort,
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
    """Tier 2: write each origin's manifest.json, pruning dests whose files weren't all written."""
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


def write_fanout_manifest(manifest):
    """Tier 1: write the single fan-out manifest.json.

    Unlike Tier 2 (3 files per dest, all-or-nothing), each fan-out file is an
    independent origin's coverage — so prune invalid FILES per dest (the v2.0
    parser accepts any file count) and drop a dest only if NO file survived.
    """
    kept = []
    for d in manifest["destinations"]:
        good = [f for f in d["files"] if _looks_like_payload(f)]
        if len(good) < len(d["files"]):
            _log(f"manifest fanout: {d['dest']} keeping {len(good)}/{len(d['files'])} origin file(s)")
        if good:
            kept.append({"dest": d["dest"], "files": good})
        else:
            _log(f"manifest fanout: dropping {d['dest']} (no valid files)")
    out = dict(manifest)
    out["destinations"] = kept
    path = os.path.join(manifest["out_dir"], "manifest.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)
    return [{"code": "fanout", "path": path, "out_dir": manifest["out_dir"],
             "n_dests": len(kept), "dests": [d["dest"] for d in kept]}]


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
    """Run process_kiwi over each manifest, then dry-run/execute the SQL.

    A single upsert.run covers BOTH tiers' SQL; on a fully successful --execute
    it also deletes expired kiwi cache rows (deleted_expired in the result).
    """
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
        return {"sql_files": [], "executed": False, "results": [], "deleted_expired": None}

    res = upsert.run(all_sql, env=env, dev_ref=cfg.dev_project_ref, dry_run=dry_run, log=_log)
    return {"sql_files": all_sql, "executed": res["executed"], "results": res["results"],
            "deleted_expired": res.get("deleted_expired")}


def _summarize(run_dir, corridors, specs, stats, written, aborted):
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


def _fire_with_abort(cfg, window, specs, flex=None):
    aborted = False
    try:
        results, stats = fire_calls(cfg, window, specs, flex=flex)
    except AbortRun as e:
        _log(str(e))
        aborted = True
        results = getattr(e, "results", {})
        stats = getattr(e, "stats",
                        {"ok": 0, "fail": 0, "consec": cfg.consecutive_failure_abort, "skipped": 0})
    return results, stats, aborted


def run_corridors(cfg, window, corridors, run_dir):
    """Tier 2: fire legacy calls for the given corridors and write manifests."""
    os.makedirs(run_dir, exist_ok=True)
    specs, manifests = build_specs_and_manifests(cfg, window, corridors, run_dir)
    _log(f"[t2] firing {len(specs)} calls "
         f"({len(corridors)} corridors × {len(cfg.origins)} origins × {len(window.centers)} centers), "
         f"concurrency={cfg.concurrency}")
    results, stats, aborted = _fire_with_abort(cfg, window, specs)
    written = write_manifests(manifests, results)
    return _summarize(run_dir, corridors, specs, stats, written, aborted)


def run_fanout(cfg, window, corridors, origins, run_dir, k):
    """Tier 1: fire ONE call per (origin IATA × corridor) and write the manifest."""
    os.makedirs(run_dir, exist_ok=True)
    specs, manifest = build_fanout_specs_and_manifest(cfg, window, corridors, origins, run_dir, k)
    _log(f"[t1] firing {len(specs)} fan-out calls "
         f"({len(corridors)} corridors × {len(origins)} origins × 1 center), "
         f"k={k} bucket={window.bucket} concurrency={cfg.concurrency}")
    results, stats, aborted = _fire_with_abort(cfg, window, specs, flex=cfg.fanout_flex)
    written = write_fanout_manifest(manifest)
    return _summarize(run_dir, corridors, specs, stats, written, aborted)


def append_runs_log(phases, upsert_result, dry_run):
    """One line per run: timestamp, per-tier breakdown, k, fan-out window bucket,
    corridors ok/failed, rows upserted, deleted_expired, status."""
    ts = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    rows = sum(r[1] for f in upsert_result.get("results", []) for r in f["rows"])
    aborted = any(p["summary"]["aborted"] for p in phases)
    any_failed = any(p["summary"]["failed_corridors"] for p in phases)
    if aborted:
        status = "ABORTED"
    elif dry_run:
        status = "DRYRUN"
    elif any_failed:
        status = "PARTIAL"
    else:
        status = "OK"

    tiers = ",".join(
        f"{p['tier']}:{len(p['summary']['ok_corridors'])}/{len(p['summary']['corridors'])}"
        for p in phases) or "-"
    fan = next((p for p in phases if p["tier"] == "t1"), None)
    k = fan["k"] if fan else "-"
    fanout_bucket = fan["bucket"] if fan else "-"

    all_corr = [c for p in phases for c in p["summary"]["corridors"]]
    ok = ",".join(sorted({c for p in phases for c in p["summary"]["ok_corridors"]})) or "-"
    failed = ",".join(sorted({c for p in phases for c in p["summary"]["failed_corridors"]})) or "-"
    calls = sum(p["summary"]["calls_fired"] for p in phases)
    call_ok = sum(p["summary"]["stats"]["ok"] for p in phases)
    call_fail = sum(p["summary"]["stats"]["fail"] for p in phases)
    deleted = upsert_result.get("deleted_expired")
    run_dirs = "+".join(os.path.basename(p["summary"]["run_dir"]) for p in phases) or "-"

    line = (f"{ts} status={status} tiers={tiers} k={k} fanout_bucket={fanout_bucket} "
            f"corridors={len(all_corr)} ok={ok} failed={failed} "
            f"calls={calls} call_ok={call_ok} call_fail={call_fail} "
            f"rows_upserted={rows if upsert_result.get('executed') else 0} "
            f"deleted_expired={deleted if deleted is not None else '-'} "
            f"run_dir={run_dirs}\n")
    with open(RUNS_LOG, "a", encoding="utf-8") as f:
        f.write(line)
    return line.strip()


# --- CLI -------------------------------------------------------------------

def main(argv=None):
    ap = argparse.ArgumentParser(description="kiwi-enricher v2.0 orchestrator (fan-out + legacy sweep)")
    ap.add_argument("--plan", action="store_true",
                    help="print the fan-out window + Tier 2 gate decisions; no calls, no writes")
    ap.add_argument("--corridor", metavar="IATA",
                    help="run exactly one corridor live (Tier 1 → fan-out, Tier 2 → legacy, no gate)")
    ap.add_argument("--cache-snapshot", metavar="FILE", help="plan offline from a freshness JSON snapshot")
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--dry-run", dest="dry_run", action="store_true", default=True,
                      help="emit SQL to disk + summary, do NOT write to Supabase (default)")
    mode.add_argument("--execute", dest="dry_run", action="store_false",
                      help="execute the emitted SQL against treverra-dev (requires SUPABASE_DEV_DB_URL)")
    ap.add_argument("--config", default=config.DEFAULT_CONFIG)
    ap.add_argument("--corridors", default=config.DEFAULT_CORRIDORS)
    ap.add_argument("--env", default=DEFAULT_ENV)
    ap.add_argument("--run-dir", default=None, help="override the run output directory (base)")
    args = ap.parse_args(argv)

    cfg = config.load(args.config, args.corridors)
    today = datetime.date.today()
    legacy_window = compute_window(cfg)
    env = resolve_env(args.env)

    # --- plan-only (the one mode that tolerates anchor=SET-ON-GO-LIVE) ---
    if args.plan:
        print_fanout_plan(cfg, today)
        freshness = fetch_freshness(cfg, env, snapshot=args.cache_snapshot)
        decisions = gate.plan(cfg.tier2, freshness, gate.now_utc(), cfg.cadence_days)
        print_plan(cfg, legacy_window, decisions)
        return 0

    process_kiwi_path = resolve_process_kiwi(env)

    def fanout_window_and_k():
        # SystemExit here if the anchor is missing/placeholder/future.
        w = compute_fanout_window(
            today, cfg.fanout_anchor_raw, start_offset=cfg.fanout_start_offset_days,
            window_width=cfg.fanout_window_width_days, cycle_len=cfg.fanout_cycle_len,
        )
        k = fanout_cycle_day(today, cfg.fanout_anchor, cfg.fanout_cycle_len)
        origins = ramp_origins(cfg.fanout_origins_iata, (today - cfg.fanout_anchor).days,
                               cfg.fanout_ramp_days_8_origins)
        return w, k, origins

    def fanout_run_dir(w):
        base = args.run_dir
        return (os.path.join(base, f"run_fanout_{w.bucket}") if base
                else os.path.join(RESULTS_DIR, f"run_fanout_{w.bucket}"))

    def legacy_run_dir():
        base = args.run_dir
        return base or os.path.join(RESULTS_DIR, f"run_{legacy_window.bucket}")

    phases = []  # [{tier, summary, k, bucket}]
    try:
        # --- single corridor (manual override; no gate read) ---
        if args.corridor:
            c = cfg.corridor(args.corridor)
            if c is None:
                print(f"ERROR: {args.corridor} not in corridors.md", file=sys.stderr)
                return EXIT_USAGE
            if cfg.is_tier1(c.iata):
                fw, k, origins = fanout_window_and_k()
                summary = run_fanout(cfg, fw, [c], origins, fanout_run_dir(fw), k)
                phases.append({"tier": "t1", "summary": summary, "k": k, "bucket": fw.bucket})
            else:
                summary = run_corridors(cfg, legacy_window, [c], legacy_run_dir())
                phases.append({"tier": "t2", "summary": summary, "k": None, "bucket": None})
        else:
            # --- Phase A: fan-out, EVERY run, no staleness gate ---
            fw, k, origins = fanout_window_and_k()
            summary_a = run_fanout(cfg, fw, cfg.tier1, origins, fanout_run_dir(fw), k)
            phases.append({"tier": "t1", "summary": summary_a, "k": k, "bucket": fw.bucket})

            # --- Phase B: legacy self-gated sweep (skipped if Phase A aborted —
            #     a consecutive-failure abort is a rate-limit signal; stand down) ---
            if summary_a["aborted"]:
                _log("Phase A aborted — skipping Phase B (legacy sweep) this run")
            else:
                freshness = fetch_freshness(cfg, env, snapshot=args.cache_snapshot)
                decisions = gate.plan(cfg.tier2, freshness, gate.now_utc(), cfg.cadence_days)
                print_plan(cfg, legacy_window, decisions)
                selected = [cfg.corridor(d.iata) for d in decisions if d.should_refresh]
                if not selected:
                    _log("[t2] nothing stale — no legacy calls fired")
                else:
                    summary_b = run_corridors(cfg, legacy_window, selected, legacy_run_dir())
                    phases.append({"tier": "t2", "summary": summary_b, "k": None, "bucket": None})
    except ContractError as e:
        print(f"CONTRACT ABORT: {e}", file=sys.stderr)
        return EXIT_CONTRACT
    except MCPError as e:
        print(f"MCP INIT ERROR (no calls made): {e}", file=sys.stderr)
        return EXIT_RUNTIME

    rc = EXIT_OK
    upsert_result = {"sql_files": [], "executed": False, "results": [], "deleted_expired": None}
    all_manifests = [m for p in phases for m in p["summary"]["manifests"]]
    try:
        upsert_result = process_and_upsert(cfg, all_manifests, env, args.dry_run, process_kiwi_path)
    except (RuntimeError, upsert.UpsertError) as e:
        print(f"PROCESS/UPSERT ERROR: {e}", file=sys.stderr)
        rc = EXIT_RUNTIME

    for p in phases:
        _report(p["tier"], p["summary"])
    _report_upsert(upsert_result)
    log_line = append_runs_log(phases, upsert_result, args.dry_run)
    _log(f"runs.log << {log_line}")

    if any(p["summary"]["aborted"] for p in phases):
        return EXIT_ABORT
    # A partial run (some corridors dropped, but no abort) stays GREEN: Tier 2
    # self-gates tomorrow and Tier 1 re-covers on the next cycle. Only systemic
    # failures fail CI.
    return rc


def _report(tier, summary):
    s = summary["stats"]
    print(f"=== [{tier}] run summary — {os.path.basename(summary['run_dir'])} ===")
    print(f"corridors: {summary['corridors']}")
    print(f"calls fired: {summary['calls_fired']}  ok={s['ok']} fail={s['fail']} skipped={s['skipped']}")
    for w in summary["manifests"]:
        print(f"manifest[{w['code']}]: {w['n_dests']} dests {w['dests']} → {w['path']}")
    if summary["aborted"]:
        print(f"STATUS[{tier}]: ABORTED (consecutive-failure ceiling)")


def _report_upsert(upsert_result):
    n_sql = len(upsert_result["sql_files"])
    if upsert_result["executed"]:
        rows = [r for f in upsert_result["results"] for r in f["rows"]]
        print(f"upsert: EXECUTED {n_sql} SQL file(s), {len(rows)} cache rows written")
        for r in rows:
            print(f"   {r[0]}  rc={r[1]}  {'insert' if r[2] else 'update'}")
        deleted = upsert_result.get("deleted_expired")
        if deleted is not None:
            print(f"cleanup: deleted {deleted} expired kiwi cache row(s)")
    else:
        print(f"upsert: DRY-RUN — {n_sql} SQL file(s) on disk, nothing written")


if __name__ == "__main__":
    sys.exit(main())
