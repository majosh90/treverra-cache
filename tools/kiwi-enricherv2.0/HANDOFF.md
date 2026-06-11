# kiwi-enricher — HANDOFF & cutover state

## v2.0 — what changed

v2.0 adds a daily **fan-out tier** on top of the v1 self-gated sweep:

- `corridors.md` now has **Tier 1 — fan-out EU** (23 dests, every run, no gate) and
  **Tier 2 — legacy sweep** (10 non-EU dests, the unchanged 10-day self-gate).
- Phase A fires ONE call per (origin IATA × Tier 1 corridor) on an anchor-indexed 7-day
  window: k = (today − anchor) % 20; `window_start = today + 14 + 6k ≡ cycle_start + 14 + 7k`;
  single center at `window_start + 3d` (flex ±3). One 20-day cycle tiles 140 departure
  days [anchor+14 … anchor+153], no gaps/overlaps, inside the 21-day TTL.
- 15 NA origin airports (`fanout.origins_iata`), ramp 8 → 15 after day 2; Phase B (legacy)
  then runs exactly as v1. Manifests (both tiers) pass `ttl_gate_days: 21` to the **v2.0**
  parser at `skills/kiwi-cache-enricherv2.0/scripts/process_kiwi.py`.
- After a fully successful `--execute`, `upsert.py` deletes expired kiwi cache rows
  (`window_end < current_date`); the count lands in `runs.log` as `deleted_expired`.
  Concurrency is 1 globally (reported Kiwi limit 1 req/sec).
- **GO-LIVE instruction:** edit `fanout.anchor` in `config.yaml` to the date of the first
  scheduled run before merging. While it is `SET-ON-GO-LIVE`, only `--plan` works; any
  live run hard-exits with instructions. An aborted Phase A skips Phase B (rate-limit
  stand-down).

Service that refreshes **treverra-dev**'s `search_cache` deterministically (zero
tokens), replacing the in-context Kiwi calls of the `kiwi-cache-enricher` Cowork
skill. Spec: `reference/PRD-kiwi-enricher-service.md`. Code: `tools/kiwi-enricher/`.

> **HARD GUARD:** writes target **treverra-dev** (`cxqcdjbuxetwecztmkxe`) only. Never prod.

## What it does

`corridors.md` (21 corridors) + `config.yaml` (origins NYC/LAX, cadence 10d, window
math) → **MCP client** (plain HTTP to `mcp.kiwi.com`, contract-pinned) fires
`3 × origins` calls per stale corridor → results to disk → **`process_kiwi.py`
(reused verbatim from the skill)** filters/normalizes/emits the v1.4 merge SQL →
**psycopg2 upsert** to dev. Full chain is zero-token.

A daily **self-gated cron** refreshes only corridors whose newest
`region_filter='north_america'` cache row is ≥ 10 days stale (or missing), so the
effective per-corridor cadence is exactly 10 days and a failed run self-heals the
next day.

## How it runs

- **GitHub Actions:** `.github/workflows/kiwi-enricher.yml`
  - daily cron `17 9 * * *` UTC (≈ 06:17 AR) → full self-gated sweep (`--execute`)
  - `workflow_dispatch` with optional `corridor` input → one-off single corridor
- **Locally:** `python -m kiwi_enricher.orchestrate [--execute|--plan|--corridor IATA]`
  (default is `--dry-run`). See `README.md`.

### Secrets (GitHub Actions secrets, exact names)

| name | purpose |
|---|---|
| `SUPABASE_DEV_DB_URL` | psycopg2 upsert — Supabase **session-pooler** URI (needs the real DB password; the service-role JWT can't open a PG socket) |
| `SUPABASE_DEV_URL` | PostgREST base URL (gate + parity reads) |
| `SUPABASE_DEV_SERVICE_ROLE_KEY` | PostgREST auth (gate + parity reads) |

Same names in local `.env` (gitignored). Never committed, never logged (the DSN is
never printed, even on error).

## Observability

- `runs.log` — one line per run (`status=OK|PARTIAL|DRYRUN|ABORTED`, corridors
  ok/failed, calls, rows upserted). In CI it's shown in the job summary, uploaded as
  an artifact, and best-effort committed back.
- Exit codes (CI-readable): `0` ok (incl. self-healing partial) · `2` usage · `3`
  schema drift · `4` process/upsert error · `5` consecutive-failure abort.
- **The alarm is the existing jma-os loop**, not this service: if it fails silently,
  `refresh-treverra` cache-health tips corridors stale and the morning brief flags
  it within a day (PRD §7). No new alerting added.

## Multiple cache writers — freshness is writer-agnostic

`search_cache` has **more than one writer**:

1. **kiwi-enricher** (this service) — `source='kiwi'` rows, `range_<start>_<end>` buckets.
2. A **dormant travelpayouts / app write-through path** — `source='travelpayouts'`
   rows (e.g. `bucket='any'`), with a richer per-row shape (`airline` populated).
   These are currently stale (last seen 2026-04-26) and **not actively written**
   (dev-only site; prod inactive; app write-through unconfirmed — this is the same
   condition gating Tier-2 organic coverage in the PRD).

The **staleness gate is writer-agnostic and bucket-agnostic**: it takes the newest
`region_filter='north_america'` row per destination by `updated_at`, regardless of
which writer or window bucket produced it. Implications:

- If the travelpayouts/app path reactivates and writes a fresh NA row for a corridor,
  the enricher will treat that corridor as fresh and **skip** it — avoiding redundant
  double-pulls. Sensible while the cache is shared.
- Today this is moot (travelpayouts rows are old, so they never win "newest").
- **Caveat to revisit if that path reactivates:** because freshness ignores the
  bucket, a fresh travelpayouts `any`-bucket row could mark a corridor fresh while
  the enricher's *windowed* row is still stale. If/when the second writer goes live,
  decide whether the gate should be scoped to `source='kiwi'` (or to the current
  window bucket). Until then, writer-agnostic freshness is the intended behavior.

> Parity note: M4's parity helper compares **kiwi-vs-kiwi** rows on purpose (it
> filters the skill reference to `source='kiwi'`), so the travelpayouts rows don't
> create false parity diffs.

## Cutover state (per PRD §8 — reversible at every step)

- [x] **Built + dry-run** — M1–M3; dry-run SQL eyeballed; matches skill shape.
- [x] **Parity** — M4: service rows vs existing 2026-05-22 skill rows (LIS/MAD)
      schema/shape clean (modulo fares/timestamps). No live skill re-run needed
      because `process_kiwi.py` is reused verbatim.
- [~] **Burn-in week** — in progress. 4 corridors already refreshed by the service
      (OPO/LIS/MAD/DUB). Remaining 17 are swept by the first scheduled/dispatch run.
      Watch cache-health daily via the brief for one clean week.
- [ ] **Cutover** — after one clean self-gated week (cache-health shows 0 stale):
  1. **Cowork side (Josh asks Cowork/jma-os):** bump `cache_staleness_threshold_days`
     10 → 12 in `cowork/treverra/inputs/treverra-config.json`; repoint the corridors
     source to `Treverra/tools/kiwi-enricher/corridors.md`; demote
     `cowork/treverra/inputs/corridors.md` to a pointer; update `refresh-treverra.md`.
  2. Demote the `kiwi-cache-enricher` skill to **documented fallback** (next section).
- **Rollback** at any point = disable the workflow (Actions → kiwi-enricher → ⋯ →
  Disable). The skill still works for manual refreshes.

## The `kiwi-cache-enricher` skill (fallback)

Stays installed. It is the **manual fallback** for ad-hoc one-off refreshes and the
rollback target if this service is disabled. It shares the same `process_kiwi.py`
and v1.4 merge semantics, so its writes interoperate (cross-origin/cross-writer
merge) with the service's. Do not delete it.

## Known good-citizen posture

Concurrency ≤ 2, 1–2s jitter between calls, exponential backoff on 429/5xx, tool-level
`fetch failed` retry, and a 3-consecutive-failure run abort. The public server is free,
unversioned (`kiwi-mcp-server v0.0.1`), no SLA — the contract check (pinned
`search-flight` inputSchema hash) aborts the run on schema drift before any calls.
