# PRD — kiwi-enricher service (Code-layer migration of kiwi-cache-enricher)

**Owner:** Josh · **Status:** APPROVED-PENDING-BUILD (open questions resolved 2026-06-04) · **Date:** 2026-06-03
**Replaces (operationally):** the `kiwi-cache-enricher` Cowork skill (which stays installed as fallback)
**Lives at (proposed):** `Treverra/tools/kiwi-enricher/` (sibling to `tools/import-post/`)

## 1. Problem

The flight cache (`search_cache` in `treverra-dev`) is refreshed by an agent skill. Every Kiwi search payload must transit the model's context window, which caps throughput at 1–2 cities/day (the v1.3/v1.4 token optimizations already squeezed everything *around* the payloads; the payloads themselves are irreducible inside an agent). Result: as of 2026-06-03, **21/21 monitored corridors are stale or missing**. The job is pure ETL — zero judgment in the loop — so the model adds cost without adding value.

## 2. Spike findings (verified 2026-06-03, from the Cowork sandbox)

- `https://mcp.kiwi.com/mcp` speaks MCP (streamable HTTP / JSON-RPC) to **any client** — no API key, no auth; the server (`kiwi-mcp-server v0.0.1`) handles backend auth itself. Plain `fetch` works; no SDK required.
- Lifecycle confirmed: `initialize` (returns `Mcp-Session-Id` header) → `notifications/initialized` → `tools/list` → `tools/call`.
- Tools: `search-flight`, `feedback-to-devs` — identical to the Cowork connector (it proxies this same server).
- `search-flight` schema: required `flyFrom`, `flyTo` (city name or IATA), `departureDate` (**dd/mm/yyyy**); optional `departureDateFlexRange` (0–3), `returnDate(+flex)`, `passengers`, `cabinClass` (M/W/C/F), `sort` (price|duration|quality|date), `curr`, `locale`.
- Sample call (New York→DUB, ±3, USD): **6.3s, 105 itineraries, ~90KB ≈ 22.4K tokens**. Itinerary fields: `flyFrom, flyTo, cityFrom, cityTo, departure, arrival, totalDurationInSeconds, durationInSeconds, price, deepLink, currency, layovers` — matches `process_kiwi.py`'s input expectations.

**Token economics:** 3 calls/corridor × 21 corridors ≈ **1.4M tokens per full batch** through an agent → **0 tokens** as a service.

## 3. Goals / success criteria

1. All corridors in `corridors.md` refreshed on schedule; cache-health shows **0 stale** in steady state (threshold 10d, weekly batch ⇒ max ~7d age).
2. **Exact parity** with skill v1.4 output: same `cache_key` semantics (`destination | region | window | trip_type`), same NormalizedResult schema, same ON-CONFLICT merge (union, dedup by `origin_iata + depart_date`, new-wins, 5-day TTL gate), same 15-day window rows ×2 region keys.
3. Zero token cost; full batch completes in minutes; no human attention on success.
4. Defensive against the free public server: backoff, stop-on-429, schema contract check each run.
5. Dev-only writes (`treverra-dev`); prod untouched (standing hard guard).

## 4. Non-goals

- No booking, no new tables, no schema changes to `search_cache`.
- Not replacing `corridors.md` as the human-owned coverage list.
- Not removing the Cowork skill — it remains the manual fallback until cutover completes (and after, for ad-hoc one-offs).
- No new dashboards — the existing jma-os cache-health tile/brief remain the monitor.

## 5. Architecture

```
corridors (input) ─┐
                   ▼
  orchestrator (Python)
    ├─ window calc: T = today+56d (30d floor); call centers T−5, T, T+5; flex ±3
    ├─ MCP client (plain HTTP): initialize → tools/call search-flight ×3 per corridor
    │     results → disk (never a context window)
    ├─ process_kiwi.py — REUSED AS-IS: filter direct+1-stop, normalize, emit v1.4 merge SQL
    └─ upsert: execute SQL against treverra-dev via service-role key (psycopg / supabase-py)
```

- **Language: Python (DECIDED).** The proven normalize/merge logic (`process_kiwi.py`) is Python — importing it directly makes parity free; GitHub Actions runs Python natively. (Node was rejected: porting + parity tests for zero gain.)
- **Coverage inputs (DECIDED):**
  - **Corridors** live in the repo at `tools/kiwi-enricher/corridors.md` — the single source of truth, because GH Actions cannot read the local cowork folder. The jma-os cockpit (`refresh-treverra`, `treverra-config.json`) reads this file through the mounted Treverra folder. The old `cowork/treverra/inputs/corridors.md` becomes a pointer.
  - **Origins** (`flyFrom`) are a config list, default `["New York", "Los Angeles"]` (matches the cache's existing multi-origin history; v1.4 merge semantics keep cross-origin results coexisting). Expand in config as desired.
  - **Coverage tiers:** **Tier 1 (v1)** = the curated corridors list. **Tier 2 (deferred, config-flagged)** = organic demand — corridors with app-written search activity in the last 30 days, capped top-K. *Not enabled at launch:* evidence check on 2026-06-04 found **zero rows created since the last enricher run (2026-05-22)** — nothing organically writes to `search_cache` today (dev-only site, prod inactive; app write-through unconfirmed). Flip the flag when prod is live AND the site app demonstrably writes searches. Organic corridors then also become a content-demand signal for the editorial pipeline.
- **MCP client:** the ~60-line spike client, hardened (timeouts, retries, session re-init on expiry). No SDK dependency needed; optionally swap to the official `mcp` Python package later.
- **Secrets:** `.env` in `tools/kiwi-enricher/` (gitignored) or scheduler secret store — `SUPABASE_DEV_URL` + service-role key, same pattern as `tools/import-post/.env`.
- **Good-citizen policy:** sequential or concurrency ≤2, 1–2s jitter between calls, exponential backoff on 429/5xx, abort run after 3 consecutive failures, send nothing to prod. (The public server is free and unversioned — be polite.)
- **Contract check:** each run starts with `tools/list`; if `search-flight`'s schema hash differs from the pinned one, log + abort before any calls (schema drift → human review).

## 6. Scheduling & deployment (DECIDED 2026-06-04)

**GitHub Actions** (Treverra repo is on GitHub), as a **daily cron with a staleness self-gate**:
the workflow runs every day, but each run refreshes **only corridors whose newest cache row is ≥ 10 days old** (Josh's chosen cadence). Properties:
- Effective per-corridor cadence = exactly 10 days, without cron gymnastics ("every 10 days" isn't expressible in calendar cron).
- **Self-healing:** a failed run is retried tomorrow automatically; staleness never compounds silently.
- **New corridors** (no rows, e.g. NA→OPO today) are enriched on the next daily run.
- Manual dispatch (`workflow_dispatch`) with a `--corridor X` input for one-offs.

**Alert-threshold change (cowork side):** `cache_staleness_threshold_days` in `treverra-config.json` bumps **10 → 12**, so a cockpit alarm means *"the service missed a run"* rather than firing at every scheduled boundary (10d cadence vs 10d threshold guarantees false alarms — observed 2026-06-02).

Secrets (`SUPABASE_DEV_URL`, service-role key) live in GitHub Actions secrets; never in the repo.

## 7. Observability & alerting

- The service appends one line per run to `tools/kiwi-enricher/runs.log` (timestamp, corridors OK/failed, rows upserted).
- **The existing jma-os loop is the alarm:** if the service fails silently, `refresh-treverra` cache-health tips corridors stale and the morning brief flags it. No new alerting needed — failure surfaces within a day, exactly as it did today.

## 8. Cutover plan (reversible at every step)

1. **Build + dry-run** — service runs 2 corridors with `--dry-run` (SQL emitted, not executed); eyeball the SQL.
2. **Parity check** — run the Cowork skill and the service on the same corridor; diff the resulting rows. Must match modulo timestamps/fares.
3. **Burn-in week** — service takes the weekly batch; skill untouched; watch cache-health daily via the brief.
4. **Cutover** — after one clean week, the service owns enrichment; skill demoted to documented fallback in HANDOFF.
5. **Rollback** at any point = stop the scheduler; the skill still works.

## 9. Risks

| Risk | Mitigation |
|---|---|
| Public MCP server changes/auths/rate-limits (it's v0.0.1, free, no SLA) | Contract check per run; backoff + abort; skill fallback; `feedback-to-devs` channel; worst case swap source behind NormalizedResult (Amadeus/Duffel) |
| Schema drift in itinerary payloads | Defensive parsing in `process_kiwi.py` already; add a per-run sample validation |
| dd/mm/yyyy date footgun | Single date-format helper + unit test |
| Service-role key exposure | Gitignored `.env` / scheduler secrets; never in the repo or logs |
| Corridors list drift between cowork and service | Single source of truth in the repo (`tools/kiwi-enricher/corridors.md`); cockpit reads it via the mounted Treverra folder; cowork copy demoted to a pointer. End-state option: a `corridors` table in Supabase both layers read |

## 10. Build plan (~half-day)

1. Scaffold `tools/kiwi-enricher/` (Python, .env, gitignore, README).
2. Harden the spike MCP client (timeouts, retries, session handling, contract check).
3. Orchestrator: corridors input → window calc → 3 calls/corridor → results to disk.
4. Wire `process_kiwi.py` (import or subprocess) → SQL → psycopg upsert with `--dry-run` mode.
5. Parity test on 2 corridors vs a skill run (step 8.2).
6. Scheduler + secrets; burn-in week; cutover per §8.

## 11. Open questions — RESOLVED 2026-06-04

1. **GitHub:** yes → GitHub Actions (daily self-gated cron, §6).
2. **Cadence:** every 10 days per corridor (self-gate), alert threshold bumped to 12 on the cockpit side.
3. **Corridors source:** in-repo `tools/kiwi-enricher/corridors.md` (GH Actions can't read local cowork; cockpit reads the repo copy via the mounted folder).
4. **Language:** Python, for verbatim `process_kiwi.py` reuse.
5. **Origins:** config list, default NYC + LA (matches cache history). **Organic/demand-driven coverage:** correct instinct, deferred to Tier 2 (§5) — evidence shows zero organic writes to `search_cache` today (dev-only, prod inactive); enable when prod traffic exists and app write-through is confirmed against the site codebase.

## 12. Remaining pre-build checks

- Confirm (against the site codebase, when convenient) whether the app writes to `search_cache` on user searches — gates Tier 2.
- Verify GH Actions egress can reach `mcp.kiwi.com` on first workflow run — ✅ verified 2026-06-04 (first dispatch green: 17 refreshed, 4 skipped, 42 rows / 2,032 itineraries).

> **Deployment note (2026-06-04):** the service lives in its own repo, **`majosh90/treverra-cache`** — deliberately separate from the Treverra *site* repo (different codebase; also prevents `runs.log` commit-backs from triggering site deploys).

## 13. v1.1 backlog

- **Expired-bucket cleanup (Josh, 2026-06-04):** add a post-run step — `DELETE FROM search_cache WHERE window_end < CURRENT_DATE - 30` — so dead travel-window rows don't accumulate forever (119 of the current rows are already-expired April/May buckets). Add after burn-in, not during.
- **Tier 2 organic corridors** (§5) — gated on prod traffic + confirmed app write-through.
- **Extra date bands** → superseded by the full design: **`PRD-kiwi-ladder-M6.md`** (20-rung epoch-grid bucket ladder; 300-day coverage from +14; one rung/day; sized against the verified 21-day Edge-Function read-TTL; also absorbs the cleanup item above and revises the cockpit threshold 12 → 22).
