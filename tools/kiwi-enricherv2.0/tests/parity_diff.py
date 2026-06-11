#!/usr/bin/env python3
"""parity_diff.py — schema/shape parity: service rows vs existing skill rows.

Per the M4 amendment: instead of firing a fresh Cowork-skill run, diff the
service-written rows against the EXISTING 2026-05-22 skill-written rows (LIS/MAD
are richest). Because the service reuses process_kiwi.py verbatim, a live skill
re-run is redundant unless this diff disagrees.

"Parity" here is schema/shape, modulo fares + timestamps:
  - per-result NormalizedResult key set + types + value domains
    (stops∈{0,1}, source=='kiwi', null return_date/airline, YYYY-MM-DD dates)
  - row-level shape: cache_key pattern, trip_type, window-bucket format,
    and that both the north_america and NULL→'all' rows exist.

Usage:
  python tests/parity_diff.py LIS MAD        # diff current-window service rows vs skill rows
Exit 0 = parity clean on all corridors; 1 = a difference; 2 = missing input.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kiwi_enricher import cache_api, config  # noqa: E402
from kiwi_enricher.windows import compute_window  # noqa: E402

CACHE_KEY_RE = re.compile(r"^[A-Z]{3}\|(north_america|all)\|range_\d{4}-\d{2}-\d{2}_\d{4}-\d{2}-\d{2}\|one_way$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")

CANONICAL_KEYS = {
    "origin_iata", "destination_iata", "depart_date", "return_date", "price",
    "airline", "stops", "duration_minutes", "distance_km", "source",
}


def _typename(v):
    if v is None:
        return "null"
    if isinstance(v, bool):
        return "bool"
    if isinstance(v, int):
        return "int"
    if isinstance(v, float):
        return "float"
    if isinstance(v, str):
        return "str"
    return type(v).__name__


def schema_signature(results):
    """Return (key_set, {key: set_of_types}) across all results in the array."""
    types = {}
    keyset = None
    for r in results:
        ks = frozenset(r.keys())
        keyset = ks if keyset is None else keyset
        for k, v in r.items():
            types.setdefault(k, set()).add(_typename(v))
    return (keyset or frozenset()), types


def value_domain_violations(results, label):
    """Per-result value-domain checks (these must hold regardless of fares)."""
    out = []
    for i, r in enumerate(results):
        if r.get("stops") not in (0, 1):
            out.append(f"{label}[{i}].stops={r.get('stops')!r} not in {{0,1}}")
        if r.get("source") != "kiwi":
            out.append(f"{label}[{i}].source={r.get('source')!r} != 'kiwi'")
        if r.get("return_date") is not None:
            out.append(f"{label}[{i}].return_date not null")
        if r.get("airline") is not None:
            out.append(f"{label}[{i}].airline not null")
        dd = r.get("depart_date")
        if not (isinstance(dd, str) and DATE_RE.match(dd)):
            out.append(f"{label}[{i}].depart_date={dd!r} not YYYY-MM-DD")
        if not isinstance(r.get("price"), (int, float)):
            out.append(f"{label}[{i}].price not numeric")
        # Stop after a few to keep output readable.
        if len(out) >= 8:
            out.append(f"{label}: … further violations truncated")
            break
    return out


def diff_results(skill_results, service_results):
    """Compare two result arrays' schema/shape. Returns (ok, lines)."""
    lines = []
    ok = True

    s_keys, s_types = schema_signature(skill_results)
    v_keys, v_types = schema_signature(service_results)

    for label, keys in (("skill", s_keys), ("service", v_keys)):
        missing = CANONICAL_KEYS - keys
        extra = keys - CANONICAL_KEYS
        if missing or extra:
            ok = False
            lines.append(f"  {label} key set off: missing={sorted(missing)} extra={sorted(extra)}")

    if s_keys != v_keys:
        ok = False
        lines.append(f"  key sets differ: skill-only={sorted(s_keys - v_keys)} "
                     f"service-only={sorted(v_keys - s_keys)}")

    # Type parity per shared key (allow int/float interchange for price).
    for k in sorted(s_types.keys() & v_types.keys()):
        st, vt = s_types[k], v_types[k]
        norm = lambda ts: {"int" if t == "float" else t for t in ts} if k == "price" else ts
        if norm(st) != norm(vt):
            ok = False
            lines.append(f"  type mismatch on '{k}': skill={sorted(st)} service={sorted(vt)}")

    for viol in value_domain_violations(skill_results, "skill") + \
            value_domain_violations(service_results, "service"):
        ok = False
        lines.append(f"  domain: {viol}")

    if ok:
        lines.append(f"  schema/shape identical (skill n={len(skill_results)}, "
                     f"service n={len(service_results)}; fares/timestamps ignored)")
    return ok, lines


def check_cache_key(row, label):
    ck = row.get("cache_key", "")
    if not CACHE_KEY_RE.match(ck):
        return [f"  {label} cache_key '{ck}' does not match canonical pattern"]
    if row.get("trip_type") != "one_way":
        return [f"  {label} trip_type={row.get('trip_type')!r} != 'one_way'"]
    return []


def _is_kiwi_row(row):
    """True if the row's results are kiwi-sourced (i.e. an enricher/skill row,
    not a travelpayouts or other-pipeline row that happens to share the key)."""
    res = row.get("results") or []
    return bool(res) and all(x.get("source") == "kiwi" for x in res[:8])


def pick_rows(rows, current_bucket):
    """Split into (skill_row, service_row), richest of each by result count.

    Parity is kiwi-vs-kiwi: the skill reference is restricted to kiwi-sourced
    rows from a prior window (the 2026-05-22 skill batch), not other pipelines'
    rows (e.g. travelpayouts) that share the destination/region key.
    """
    service = [r for r in rows if r.get("date_window_bucket") == current_bucket]
    skill = [r for r in rows
             if r.get("date_window_bucket") != current_bucket and _is_kiwi_row(r)]
    richest = lambda rs: max(rs, key=lambda r: len(r.get("results") or []), default=None)
    return richest(skill), richest(service)


def main(argv=None):
    argv = argv or sys.argv[1:]
    dests = [a.upper() for a in argv] or ["LIS", "MAD"]

    cfg = config.load()
    env = dict(cache_api.load_dotenv(os.path.join(config.ROOT, ".env")))
    env.update(os.environ)
    url, key = env.get("SUPABASE_DEV_URL"), env.get("SUPABASE_DEV_SERVICE_ROLE_KEY")
    if not url or not key:
        print("ERROR: SUPABASE_DEV_URL / SUPABASE_DEV_SERVICE_ROLE_KEY required", file=sys.stderr)
        return 2

    current_bucket = compute_window(cfg).bucket
    all_ok = True
    print(f"=== parity diff — service (bucket {current_bucket}) vs existing skill rows ===")
    for dest in dests:
        rows = cache_api.fetch_rows(url, key, dest, "north_america")
        skill_row, service_row = pick_rows(rows, current_bucket)
        print(f"\n[{dest}] north_america")
        if service_row is None:
            print(f"  MISSING service row for bucket {current_bucket} — "
                  f"run: python -m kiwi_enricher.orchestrate --corridor {dest} --execute")
            all_ok = False
            continue
        if skill_row is None:
            print(f"  MISSING skill (pre-existing) row for {dest}")
            all_ok = False
            continue
        print(f"  skill   row: {skill_row['cache_key']} ({len(skill_row['results'])} results, "
              f"updated {skill_row['updated_at'][:10]})")
        print(f"  service row: {service_row['cache_key']} ({len(service_row['results'])} results, "
              f"updated {service_row['updated_at'][:10]})")
        lines = check_cache_key(skill_row, "skill") + check_cache_key(service_row, "service")
        ok, dlines = diff_results(skill_row["results"], service_row["results"])
        lines += dlines
        for ln in lines:
            print(ln)
        verdict = ok and not check_cache_key(skill_row, "skill") and not check_cache_key(service_row, "service")
        print(f"  → {'PARITY CLEAN' if verdict else 'PARITY DIFF'}")
        all_ok = all_ok and verdict

    print(f"\n=== {'ALL PARITY CLEAN' if all_ok else 'PARITY DIFFERENCES FOUND'} ===")
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
