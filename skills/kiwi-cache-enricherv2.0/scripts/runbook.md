# Kiwi Cache Enricher — Operational Runbook (v2.0 fan-out flow)

The slim "how to run it" doc. Rationale, schema contract, and locked decisions live in `../SKILL.md`. The legacy v1.4 per-city flow is documented in the sibling skill folder `kiwi-cache-enricher/scripts/runbook.md` and still works with this version's parser (pass `"ttl_gate_days": 21`).

## Constants

```
ORIGINS (15):  LAX JFK LGA EWR BOS DFW ORD MDW DEN SEA SFO ATL MIA IAD YUL
DESTS (23):    OPO MAD LIS KEF ORY BRU DUB NAP BCN CDG LHR FCO AMS IST MUC FRA ZRH VIE PRG ATH BER MXP CPH
CYCLE_LEN:     20 days        TTL: 21 days (edge function CACHE_TTL_DAYS)
LOG:           Mission-Control/treverra/data/kiwi_cache_log.json  (append-only)
SUPABASE:      treverra-dev (cxqcdjbuxetwecztmkxe) ONLY
```

## Daily run — step by step

### 0. Preflight

- Kiwi MCP (`search-flight`) and Supabase MCP (`execute_sql`) both connected. Either missing → `ABORT: connector unavailable`.
- Read the log. Extract `fanout_anchor` (may be absent during ramp) and the last run's status. If the last run logged a rate-limit stop less than 24h ago → `ABORT: cooling down after rate-limit`.

### 1. Compute today's window

```
A = fanout_anchor (if absent: A = today — we're in ramp, searching the day-0 window)
k = (today − A) mod 20
window_start = today + 14 + 6k        # YYYY-MM-DD arithmetic, calendar days
window_end   = window_start + 6
center       = window_start + 3
```

Sanity checks (abort if violated): `window_start ≥ today + 14`; `k` in 0..19.

### 2. Determine today's origin set (ramp)

- No `fanout_anchor` in log AND no prior clean ramp runs → **Day 1**: `JFK LAX ORD` (69 calls).
- 1 clean run logged → **Days 2–3**: `JFK LAX ORD EWR BOS MIA SFO ATL` (184 calls). Two clean runs at this stage advance.
- 3+ clean ramp runs → **full 15** (345 calls). On the first CLEAN full run: write `fanout_anchor = <today>` into the log (the one permitted top-level mutation; runs array remains append-only).
- `fanout_anchor` present → full 15, always.

### 3. Make the calls — sequential per-origin subagents

For each origin in today's set, IN SEQUENCE (never parallel — the reported limit is 1 req/sec), spawn one general-purpose subagent with these exact instructions:

- For each of the 23 destinations, call `search-flight` with: `flyFrom: "<ORIGIN>"`, `flyTo: "<DEST>"`, `departureDate: "<center dd/mm/yyyy>"`, `departureDateFlexRange: 3`, `curr: "USD"`, `sort: "price"`. Wait ≥1 second between calls.
- Save each raw response VERBATIM to `<workdir>/kiwi_<origin>_<dest>.txt`. Oversized tool results that the harness auto-saves to a file: copy/move that file to the same target path. Never paste payload content into your final report.
- On empty results: log the pair and continue. On HTTP 429 / rate-limit phrasing / `MCP error -32603` recurring after one retry: STOP immediately and return `RATE_LIMIT at <origin>→<dest>, call <n>/23` plus the list of files completed so far.
- Return ONLY: a status line per destination (`ok` / `empty` / `error <detail>`) and the file paths written.

Parent behavior: if any subagent returns a rate-limit stop, do NOT spawn further subagents. Skip to step 6, log the partial run with `"status": "stopped_rate_limit"`, and report. (Per-origin files already on disk may still be parsed and upserted — partial data is valid data.)

### 4. Parse — one bash invocation

Build `manifest.json`:

```json
{
  "prefix": "fanout_<YYYYMMDD>_k<k>",
  "window_start": "<window_start>",
  "window_end": "<window_end>",
  "ttl_gate_days": 21,
  "origins": ["LAX","JFK","LGA","EWR","BOS","DFW","ORD","MDW","DEN","SEA","SFO","ATL","MIA","IAD","YUL"],
  "destinations": [
    {"dest": "OPO", "files": ["<workdir>/kiwi_LAX_OPO.txt", "... one per origin that completed"]},
    {"dest": "MAD", "files": ["..."]}
  ]
}
```

Note `origins` always lists all 15 IATAs (it is the flyFrom gate, not the batch list); `files` contains only the files that exist for today's batch. Then:

```
python3 <skill>/scripts/process_kiwi.py --manifest <workdir>/manifest.json --out-dir <workdir>/out
```

Read only the stdout summary table. Fill-rate expectations under the per-airport cap: most pairs should fill 5–7 of 7 slots; flag any destination under 50% aggregate fill in the report.

### 5. Upsert — one end-of-run subagent

Spawn one subagent: read each `<workdir>/out/upsert_<dest>.sql` (23 files) and `execute_sql` each against treverra-dev, sequentially, stopping on first error and returning `FAILED_AT_<DEST>` plus the completed list. On partial failure, re-invoke with the remaining files only — completed destinations must not be re-run (the merge makes re-runs safe but they waste nothing more than time; the point is forward progress).

Verify after: `SELECT count(*) FROM search_cache WHERE date_window_bucket = 'range_<window_start>_<window_end>' AND results @> '[{"source":"kiwi"}]'::jsonb;` — expect 2 × (number of destinations with non-empty results).

### 6. Cleanup — expire superseded rows

Only after a fully successful upsert step (skip on partial runs):

```sql
DELETE FROM search_cache
WHERE results @> '[{"source":"kiwi"}]'::jsonb
  AND window_end < current_date;
```

This is the ONLY delete this skill ever issues. It removes rows whose entire window is in the past.

### 7. Log + report

Append to `runs[]` in the log (append-only; never rewrite prior entries):

```json
{"date": "<today>", "mode": "fanout", "k": <k>, "window": "<start>_<end>",
 "origins": ["..."], "calls": <n>, "rows_upserted": <n>, "deleted_expired": <n>,
 "errors": <n>, "status": "clean|stopped_rate_limit|partial", "notes": "<one line>"}
```

Set/keep `fanout_anchor` per step 2. Then emit the run report (origins, window, k, calls, fill table, rows written, cleanup count, next action). Keep it terse — this lands in the morning brief.

## Recovery protocol

- **Mid-run rate limit:** the partial data already on disk is parsed and upserted (steps 4–5 run on whatever completed). Next day: resume at the SAME ramp stage (do not advance), same formula — the next calendar day naturally searches the next window. Missed windows self-heal next cycle; the edge function's live fallback covers the gap meanwhile.
- **Three rate-limit stops in one week:** pause the skill, flag Josh. Something about the limit assumption is wrong — re-research before resuming.
- **Upsert subagent failure:** re-invoke with remaining SQL files only. If SQL itself errors (not transport), stop and surface the file + error verbatim.
- **Missed day (machine off, etc.):** do nothing special. Run normally on the next day — its k covers the next window; the skipped window stays stale until the next cycle and the live fallback serves it. Optionally run a manual catch-up: invoke the skill with `k_override = <missed k>` after the normal daily run (counts against the monthly budget; check headroom first).

## Budget watch

345 calls/day × 31 = 10,695/month worst case ≈ 71% of the reported 15,000 cap. Catch-up runs and legacy-mode batches eat the remaining ~29% — check the log's monthly running total before any extra run. If any month's total would exceed 13,500 (90%), defer extras to next month.
