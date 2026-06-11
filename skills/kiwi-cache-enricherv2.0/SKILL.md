---
name: kiwi-cache-enricher
description: Augment Treverra's search_cache table with Kiwi.com flight data. v2.0 adds FAN-OUT MODE — the primary mode — a daily rolling job that searches 15 North American origin airports × 23 European destinations on anchor-indexed 7-day windows (1 MCP call per pair, ±3 flex), tiling 140 days of departure coverage (T+14 to ~T+153) on a 20-day refresh cycle inside the 21-day cache TTL. Use whenever the user says "run the kiwi fan-out", "run today's cache window", "enrich the flight cache", or on the daily schedule. Legacy v1.4 batch mode (per-city, 3 calls/dest, 15-day windows) is retained for ad-hoc runs. Parses via bundled scripts/process_kiwi.py (v2.0: any file count per dest, parametrized TTL gate); per-origin subagents make the calls; one end-of-run subagent upserts. Hard-stops on any rate-limit signal.
---

# Kiwi Cache Enricher — v2.0 (fan-out mode)

Built under PRD-kiwi-fanout.md (signed off 2026-06-11). The pristine v1.4 skill lives in the sibling folder `kiwi-cache-enricher/` — never modified, per the project's skill-versioning rule.

## What changed from v1.4

1. **Fan-out mode is the new primary mode.** A daily scheduled run covering the full origin×destination matrix for ONE anchor-indexed 7-day date window per day, instead of one origin city per day. Legacy v1.4 batch mode is retained unchanged (see "Legacy mode" at the bottom).
2. **Read-side contract updated — supersedes a v1.2 locked decision.** The Edge Function (`search-flights` v36, deployed + committed 2026-06-11) now serves cached Kiwi data by **union-of-overlapping-rows**: it merges every fresh Kiwi row whose window overlaps the user's requested range. The v1.2 rationale "7-day windows provide no value because the overlap contract requires containment" is obsolete — disjoint 7-day rows now serve every query shape (flexible ±1 to ±15 and explicit ranges up to 31 days).
3. **TTL alignment: 21 days, not 5.** The Edge Function's `CACHE_TTL_DAYS` is 21. The merge-SQL freshness gate is now parametrized (manifest field `ttl_gate_days`, default 21). All v1.4 references to a 5-day TTL are obsolete.
4. **Parser accepts any per-destination file count** (`len(files) >= 1`). Fan-out mode supplies one file per origin airport (up to 15) per destination; legacy mode still supplies 3.
5. **Date floor: 14 days in fan-out mode** (per the signed-off PRD; coverage begins at T+14). Legacy mode keeps its +56 default / 30-day floor.
6. **Rate-limit knowledge updated.** The official Kiwi MCP (`mcp.kiwi.com`) is reported at **1 req/sec and 15,000 req/month** (third-party listings — NOT confirmed in official docs; treat as a planning ceiling). Fan-out budget: 345 calls/day ≈ 10,350/month ≈ 69% of the cap. Pace calls ≥1s apart. The hard-stop-on-429 protocol is unchanged and remains mandatory.
7. **Stale-row cleanup.** Each cycle writes new cache keys (windows shift +20 days in absolute terms every cycle), so superseded rows accumulate. After a successful run, delete Kiwi-sourced rows whose `window_end < current_date` (departed dates serve no one). This is the only DELETE the skill ever issues.
8. **Run logging.** `kiwi_cache_log.json` (append-only, `Mission-Control/treverra/data/`) gains a top-level `fanout_anchor` date and per-run entries with the window index.

## Fan-out mode

### The matrix (locked by PRD sign-off, 2026-06-11)

**Origins — 15 NA airports, airport-level `flyFrom` (one call per airport, NOT city names):**

```
LAX JFK LGA EWR BOS DFW ORD MDW DEN SEA SFO ATL MIA IAD YUL
```

**Destinations — 23 European airports:**

```
Published hubs (9):  OPO MAD LIS KEF ORY BRU DUB NAP BCN
Additional EU (14):  CDG LHR FCO AMS IST MUC FRA ZRH VIE PRG ATH BER MXP CPH
```

One-way only. 1 adult, economy, USD, sort: price.

### Window math (anchor-indexed)

- `A` = `fanout_anchor` from `kiwi_cache_log.json` — the calendar date of cycle day 0, set once on the first clean full-ramp day. If absent, the run is still in ramp (see runbook).
- On run date `D`: `k = (D − A) mod 20` (whole days).
- `window_start = D + 14 + 6k` · `window_end = window_start + 6` · `center = window_start + 3`.
- One MCP call per (origin, destination): `departureDate = center` (dd/mm/yyyy), `departureDateFlexRange: 3` → covers exactly [window_start, window_end].

Why this works: within one cycle the 20 windows tile `[A+14, A+153]` contiguously (7 days × 20 = 140 days). Each window is re-searched every 20 days — always inside the 21-day TTL. Every window is ≥14 days out on the day it's searched. The 105-results-per-call cap is dedicated to a single origin airport per call (the v1.4 spec's "Phase C" escalation, now the default), so per-pair fill rates should be high — monitor the parser's fill % output.

### Daily volume

| Ramp stage | Origins | Calls/day |
|---|---|---|
| Day 1 | 3 (JFK, LAX, ORD) | 69 |
| Days 2–3 | 8 (+ EWR, BOS, MIA, SFO, ATL) | 184 |
| Day 4+ (full) | all 15 | 345 |

Anchor is set on the first clean full-volume day. Until then, k is computed as if that day will be day 0 — ramp days re-search the day-0 window (harmless; ON CONFLICT merges).

### Run procedure

The operational step-by-step lives in `scripts/runbook.md` — follow it exactly. Summary: validate connectors → compute k + window → sequential per-origin subagents make the 23 calls each (≥1s spacing, raw responses to files, paths only back to parent) → parent builds manifest → `process_kiwi.py` once → one upsert subagent executes the 23 SQL files → cleanup DELETE → append log entry → report.

### Hard rules (unchanged from v1.4 unless noted)

- **Any rate-limit signal (HTTP 429 or equivalent): stop the entire run immediately**, log the exact failure point, report. Three signals in one week → pause the skill, flag operator.
- Writes target **treverra-dev** (`cxqcdjbuxetwecztmkxe`) only. Never prod.
- NormalizedResult schema, dual-region writes (`north_america` + `NULL`→`all`), dollar-quoted JSONB upserts, ON CONFLICT merge by (origin_iata, depart_date) with new-wins — all per v1.4.
- `kiwi_cache_log.json` is append-only.
- Raw Kiwi payloads (~100KB each) must NEVER transit the parent context — subagents write files; the parent reads only the parser's summary table.

## Schema contract

Unchanged from v1.4 except TTL: rows fresh within **21 days**; overlap lookup is now union-of-overlapping-rows (v36). Canonical reference: `tooling-docs/search_cache_handoff.md` in the Treverra repo (note: its containment-lookup description predates v36).

## Legacy mode (v1.4 behavior, retained)

Invoked when the operator asks for a specific city/destination batch rather than the daily fan-out (e.g. "enrich the cache for New York"). Behavior is exactly the v1.4 spec in the sibling `kiwi-cache-enricher/` folder: per-city batches, 3 calls per destination (D−5/D/D+5, flex ±3), 15-day windows, +56-day default target with 30-day floor. The v2.0 parser is backward-compatible (3-file manifests still validate); pass `"ttl_gate_days": 21` in legacy manifests too — the old hardcoded 5-day gate was aligned to a TTL that no longer exists.
