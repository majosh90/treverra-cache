# Kiwi Cache Enricher — Operational Runbook (v1.4 flow)

This is the slim "how to run it" doc. The full spec (rationale, schema contract,
locked design decisions, follow-ups) lives in `../SKILL.md` (one directory up
from this runbook). Read SKILL.md when **proposing changes**; read this runbook
when **executing a run**.

The installed SKILL.md inside this plugin is the source of truth. (Earlier
spec drafts were kept as separate `_v1_X.md` files in the Treverra repo; v1.4
forward, the canonical spec lives only inside the bundle.)

## What changed in v1.4 (vs v1.3)

A narrow correctness fix: cross-origin cache merges instead of overwrites.

v1.2/v1.3 used `ON CONFLICT DO UPDATE SET results = EXCLUDED.results` (overwrite).
Because the cache_key is `destination | region | window | trip_type` with no origin
component, both NYC and LAX origins write to the same row — and the overwrite
silently destroyed the prior origin's results on every cross-origin refresh.
v1.4's `process_kiwi.py` emits a merge expression in the `ON CONFLICT` clause:
new + existing UNION, dedup by `(origin_iata, depart_date)` with new winning on
collision, existing gated by the 5-day TTL. The bash workflow, manifest schema,
parser filters, and end-of-run subagent dispatch are all unchanged from v1.3.

See `../SKILL.md` § "What changed from v1.3" for the full bug post-mortem and
SQL details.

## What changed in v1.3 (vs v1.2)

v1.2's run shape spawned one subagent per destination to parse Kiwi results, and
the parent re-typed every per-destination upsert SQL through the Supabase MCP.
Both steps shuttled large payloads through the parent's context. v1.3 fixes this:

1. **One bash invocation parses every destination** via the bundled
   `process_kiwi.py` script. No per-destination subagents.
2. **One end-of-run subagent** is delegated the entire upsert step — it reads the
   per-destination SQL files from disk and calls the Supabase MCP itself. The
   parent never sees the SQL bulk.

Expected savings vs v1.2: roughly half the per-run token usage on a 12-destination
batch. No change to the Kiwi-call protocol, schema, filters, or output rows.

## Run shape (canonical)

For a single origin × N destinations × 15-day window centered on `T`:

### Step 1 — validate connectors
Confirm `mcp__096f293c-...-search-flight` (Kiwi) and
`mcp__fd39c52b-...-execute_sql` (Supabase) are both available. If either is
missing, abort with a one-line report.

### Step 2 — resolve window
Resolve target date `T` (operator-supplied or `today + 56d`, hard 30d floor).
`window_start = T - 7d`, `window_end = T + 7d`. Call centers: `T-5`, `T`, `T+5`.

### Step 3 — fire Kiwi calls
For each (origin, destination) pair, fire 3 calls in parallel:
```
flyFrom: <origin city name>
flyTo:   <dest IATA>
departureDate: <T-5 | T | T+5>  (dd/mm/yyyy)
departureDateFlexRange: 3
curr: USD
sort: price
```
Each call's response exceeds the MCP inline-output cap and lands on disk at
`/var/folders/.../tool-results/mcp-...-search-flight-<TIMESTAMP>.txt`. The
parent records the three file paths per destination in a manifest. Do NOT
read the file contents into the parent's context.

**Retry rule:** a single transient `fetch failed` or `MCP error -32603` on a
call → retry that call once. Second failure → abort (rate-limit protocol).

### Step 4 — write manifest, run parser
Build a `manifest.json` in the outputs directory describing the run:
```json
{
  "prefix": "<origin_code>_<batch_tag>",
  "window_start": "2026-07-08",
  "window_end":   "2026-07-22",
  "origins": ["JFK", "EWR", "LGA"],
  "destinations": [
    {"dest": "CPH", "files": [".../call1.txt", ".../call2.txt", ".../call3.txt"]},
    ...
  ]
}
```
- `prefix` controls the output filename (`<prefix>_<dest_lower>.json` per dest).
- `origins` is the operator-supplied gate (only IATAs in this set survive the
  origin-region filter step). For NYC: `["JFK","EWR","LGA"]`. For LAX:
  `["LAX","BUR","ONT","SNA","LGB"]` (operator picks the relevant subset).

Then invoke the parser via bash. The parser lives next to this runbook in the
installed skill bundle, so the easiest path is to resolve it at runtime:

```bash
# Resolve the parser path (the skill installs under /var/folders/.../skills/kiwi-cache-enricher/
# in Cowork; the exact directory depends on the host plugin install). Find it once:
PARSER=$(find /var/folders -path '*/skills/kiwi-cache-enricher/scripts/process_kiwi.py' 2>/dev/null | head -1)
# Or, if Josh is running it directly from the Treverra repo on his own machine:
#   PARSER=/Users/jma/Documents/Claude/Treverra/Kiwi-Enricher/process_kiwi.py
python3 "$PARSER" \
  --manifest <outputs>/manifest.json \
  --out-dir  <outputs>/
```

The script emits **two files per destination** in `<out-dir>`:
- `<prefix>_<dest_lower>.json` — normalized result array + per-destination stats
- `upsert_<dest_lower>.sql` — single `INSERT … ON CONFLICT … DO UPDATE` for
  both region keys (`north_america` + NULL→`all`), using `$cj$` dollar-quoting
  around the JSON payload.

The script also prints a compact summary table to stdout — that's the parent's
only view into the parse. No per-destination subagents needed.

### Step 5 — delegate the upsert to one subagent
Hand off to one general-purpose subagent with this instruction template:

> Upsert all destinations in this run to dev Supabase project
> `cxqcdjbuxetwecztmkxe` via the `mcp__fd39c52b-...-execute_sql` tool. For each
> destination in this list `[CPH, NRT, ...]` (sequentially):
> 1. Read the SQL file at `<outputs>/upsert_<dest_lower>.sql`
> 2. Call execute_sql with that file's contents as the `query` parameter.
> Stop immediately if any call returns an error.
> Return a compact JSON: `{"status":"COMPLETE","results":{"CPH":[34,34], ...}}`
> where each value is `[row_count_north_america, row_count_all]`. On failure,
> return `{"status":"FAILED_AT_<DEST>","completed":{...},"error":"..."}`.

The subagent reads file contents from disk, holds them briefly in its own
context, and pushes them to Supabase MCP. The parent never sees the SQL.

### Step 6 — verify (optional but recommended)
Spot-check the writes via Supabase MCP:
```sql
SELECT destination_iata, region_filter, jsonb_array_length(results) AS rc, updated_at
FROM search_cache
WHERE date_window_bucket = 'range_<start>_<end>'
  AND destination_iata IN (...)
ORDER BY destination_iata, region_filter NULLS LAST;
```

### Step 7 — emit run report
Same shape as v1.2 §Step 7 (status, batch, per-destination caps + fill, errors,
calls this run, recommendation). The parser's stdout summary is already most
of the per-destination block; the parent assembles the rest.

## Manifest builder helper (optional)

For convenience the parent can keep a small bash helper to build the manifest
inline. Pattern:

```bash
cat > <outputs>/manifest.json <<EOF
{
  "prefix": "lax_b1",
  "window_start": "2026-07-08",
  "window_end":   "2026-07-22",
  "origins": ["LAX", "BUR", "ONT", "SNA", "LGB"],
  "destinations": [
    {"dest": "LIS", "files": ["$F1_LIS", "$F2_LIS", "$F3_LIS"]},
    {"dest": "MAD", "files": ["$F1_MAD", "$F2_MAD", "$F3_MAD"]}
  ]
}
EOF
```

Where `$F1_LIS` etc. are the absolute paths the parent captured when each Kiwi
call landed its response on disk.

## Why this saves tokens

The two big wins, with rough numbers from the 2026-05-22 NYC Batch 2+3 run:

| Step                  | v1.2 cost  | v1.3 cost     | Saved   |
|-----------------------|------------|---------------|---------|
| Parse 12 destinations | ~30–40K   | ~3K (bash)    | ~30K    |
| Upsert 24 cache rows  | ~60–80K   | ~10K (1 subagent) | ~60K    |
| Subagent prompts (×12)| ~6K       | 0             | ~6K     |
| **Total per run**     | **~110K** | **~13K**      | **~95K**|

Kiwi response boilerplate (~22K) is unchanged — that's an MCP-layer fact, not
a skill design choice.

## Sanity checks before scheduling a new origin

- Confirm the operator-supplied origin IATAs are present in the `airports` table
  with `region = 'north_america'`. (As of 2026-05-20, all 22 Tier-1 NA IATAs
  are verified.)
- Confirm the target date is ≥30 days out.
- Confirm prior runs for this window haven't already filled the target cells —
  the Edge Function's overlap lookup will hit those rows; double-pulling is
  wasteful.
- Stay at 1 origin/day during burn-in. Raise to 2/day only after a clean week.

## Recovery / partial-run handling

If the upsert subagent halts mid-batch (returns `FAILED_AT_<DEST>`):
1. The destinations listed in `completed` are already in the cache — don't redo
   them blindly; under v1.4's merge semantics, re-running is non-destructive
   (same-origin re-runs replace their old entries), but it wastes work.
2. Re-invoke the upsert subagent with the remaining destinations only.
3. If the same destination fails twice in a row, inspect the SQL file directly
   for malformed JSON (rare; the parser asserts no `$cj$` collision before
   writing).

**v1.4 merge protection.** Unlike v1.2/v1.3, re-running the same origin against
the same window will NOT destroy data from a prior different-origin run. The
ON CONFLICT clause merges by (origin_iata, depart_date) keeping the new write's
entries while preserving entries from other origins. If you discover a cache
row contains data from origins you didn't expect (e.g. an LAX run shows NYC
entries), that's correct behavior — the row is shared across all origins for
the same destination/window/region.

If `process_kiwi.py` itself fails on a Kiwi response file (exit 3), the
response shape may have changed — open the file, check the top-level structure,
and update `iter_itineraries()` in the script. As of 2026-05-22 the wrapper
returns a top-level JSON array.
