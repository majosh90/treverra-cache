#!/usr/bin/env python3
"""
process_kiwi.py — Treverra Kiwi cache enricher parser (v2.0).

v1.4 change vs v1.3: the emitted ON CONFLICT clause now MERGES new results into
the existing cache row's results array instead of overwriting it. Merge rules:
  - Concatenate new + existing (only if existing is within the 5d TTL)
  - Dedup by (origin_iata, depart_date) — new write wins on collision
This fixes a cross-origin overwrite bug discovered 2026-05-22 where running a
second origin city (e.g. LAX) against the same destination/window cache key
would wipe out the prior origin's (e.g. NYC's) just-written results.

Takes a manifest of (destination, [3 Kiwi response files]) entries and emits
two artifacts per destination:
  - <out-dir>/<prefix>_<dest_lower>.json   (NormalizedResult array + stats)
  - <out-dir>/upsert_<dest_lower>.sql      (one INSERT ... ON CONFLICT per destination,
                                            writing both region_filter='north_america'
                                            and NULL→'all' cache rows)

Manifest format (JSON):
{
  "prefix": "nyc_b23",
  "window_start": "2026-07-08",
  "window_end":   "2026-07-22",
  "origins": ["JFK", "EWR", "LGA"],
  "destinations": [
    {"dest": "CPH", "files": ["/abs/path/call1.txt", "/abs/path/call2.txt", "/abs/path/call3.txt"]},
    ...
  ]
}

Notes:
- Each input file is the raw MCP response text from a Kiwi search-flight call. The MCP
  wrapper hard-caps at 105 itineraries per call (see v1.2 spec). This script extracts
  the JSON object embedded in the file (anything before the first `{` is preamble) and
  walks the `data` / `itineraries` array.
- A result is kept iff (a) it has 0 or 1 layovers — treating MISSING layovers as 0;
  (b) its `flyFrom` IATA is in the supplied origins list; (c) its parsed depart_date
  is within [window_start, window_end].
- Dedup is by (depart_date, flyFrom), keeping the cheapest price.
- NormalizedResult shape matches the canonical search_cache_handoff.md contract:
  origin_iata, destination_iata, depart_date, return_date=null, price, airline=null,
  stops (0|1), duration_minutes (int), distance_km=0, source="kiwi".
- `destination_iata` is taken from the result's actual flyTo (so e.g. NRT vs HND or
  IST vs SAW are preserved correctly in the per-result rows; the cache row remains
  keyed by the searched IATA in the manifest).

Usage:
  python3 process_kiwi.py --manifest manifest.json --out-dir ./outputs

Exit codes:
  0 — all destinations parsed (look at stdout for per-dest stats and warnings)
  2 — manifest error / file missing
  3 — JSON-parse failure on a Kiwi response file (the response itself was malformed)
"""
import argparse
import json
import os
import re
import sys
from collections import defaultdict


# --- JSON extraction --------------------------------------------------------

def extract_json_payload(text: str):
    """Find and parse the first JSON value in a possibly-prefixed file.

    The Kiwi MCP wrapper returns a top-level JSON ARRAY directly — each element
    is one itinerary. We also handle a top-level OBJECT defensively (in case the
    wrapper shape changes), with a fallback to look for `data` / `itineraries`
    / `results` keys.
    """
    # Find the first JSON delimiter — either `[` (the actual Kiwi shape) or `{`.
    lbrace = text.find("{")
    lbrack = text.find("[")
    candidates = [i for i in (lbrace, lbrack) if i >= 0]
    if not candidates:
        raise ValueError("no JSON start ('{' or '[') found in response file")
    start = min(candidates)
    decoder = json.JSONDecoder()
    obj, _ = decoder.raw_decode(text[start:])
    return obj


def iter_itineraries(obj):
    """Walk the Kiwi response and yield each itinerary dict.

    Real shape (current MCP wrapper): top-level list of itineraries.
    Defensive fallbacks: dict with `data` / `itineraries` / `results` key.
    """
    if isinstance(obj, list):
        yield from obj
        return
    if isinstance(obj, dict):
        for key in ("data", "itineraries", "results"):
            if isinstance(obj.get(key), list):
                yield from obj[key]
                return
        # One level of nesting, defensively.
        for v in obj.values():
            if isinstance(v, dict):
                for key in ("data", "itineraries", "results"):
                    if isinstance(v.get(key), list):
                        yield from v[key]
                        return
    raise ValueError("no itineraries array found in response payload")


# --- Filters / normalization -----------------------------------------------

# 2026-06-30: Kiwi's search-flights-structured tool nests leg fields under
# `outbound` (from/to/departureTime/stops) and renames totalDuration*. These
# accessors read the new shape first, then fall back to the legacy flat shape so
# any older cached payloads still parse.

def _outbound(itin):
    """Outbound leg dict for the structured shape, or {} for the legacy flat shape."""
    ob = itin.get("outbound")
    return ob if isinstance(ob, dict) else {}


def origin_of(itin):
    """Origin IATA. Structured: outbound.from. Legacy: flyFrom."""
    return _outbound(itin).get("from") or itin.get("flyFrom")


def dest_of(itin):
    """Destination IATA. Structured: outbound.to. Legacy: flyTo."""
    return _outbound(itin).get("to") or itin.get("flyTo")


def extract_depart_date(itin):
    """Pull YYYY-MM-DD. Structured: outbound.departureTime (local ISO). Legacy: departure.local."""
    dt = _outbound(itin).get("departureTime")
    if dt:
        return str(dt)[:10]
    dep = itin.get("departure")
    if isinstance(dep, dict):
        local = dep.get("local") or dep.get("utc")
        if local:
            return local[:10]
    # Some wrappers flatten this field — try alternates.
    for key in ("departure_local", "departureDate", "depart_date"):
        v = itin.get(key)
        if v:
            return str(v)[:10]
    return None


def stops_of(itin):
    """Structured: outbound.stops (int). Legacy: len(layovers); missing = 0 (direct)."""
    s = _outbound(itin).get("stops")
    if isinstance(s, int):
        return s
    lays = itin.get("layovers")
    if isinstance(lays, list):
        return len(lays)
    return 0  # treat missing/malformed as 0; let the count filter catch it elsewhere


def to_normalized(itin):
    """Map one Kiwi itinerary dict → NormalizedResult dict per the canonical contract."""
    secs = itin.get("totalDurationSeconds") or itin.get("totalDurationInSeconds") or 0
    return {
        "origin_iata":      origin_of(itin),
        "destination_iata": dest_of(itin),
        "depart_date":      extract_depart_date(itin),
        "return_date":      None,
        "price":            itin.get("price"),
        "airline":          None,
        "stops":            stops_of(itin),
        "duration_minutes": int(secs / 60) if secs else 0,
        "distance_km":      0,
        "source":           "kiwi",
    }


# --- Per-destination processing --------------------------------------------

def process_destination(dest, files, origins, window_start, window_end):
    """Run the 5-step filter pipeline across the 3 input files for one destination.

    Returns a dict with cap_check (raw counts per file), notes (skipped/dropped),
    and a deduped + normalized list of results in the window.
    """
    origins_set = set(origins)
    cap_check = []
    bucket = {}  # (date, origin) -> normalized dict, keeping cheapest

    for fpath in files:
        if not os.path.isfile(fpath):
            return {"error": f"file missing: {fpath}"}
        with open(fpath, "r", encoding="utf-8", errors="replace") as f:
            text = f.read()
        try:
            obj = extract_json_payload(text)
        except (ValueError, json.JSONDecodeError) as e:
            return {"error": f"json parse failed in {fpath}: {e}"}

        raw = list(iter_itineraries(obj))
        cap_check.append(len(raw))

        for itin in raw:
            # Filter 5a: stops <= 1
            if stops_of(itin) > 1:
                continue
            # Filter 5c: origin region gate (caller passes the allowed IATAs)
            origin = origin_of(itin)
            if origin not in origins_set:
                continue
            # Filter 5b: date in window
            ddate = extract_depart_date(itin)
            if not ddate or not (window_start <= ddate <= window_end):
                continue
            # Filter 5d: dedup by (date, origin) cheapest
            key = (ddate, origin)
            price = itin.get("price")
            if price is None:
                continue
            existing = bucket.get(key)
            if existing is None or price < existing["price"]:
                bucket[key] = to_normalized(itin)

    results = sorted(
        bucket.values(),
        key=lambda r: (r["depart_date"], r["origin_iata"])
    )
    return {
        "destination": dest,
        "cap_check": cap_check,
        "merged_count": len(results),
        "normalized_results": results,
    }


# --- SQL emission -----------------------------------------------------------

def emit_upsert_sql(dest_upper, window_start, window_end, results, ttl_gate_days=21):
    """Build a single INSERT...ON CONFLICT statement for both region keys.

    v1.4: the ON CONFLICT clause now MERGES new results into the existing cache
    row's `results` array instead of overwriting it. Rules:
      - Concatenate EXCLUDED.results (new, prio=1) + search_cache.results (existing, prio=2)
      - Only include existing if updated_at is within the 5d TTL; otherwise treat
        as empty (a stale row is effectively cache-miss to the Edge Function, so
        no harm dropping its data).
      - Dedup by (origin_iata, depart_date); prio=1 (new) wins on collision.
    This fixes the cross-origin overwrite bug (e.g. an LAX run wiping NYC's
    just-written results because they share the same destination/window key).
    """
    bucket = f"range_{window_start}_{window_end}"
    rj = json.dumps(results, separators=(",", ":"))
    # $cj$ dollar-quoting protects single-quotes inside the JSON. Sanity check:
    assert "$cj$" not in rj, "dollar tag collision in result JSON"

    def row(region_key, region_sql):
        cache_key = f"{dest_upper}|{region_key}|{bucket}|one_way"
        return (
            f"('{cache_key}', '{dest_upper}', {region_sql}, '{bucket}', "
            f"'{window_start}'::date, '{window_end}'::date, 'one_way', "
            f"$cj${rj}$cj$::jsonb)"
        )

    merge_expr = (
        "(SELECT jsonb_agg(r ORDER BY (r->>'depart_date'), (r->>'origin_iata')) "
        "FROM (SELECT DISTINCT ON ((r->>'origin_iata'), (r->>'depart_date')) r "
        "      FROM (SELECT r, 1 AS prio FROM jsonb_array_elements(EXCLUDED.results) r "
        "            UNION ALL "
        "            SELECT r, 2 AS prio FROM jsonb_array_elements("
        "              CASE WHEN search_cache.updated_at > now() - interval '%d days' "
        "                   THEN search_cache.results "
        "                   ELSE '[]'::jsonb END) r) combined "
        "      ORDER BY (r->>'origin_iata'), (r->>'depart_date'), prio ASC) deduped)"
    ) % int(ttl_gate_days)

    return (
        "INSERT INTO search_cache "
        "(cache_key,destination_iata,region_filter,date_window_bucket,"
        "window_start,window_end,trip_type,results) VALUES "
        + row("north_america", "'north_america'")
        + ","
        + row("all", "NULL")
        + " ON CONFLICT (cache_key) DO UPDATE SET "
        "results=" + merge_expr + ", "
        "window_start=EXCLUDED.window_start, "
        "window_end=EXCLUDED.window_end, "
        "date_window_bucket=EXCLUDED.date_window_bucket, "
        "updated_at=now() "
        "RETURNING cache_key, jsonb_array_length(results) AS rc, (xmax=0) AS is_insert;"
    )


# --- Main -------------------------------------------------------------------

def main():
    ap = argparse.ArgumentParser(description="Treverra Kiwi cache enricher parser")
    ap.add_argument("--manifest", required=True, help="path to manifest JSON")
    ap.add_argument("--out-dir",  required=True, help="directory to write outputs")
    ap.add_argument("--no-sql",   action="store_true", help="skip emitting upsert SQL files")
    args = ap.parse_args()

    if not os.path.isfile(args.manifest):
        print(f"manifest not found: {args.manifest}", file=sys.stderr)
        sys.exit(2)
    os.makedirs(args.out_dir, exist_ok=True)

    with open(args.manifest, "r") as f:
        m = json.load(f)

    prefix       = m["prefix"]
    window_start = m["window_start"]
    window_end   = m["window_end"]
    origins      = m["origins"]
    destinations = m["destinations"]

    # Validate manifest shape early.
    for d in destinations:
        if "dest" not in d or "files" not in d or len(d["files"]) < 1:
            print(f"bad manifest entry: {d}", file=sys.stderr)
            sys.exit(2)

    summary_rows = []
    total_results = 0
    expected_slots = (
        (date_count(window_start, window_end)) * len(origins)
    )

    for d in destinations:
        dest = d["dest"].upper()
        result = process_destination(
            dest, d["files"], origins, window_start, window_end
        )
        if "error" in result:
            print(f"[FAIL] {dest}: {result['error']}", file=sys.stderr)
            sys.exit(3)

        # Write per-destination JSON artifact
        json_path = os.path.join(args.out_dir, f"{prefix}_{dest.lower()}.json")
        with open(json_path, "w") as f:
            json.dump(result, f, separators=(",", ":"))

        # Write per-destination upsert SQL (unless suppressed)
        if not args.no_sql:
            sql = emit_upsert_sql(dest, window_start, window_end, result["normalized_results"], ttl_gate_days=m.get("ttl_gate_days", 21))
            sql_path = os.path.join(args.out_dir, f"upsert_{dest.lower()}.sql")
            with open(sql_path, "w") as f:
                f.write(sql)

        n = result["merged_count"]
        total_results += n
        rate = (n / expected_slots * 100) if expected_slots else 0.0
        summary_rows.append((dest, result["cap_check"], n, expected_slots, rate))

    # Print compact summary table for parent context.
    print(f"=== process_kiwi.py — {prefix} — window {window_start} .. {window_end} ===")
    print(f"origins: {','.join(origins)}   expected slots per dest: {expected_slots}")
    print(f"{'DEST':<5} {'CAPS':<18} {'FILL':<10} {'RATE':<7}")
    for dest, caps, n, exp, rate in summary_rows:
        caps_str = "/".join(str(c) for c in caps)
        print(f"{dest:<5} {caps_str:<18} {n:>3}/{exp:<6} {rate:>5.1f}%")
    agg = (total_results / (expected_slots * len(destinations)) * 100) if expected_slots else 0.0
    print(f"---  total: {total_results} / {expected_slots * len(destinations)} = {agg:.1f}% aggregate fill")


def date_count(start, end):
    """Count of dates in inclusive [start, end] window, assumes YYYY-MM-DD strings."""
    from datetime import date
    s = date.fromisoformat(start)
    e = date.fromisoformat(end)
    return (e - s).days + 1


if __name__ == "__main__":
    main()
