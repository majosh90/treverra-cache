---
name: kiwi-cache-enricher
description: Augment Treverra's search_cache table with Kiwi.com flight data for North American origin corridors. Use this skill whenever you want to enrich the cache for a batch of origin cities — manually invoked in chat or run on a schedule in Cowork. For each origin × destination, the skill makes 3 Kiwi MCP calls (target date ±5 days, flex ±3), filters to direct + 1-stop itineraries, normalizes to NormalizedResult schema, and merges into a 15-day cache row per destination (×2 region keys) via Supabase MCP. v1.4 emits ON CONFLICT merge SQL so cross-origin refreshes coexist (e.g. an LAX run no longer wipes NYC's just-written results). Parses via bundled scripts/process_kiwi.py; delegates upsert to one end-of-run subagent. See scripts/runbook.md. Conservative: 1 city/day burn-in, raising to 2/day after a clean week. Stops immediately on any rate-limit signal or persistent error.
---


# Kiwi Cache Enricher — v1.4

## What changed from v1.3

A single, narrow fix: cross-origin cache merges instead of overwrites.

**The bug v1.4 fixes.** v1.2 and v1.3 used `ON CONFLICT (cache_key) DO UPDATE SET results = EXCLUDED.results` — a straight overwrite. The reasoning chain in the v1.2 spec ("Kiwi-sourced rows from prior runs are stale relative to fresh Kiwi data") only addressed the same-origin re-run case. It did not consider that each cache row is supposed to hold results from **multiple origins** for the same destination/window/region. The cache_key is `destination | region | window | trip_type` with no origin component — both NYC and LAX origins write to the same key (e.g. `MAD|north_america|range_2026-07-08_2026-07-22|one_way`).

Symptom in dev (observed 2026-05-22): every 2026-07-08 → 2026-07-22 cache row contained zero LAX-area origins despite a scheduled LAX run the night before. The most plausible reconstruction is that the LAX run succeeded at ~20:00, then NYC's smoke run at ~21:00 the same evening overwrote all 16 cache rows it touched, then NYC's Batch 1 (next day) and Batch 2+3 (the day after) refreshed those NYC-only rows. The bug had been silently destroying data on every cross-origin refresh.

**The fix.** v1.4 restores merge behavior (similar in spirit to v1.1 but using a cleaner Postgres-native expression):

1. The `ON CONFLICT DO UPDATE` clause now computes `results` as a UNION of `EXCLUDED.results` (new write) and `search_cache.results` (existing row's pre-update value).
2. The existing-side is gated by TTL: if `updated_at > now() - interval '5 days'` the existing array is included; otherwise it's treated as empty (stale rows are cache-miss to the Edge Function anyway).
3. The combined set is deduped by `(origin_iata, depart_date)`, with the new write winning on collision (so same-origin re-runs replace their old entries with fresh prices).
4. The merge expression lives entirely inside the `DO UPDATE SET results = ...` clause — no extra round-trips, atomic at write time.

Tested 2026-05-22 against dev with three cases: cross-origin coexistence (JFK + LAX same date both survive), same-origin re-run (new JFK price wins over old), and stale-existing TTL gate (existing dropped if >5d). All pass.

**Implementation surface.** Only `process_kiwi.py`'s `emit_upsert_sql()` function changes — it now embeds the merge expression in the `ON CONFLICT` clause. The bash workflow, manifest schema, parser filters, NormalizedResult shape, end-of-run subagent dispatch, and runbook flow are all unchanged from v1.3.

**No change to:** Kiwi call protocol, 105-cap awareness, NormalizedResult schema, dual-region writes, 5-day TTL, 30-day floor, region gate, dedup-cheapest rule for the in-window filter pipeline, retry-once policy, rate-limit stop protocol, 1 origin/day burn-in cadence, locked design decisions, canonical schema reference.

**Follow-up (out of v1.4 scope).** The cleanest long-term fix is adding an `origin_city` component to `cache_key`, so each origin owns its own row and overwrite is correct. That requires a coordinated Lovable-side change (the Edge Function's overlap lookup would need to UNION across origin keys at read time). Tracked for v1.5+. Until then, v1.4's in-row merge handles the multi-origin case cleanly.

## What changed from v1.2

Material changes after the 2026-05-22 NYC Batch 2+3 run revealed that the v1.2 control flow burned more tokens than it needed to. Three changes; no schema or contract changes.

1. **One bash invocation parses every destination.** v1.2 spawned one subagent per destination to apply the filter pipeline to that destination's 3 Kiwi response files. The parsing work is deterministic and identical across destinations — an LLM in the middle was redundant. v1.3 bundles `Kiwi-Enricher/process_kiwi.py`, which reads a manifest of `(dest, [3 file paths])` entries, runs the full filter pipeline (stops ≤ 1, origin gate, window clip, dedup, normalize), and emits per-destination `.json` + `.sql` artifacts. The parent runs it once via bash and reads only a compact summary table.

2. **One end-of-run subagent does all upserts.** v1.2 had the parent read each per-destination SQL file into context and re-type it as the `query` parameter to `execute_sql` — pure shuttling. v1.3 generates the per-destination SQL files via the parser, then delegates the entire upsert step to one subagent that reads files from disk and pushes them to Supabase MCP itself. The parent never sees the SQL bulk.

3. **Operational runbook split out.** The "how to run a batch" content is now in `Kiwi-Enricher/runbook.md`. This spec keeps the rationale, schema contract, locked decisions, and follow-ups. Read the runbook to execute a run; read this spec to propose changes.

No change to: Kiwi call protocol (3 calls per destination, ±3 flex, USD, sort:price), 105-cap awareness, NormalizedResult schema, dual-region writes, 5-day TTL, 30-day floor, region gate, dedup-cheapest rule, retry-once policy on transient `fetch failed` / `MCP error -32603`, rate-limit stop protocol, 1 origin/day burn-in cadence, all locked design decisions, and the canonical schema reference at `tooling-docs/search_cache_handoff.md`.

Expected savings (measured against the 2026-05-22 NYC Batch 2+3 run): roughly half the per-run token usage. See `Kiwi-Enricher/runbook.md` § "Why this saves tokens" for the breakdown.

## What changed from v1.1

Material changes after the v1.1 smoke run on 2026-05-20 revealed three independent mismatches between the v1.1 spec and the actual Edge Function code. The Lovable-side handoff `kiwi_integration_handoff_v1.md` landed Items 1–5 (overlap detection, schema columns, TTL bump, source enum, write-back rules); this v1.2 spec aligns Cowork's writes with the now-locked contract. Canonical schema reference: `tooling-docs/search_cache_handoff.md` in the Treverra repo.

1. **Result-object schema rewritten to `NormalizedResult`.** Field names now match the Edge Function's `NormalizedResult` interface exactly: `depart_date` (not `departure_date`), `stops` as a scalar count (not a `layovers` array), `duration_minutes` (not seconds), with `airline: null` and `distance_km: 0` for Kiwi rows. Drops the fields the Edge Function doesn't read: `currency`, `deeplink`, `origin_city`, `destination_city`, `layovers` array.

2. **Cache key date window matches Treverra UI defaults.** v1.1 wrote single-date windows (`range_2026-07-15_2026-07-15`) that were valid keys but practically unreachable — no user search ever picked exactly that window. v1.2 writes **15-day windows** (`range_{D-7}_{D+7}`) matching the most common UI default. To populate a full 15-day window from Kiwi's 7-day flex max, the enricher now makes **3 Kiwi calls per destination per refresh** (centered at D-5, D, and D+5), merges results, and writes one row.

3. **Layovers-undefined fix.** Kiwi's response omits the `layovers` field entirely for direct flights rather than returning an empty array. v1.1 spec's filter logic `result.layovers.length > 1` would TypeError on direct flights. v1.2 explicitly treats missing `layovers` as 0 stops.

4. **Dual-region writes.** Each Kiwi dataset is written to **two cache rows** per destination — one with `region_filter = 'north_america'`, one with `region_filter = NULL` (cache_key has `"all"` per the Edge Function's `computeCacheKey` logic). Without the second write, region-agnostic user searches miss the cache entirely.

5. **All required columns populated on upsert.** v1.2 writes `cache_key`, `destination_iata`, `region_filter`, `date_window_bucket`, `window_start`, `window_end`, `trip_type`, and `results`. The `window_start`/`window_end` columns are the substrate for the Edge Function's overlap-aware lookup; without them, the row is invisible to overlap detection.

6. **TTL aligned to 5 days** (Edge Function `CACHE_TTL_DAYS` constant, bumped from 4 in the Lovable handoff). Rows older than 5 days are treated as miss by the Edge Function and refreshed.

7. **Origin-region gating before write.** Each Kiwi result's `flyFrom` IATA is checked against the `airports` table (`region = 'north_america'`). Unrecognized or wrong-region origins are dropped before write — defensive, since the Edge Function's region filter would drop them at read time anyway. All 22 Tier-1 NA IATAs verified present and correctly tagged on 2026-05-20.

8. **Direct-flight comparison explicitly out of scope.** Deferred to v1.5 per Josh's decision. Cowork does not write `direct_{home_airport}_{destination}` style cache rows in v1.2; the Edge Function wouldn't read them.

9. **Cadence adjusted for the higher call volume.** Three Kiwi calls per destination × 20 destinations = 60 calls per origin city per refresh. To stay conservative while Kiwi rate limits remain unknown, v1.2 starts at **1 origin city per day** (60 calls/day) for a one-week burn-in. If clean, optionally raise to 2 cities/day (120 calls/day) in week 2.

A separate follow-up — not part of this skill — is to add a website-side notice that flight cache data is most reflective of departures 1–3 months out. Tracked outside this spec.

---

## Architectural context

**The Supabase Edge Function never calls Kiwi.com directly.** Treverra doesn't qualify for the Tequila API partnership; the Kiwi MCP wrapper lives only inside Claude (Cowork). Therefore:

- **Cowork's role:** write Kiwi-sourced rows directly into `search_cache` via the Supabase MCP connector.
- **Edge Function's role:** read those rows the same way it reads self-written rows.

The Edge Function applies overlap-aware lookup on exact-match miss: it finds Kiwi-sourced rows whose `[window_start, window_end]` **fully contains** the user's requested date window, then filters cached results to the user's window and returns them. This is what makes pre-population valuable — a single 15-day Kiwi cache row serves any user search of 3–15 days that fits inside.

## What this skill does

This skill enriches `search_cache` with live flight data from the Kiwi.com MCP connector for North American origin corridors. It pre-populates 15-day date windows centered on a target departure date (default: today + 56 days), so that user searches falling inside those windows hit the cache and serve Kiwi inventory rather than burning SerpApi quota on fresh upstream calls.

This skill does NOT run at user search time. It's a background enrichment process — Cowork-scheduled or manually triggered.

## What this skill does NOT do

- It does NOT call region-level destinations. `flyTo` must always be a specific city or airport IATA. Tested and confirmed in v1.0: "Europe", "western-europe", "EU", "anywhere" all fail or return nonsense.
- It does NOT surface multi-stop itineraries. Direct (0 stops) and 1-stop only. The `layovers` field is missing on direct flights — treat missing as 0, not as an error.
- It does NOT write the `home_airport → destination` direct-flight cache rows. Deferred to v1.5.
- It does NOT write fields the Edge Function doesn't read: no `currency`, no `deeplink`, no `origin_city`, no `destination_city`, no `layovers` array. Stick to `NormalizedResult`.
- It does NOT write to treverra-prod directly. All writes target **treverra-dev** (project `cxqcdjbuxetwecztmkxe`) unless the operator explicitly overrides with a confirmed prod instruction.
- It does NOT query target dates fewer than 30 days from today.
- It does NOT continue a run after observing a rate-limit signal or connector error.

## Required MCP connectors

Both must be connected and active in the current session:

- **Kiwi.com MCP** (tool: `search-flight`) — for flight data queries
- **Supabase MCP** (tool: `execute_sql`) — for `search_cache` read/write against treverra-dev

If either is unavailable, abort with a one-line report.

## Inputs the skill expects

1. **Batch of origin cities for today** — 1 city in week 1 of v1.2 (60 calls/day floor); up to 2 cities/day after a week of clean runs.
2. **Target destinations** — list of destination IATA codes to query for each origin. If not provided, use the default destination list below.
3. **Target date (center)** — the central departure date for the 15-day window, in `YYYY-MM-DD` format. If not provided, default to today + 56 days. If fewer than 30 days from today, abort.
4. **Environment** — `dev` (default) or `prod`. Default to `dev`.

## Origin city list (unchanged from v1.1)

```
New York, Los Angeles, Chicago, Miami, San Francisco,
Boston, Washington DC, Atlanta, Seattle, Dallas
```

The Kiwi connector disambiguates each metro to its constituent airports automatically. All resulting IATAs are filtered against `airports.region = 'north_america'` before write.

## Default destination list (unchanged from v1.1)

```
Europe top tier (9):     LHR, CDG, FCO, BCN, AMS, MAD, LIS, DUB, CPH
Asia-Pacific (5):        NRT, ICN, HKG, SIN, BKK
LATAM / Caribbean (5):   MEX, GRU, CUN, PTY, EZE
Other (1):               IST
```

Post-launch (Phase 2), replace this list with the top 20 destination IATAs from `saved_searches` analytics.

---

## Step-by-step workflow

Follow in order. Do not skip steps.

### Step 1: Validate connectors

Confirm both Kiwi.com and Supabase MCP connectors are available. If either is missing:

```
ABORT: Required connector unavailable — [connector name]. Reconnect and re-invoke.
```

### Step 2: Resolve and validate the target date

- If operator provided a target date, use it. Else default to `today + 56 days` in `YYYY-MM-DD` format.
- If the resolved target date is fewer than 30 days from today:

```
ABORT: Target date {date} is fewer than 30 days from today. Treverra cache enrichment targets +30 days minimum.
```

Compute the 15-day window: `window_start = target - 7 days`, `window_end = target + 7 days`. The three Kiwi call centers are at `target - 5`, `target`, and `target + 5`.

### Step 3: Confirm the batch

State clearly what will be processed:
- Origin city (1 in v1.2 week 1; up to 2 thereafter)
- Destination list (count + any non-default overrides)
- Target date (center) and the resulting 15-day window (`window_start` through `window_end`)
- Target environment (dev or prod)

Wait for operator confirmation in interactive mode. In headless Cowork mode, proceed after logging the batch plan.

### Step 4: For each origin city × destination, make 3 Kiwi calls

Per (origin, destination), call the Kiwi connector three times with these parameters:

```
Kiwi.com:search-flight
  flyFrom: {origin city name}
  flyTo: {destination IATA or city name}
  departureDate: {center date in dd/mm/yyyy format}
  departureDateFlexRange: 3
  curr: USD
  sort: price
```

Where `{center date}` cycles through:
- `target - 5 days` (covers `target - 8` through `target - 2`, clipped to `target - 7` through `target - 2`)
- `target` (covers `target - 3` through `target + 3`)
- `target + 5 days` (covers `target + 2` through `target + 8`, clipped to `target + 2` through `target + 7`)

Combined coverage: full 15-day window with overlap on `target - 3, -2, +2, +3` (4 days of double-coverage; deduplication handles this in Step 5).

**On success:** proceed to Step 5 after all three calls complete for this (origin, destination) pair.

**On empty result on any of the three calls:** log `[SKIP] {origin} → {destination} (call {N}/3): no results returned in window` and continue with the remaining calls. Don't abort the whole pair on a single empty call.

**On error response or rate-limit signal (HTTP 429 or equivalent) on any call:** log `[RATE LIMIT / ERROR] {origin} → {destination} (call {N}/3): {error detail}`. Stop the entire run immediately. Do not process further (origin, destination) pairs. Report (see Step 7).

**On connector unavailability mid-run:** abort the run and report.

### Step 5: Parse via bash (`process_kiwi.py`)

**v1.3 change.** Do not spawn per-destination subagents. Instead, write a single `manifest.json` describing the run, then invoke the bundled parser once via bash. See `Kiwi-Enricher/runbook.md` for manifest shape and exact invocation.

The parser applies five transformations in order across the combined results from the three calls for each (origin, destination) pair — identical filter logic to v1.2, just implemented in deterministic Python instead of LLM-mediated steps:

**5a. Filter stops.** Drop any result where `layovers.length > 1`. **Treat missing `layovers` field as 0 layovers** (direct flight; keep it). Keep only direct (0 layovers) and 1-stop (1 layover) itineraries.

**5b. Window clip.** Each itinerary carries its own `departure.local`; the parser extracts the date portion as YYYY-MM-DD and drops anything outside `[window_start, window_end]`.

**5c. Origin gate.** The manifest's `origins` list (operator-supplied) defines the allowed `flyFrom` IATAs. Anything else is dropped. This is the in-script substitute for the v1.2 "airports table region gate" — the operator is responsible for supplying the correct IATAs for the origin city. (Defensively, the `airports` table is still the system-of-record; the gate just moved from a runtime DB lookup to a manifest input.)

**5d. Dedup by (depart_date, origin_iata).** Cheapest itinerary wins within each unique `(date, origin)` slot across all three calls' merged results.

**5e. Map to NormalizedResult.** For each surviving itinerary:

```json
{
  "origin_iata":      "<from result.flyFrom>",
  "destination_iata": "<from result.flyTo>",
  "depart_date":      "<YYYY-MM-DD from result.departure.local>",
  "return_date":      null,
  "price":            "<from result.price, numeric>",
  "airline":          null,
  "stops":            "<0 if layovers field missing, else result.layovers.length>",
  "duration_minutes": "<result.totalDurationInSeconds / 60, integer>",
  "distance_km":      0,
  "source":           "kiwi"
}
```

Note: `airline = null` and `distance_km = 0` are intentional for Kiwi rows per the canonical doc. Do not attempt to compute distance or fabricate an airline value.

The parser emits `<prefix>_<dest_lower>.json` (the normalized array + stats) and `upsert_<dest_lower>.sql` (the ready-to-execute INSERT for both region keys) per destination. It also prints a compact summary table to stdout — that is the parent's only view into the parse step.

### Step 6: Delegate upsert to one end-of-run subagent

**v1.3 change.** Do not read each `upsert_<dest>.sql` file into the parent's context and re-type it as the `execute_sql` query parameter. Instead, after the parser finishes, hand off the entire upsert step to a single general-purpose subagent. The subagent reads SQL files from disk and pushes them to Supabase MCP itself — the parent never sees the SQL bulk.

For each destination, the parser has already produced `upsert_<dest_lower>.sql` containing the canonical two-row upsert pattern below. The subagent's job is to read each file and call `execute_sql` with the file contents as the `query` parameter, sequentially, stopping immediately on any error.

The schema contract for the two rows the parser emits per destination (unchanged from v1.2):

**Row A (north_america):**
```
cache_key:          {dest}|north_america|range_{window_start}_{window_end}|one_way
region_filter:      'north_america'
results:            [merged NormalizedResult array]
```

**Row B (region-agnostic):**
```
cache_key:          {dest}|all|range_{window_start}_{window_end}|one_way
region_filter:      NULL
results:            [same merged array as Row A]
```

Both rows share `destination_iata`, `date_window_bucket`, `window_start`, `window_end`, `trip_type='one_way'`, and `results`. Per the Edge Function's `computeCacheKey`, NULL `region_filter` produces `"all"` in the cache_key string. (The canonical handoff doc has an inconsistency at line 125 referring to it as `"any"` — the code says `"all"`, follow the code.)

**Upsert pattern (single SQL statement with `ON CONFLICT`, emitted by the parser):**

```sql
INSERT INTO search_cache (
  cache_key, destination_iata, region_filter, date_window_bucket,
  window_start, window_end, trip_type, results
) VALUES
  ({row_a}),
  ({row_b})
ON CONFLICT (cache_key) DO UPDATE SET
  results = (
    SELECT jsonb_agg(r ORDER BY (r->>'depart_date'), (r->>'origin_iata'))
    FROM (
      SELECT DISTINCT ON ((r->>'origin_iata'), (r->>'depart_date')) r
      FROM (
        SELECT r, 1 AS prio FROM jsonb_array_elements(EXCLUDED.results) r
        UNION ALL
        SELECT r, 2 AS prio FROM jsonb_array_elements(
          CASE WHEN search_cache.updated_at > now() - interval '5 days'
               THEN search_cache.results
               ELSE '[]'::jsonb END) r
      ) combined
      ORDER BY (r->>'origin_iata'), (r->>'depart_date'), prio ASC
    ) deduped
  ),
  window_start = EXCLUDED.window_start,
  window_end = EXCLUDED.window_end,
  date_window_bucket = EXCLUDED.date_window_bucket,
  updated_at = now()
RETURNING cache_key, jsonb_array_length(results) AS rc, (xmax = 0) AS is_insert;
```

The `updated_at = now()` is technically redundant because the `update_search_cache_updated_at` BEFORE UPDATE trigger overwrites it anyway — but explicit is clearer.

**Merge behavior on conflict (v1.4):** the `results` array is computed as the dedup-by-(origin_iata, depart_date) UNION of `EXCLUDED.results` (new write, prio=1) and `search_cache.results` (existing row, prio=2). Prio=1 wins on collision, so a same-origin re-run replaces its old entries with fresh prices, while cross-origin entries coexist. The existing side is gated by the 5-day TTL — if `updated_at > now() - interval '5 days'` it's included; otherwise treated as empty (since the Edge Function would treat stale rows as cache-miss anyway).

This restores the merge intent of v1.1 (which v1.2 incorrectly removed when it switched to overwrite). The v1.2 overwrite reasoning ("prior Kiwi rows are stale relative to fresh data") only held for same-origin re-runs; it silently destroyed prior-origin data on every cross-origin refresh.

**Why merge in SQL rather than Python.** Two reasons. First, atomicity — the Postgres ON CONFLICT clause computes the merged value in a single statement, with no SELECT-then-UPDATE race window. Second, no extra round-trips — process_kiwi.py emits one SQL file per destination, and the end-of-run subagent runs each one as it would have under v1.3. No fetch-existing-state step required.

**Edge Function read-side semantics are unchanged.** v1.4 only changes what gets written to the `results` array on conflict. Reads still hit `cache_key`, still filter by origin_iata IN (user's home airports), still serve from cache when fresh and from upstream when not. The Edge Function does not need any modification for v1.4.

**Future-proofing.** If a future v1.5 lands the Lovable-side cache_key redesign that adds `origin_city` (so each origin owns its own row), the merge logic becomes unnecessary and the conflict policy can switch back to overwrite — at that point, `EXCLUDED.results` would always be the correct full value for that key. v1.4 is designed to coexist with that future change without data loss; until then, the merge handles the multi-origin case cleanly.

**Recovery on partial failure:** if the upsert subagent returns `FAILED_AT_<DEST>` with a `completed` map, those destinations are already in the cache — do not redo them. Re-invoke the subagent with the remaining destinations only. See `Kiwi-Enricher/runbook.md` for the full recovery protocol.

### Step 7: Report

After the batch completes (or after an early stop), output a structured run report:

```
## Kiwi Cache Enricher v1.2 — Run Report
Date: {today}
Environment: {dev|prod}
Status: {COMPLETE | STOPPED — rate limit | STOPPED — error | ABORTED — connector unavailable | ABORTED — target date too close}

### Batch processed
- Origin city: {city name}
- Destinations queried: {count}
- Target date (center): {date}
- Window covered: {window_start} through {window_end} (15 days)
- Kiwi calls per (origin, destination): 3 (centers at D-5, D, D+5)

### Results
- Total Kiwi calls made: {count}
- Cache rows written/updated: {count}
- Destinations with empty results after filter: {list or "none"}
- Origin IATAs dropped by region gate: {list or "none"}
- Errors / rate limit signals: {detail or "none"}

### Running monthly Kiwi call count
- Calls this run: {count}
- Estimated calls this month to date: {count}

### Recommended next action
- {e.g., "Run tomorrow with Los Angeles" | "Wait 24h — rate limit hit at destination N" | "Hold at 1 city/day for the rest of the burn-in week"}
```

---

## Schema contract (canonical)

The full table schema, sample row, and consumer contract live in the Treverra repo at `tooling-docs/search_cache_handoff.md`. This v1.2 spec was written against that doc as of 2026-05-20. If the schema changes on the Lovable side, the canonical doc is regenerated (per the persistent process rule); update this spec to match.

Key contract points (restated for quick reference):

- **TTL: 5 days.** Rows older than 5d are treated as miss.
- **Overlap lookup contract:** the Edge Function finds Kiwi rows where `window_start ≤ user.date_start AND window_end ≥ user.date_end`, filtered by destination/region/trip_type, ordered by `updated_at desc limit 1`, requires `source = "kiwi"` in results, requires TTL fresh. Cowork rows must populate `window_start` and `window_end` for this to work.
- **No write-back from overlap hits.** The Edge Function does NOT pollute the exact-match `cache_key` with a filtered subset from an overlap hit. Cowork's writes are the only path for Kiwi data into the cache.
- **`update_search_cache_updated_at` trigger.** Every UPDATE on `search_cache` auto-overwrites `updated_at` to `now()`. If you need to backdate a row for testing TTL behavior, you must disable the trigger first (or insert a new row directly bypassing UPDATE).

## Rate-limit protocol

Kiwi connector rate limits remain unknown.

- **On any rate-limit signal:** stop the run immediately. Log the exact point of failure (origin, destination, call number). Wait 24h before resuming at 1 city/day (no change from v1.2 default; if v1.2 has been running at 2/day, drop back to 1/day).
- **On three rate-limit signals in one week:** pause the skill entirely. Flag for operator review.
- **On clean runs for 1 week at 1 city/day:** raise to 2 cities/day. Watch for signals after the increase.
- **On clean runs for 2 weeks at 2 cities/day:** hold. Don't raise further; the throughput math is already adequate.

## Throughput math under v1.2

- Per destination per refresh: 3 Kiwi calls (D-5, D, D+5 centers), 2 cache rows written (NA-region + region-agnostic)
- Per origin city per refresh: 20 destinations × 3 calls = 60 Kiwi calls; 40 cache rows
- Per day (1 city/day, week 1): 60 calls, 40 rows
- Per day (2 cities/day, week 2+): 120 calls, 80 rows
- Full 10-city NA-origin matrix refresh time at 2 cities/day: 5 days (matches 5-day TTL — matrix stays continuously warm)
- Coverage per row: 15 days of inventory (full window), surfaced to any user search of 3–15 days that fits inside

## Cleanup actions

- **2026-05-20:** 14 orphaned smoke-test rows (single-date keys from v1.1) were deleted from dev `search_cache` as part of the v1.2 prep. Confirmed clean.

## Known Kiwi MCP constraint — the 105-result per-call cap

**Confirmed during v1.2 smoke run on 2026-05-20.** The Kiwi MCP wrapper hard-caps responses at **exactly 105 itineraries per call** regardless of true market depth on the corridor. All six smoke-run calls (NY→LIS ×3, NY→MAD ×3) returned identical counts of 105. This pattern was also visible in v1.1 single-call smoke data; the cap is consistent.

### What this means in practice

For the v1.2 cheapest-per-(date, origin) use case, 105 itineraries across 7 dates × 3 NYC airports ≈ 5 itineraries per (date, origin) slot. After dedup we keep 1 per slot, so the cap usually provides adequate headroom — but two failure modes have already shown up:

1. **Corridors with deep direct-flight inventory crowd out 1-stop alternatives.** Smoke run example: NY→MAD has dense direct service (which sorts to the top of the cap'd 105), pushing LGA's 1-stop options off the end. Result: LGA→MAD gaps on 6 of 15 dates (07-09, 07-10, 07-11, 07-16, 07-17, 07-18). JFK→MAD coverage was complete because JFK got the cheapest direct slots.

2. **Sparse origins lose to dense origins on shared corridors.** When the 105 slots are dominated by one or two airports' itineraries, secondary airports may have zero representation despite having real (just less price-competitive) options.

Note that NY→LIS in the same smoke run had only 1 missing slot (44 of 45). LIS has thinner direct service, leaving more cap room for variety. Expect coverage rates to vary significantly by corridor — denser corridors (LHR, CDG, FCO) likely lose more secondary-origin coverage than thinner ones (CPH, DUB).

### Recommended solutions (in escalation order)

**Phase A — accept and observe (current v1.2 behavior).** Run the spec as written. Monitor per-destination coverage rates across multiple weeks. If aggregate gap rate stays under ~25% (i.e., we hit ≥34 of 45 expected slots per destination), the cap is acceptable.

**Phase B — targeted second-pass for short-covered origins (v1.2.1 if needed).** If a specific (origin, destination) pair shows persistent gaps across multiple refreshes, re-run that pair as a dedicated Kiwi call from a single origin metro mapped to that specific airport (e.g., `flyFrom: "LGA"` instead of `flyFrom: "New York"`). The cap still applies, but with the call dedicated to one origin, all 105 slots go to that origin's itineraries. Cost: +1 call per problem pair per refresh.

**Phase C — fan out to per-origin calls by default (v1.3 escalation).** Replace the current 3-call (center, ±5 days) pattern with a 9-call pattern: 3 calls × 3 origins (JFK, EWR, LGA, etc., mapped to single-airport `flyFrom`). Per destination: 9 calls instead of 3 — call volume triples. Cost: 1 origin city/day budget becomes 180 calls/day instead of 60. Reserve for cases where Phase B targeted runs are too frequent to justify the manual overhead.

Decision-making rule: don't escalate until observability shows the cap is hurting user-facing data quality. The cap is a known constraint to plan around, not a bug to fix urgently.

## Locked design decisions

These were resolved during planning (2026-05-19 through 2026-05-20) and should not be re-litigated without strong new evidence:

- **15-day cache windows from 3-call Kiwi orchestration.** Matches Treverra UI defaults. Smaller windows (7-day) provide no value to typical user searches because the overlap contract requires *containment*, not just intersection.
- **Dual-region writes per destination.** NA-region (`'north_america'`) and region-agnostic (`NULL` → cache_key `"all"`). Both UI paths covered.
- **Direct flight comparison deferred to v1.5.** Cowork does not write home_airport corridors in v1.2.
- **Stops filter is post-fetch** because the Kiwi MCP wrapper does not expose `maxStopovers`. Missing `layovers` field on direct flights is treated as 0 stops, not an error.
- **Target date defaults to today + 56 days** with a hard 30-day floor.
- **No Sydney in v1.2.** No second-tier Europe (PRG, BUD, VIE, ATH). Buenos Aires (EZE) is in.
- **Cadence starts at 1 city/day in week 1, raises to 2/day in week 2 if clean.** Higher call volume than v1.1 (3x) justifies more conservative start.

## Follow-up items (out of skill scope)

Track these separately — they are not part of this spec:

- **Website notice:** Add a UI element to the search results page indicating that flight cache data is most reflective of departures 1–3 months from today. Owner: Lovable app frontend.
- **Phase 2 destination list:** Once `saved_searches` accumulates user analytics, replace the static default list with a top-20 query.
- **v1.5 — Kiwi-aware direct-flight comparison.** Requires Edge Function code change (the deferred Item 6 from the Lovable handoff). Cowork would add a new enrichment pattern writing `home_airport → destination` corridors.
- **Doc fix on the Lovable side:** `tooling-docs/search_cache_handoff.md` line 125 says NULL region_filter produces `"any"` in cache_key, but the Edge Function code says `"all"`. Flag for correction in the next schema-handoff regeneration.
- **Wider date windows post-launch.** If user analytics show searches commonly exceed 15 days, increase to 21-day or 30-day windows. Would require additional Kiwi calls (5 or 7 per destination), with corresponding cadence implications.
