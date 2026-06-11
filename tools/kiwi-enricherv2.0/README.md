# kiwi-enricher

## v2.0 — what changed

- **Two-tier corridors** (`corridors.md`): **Tier 1 — fan-out EU** (23 destinations,
  refreshed EVERY run, date-driven, no staleness gate) and **Tier 2 — legacy sweep**
  (10 non-EU destinations, the v1 10-day self-gated behavior, unchanged).
- **Fan-out window math** (`windows.compute_fanout_window`): with k = (today − anchor) % 20,
  `window_start = today + 14 + 6k ≡ cycle_start + 14 + 7k` (the cycle_start form makes the
  tiling explicit) and `window_end = window_start + 6d`. The 20 daily windows of one cycle
  tile **140 departure days [anchor+14 … anchor+153] with 0 gaps / 0 overlaps**, refreshed
  every 20 days inside the 21-day cache TTL.
- **Single call center** per fan-out window (`window_start + 3d`, flex ±3 spans the window);
  ONE call per (origin IATA × corridor). 15 NA origin airports (`fanout.origins_iata`);
  ramp: first 8 origins for days 0–1 after the anchor, all 15 from day 2.
- **TTL gate 21d**: both tiers' manifests now pass `ttl_gate_days: 21` to the v2.0 parser
  (`skills/kiwi-cache-enricherv2.0/scripts/process_kiwi.py` — supports any file count per dest).
- **Post-run cleanup** (`upsert.py`): after a fully successful `--execute`, expired kiwi rows
  are deleted (`results @> '[{"source":"kiwi"}]' AND window_end < current_date`); rowcount is
  ledgered as `deleted_expired`. Skipped if any upsert failed.
- **Concurrency 1** globally (reported Kiwi limit: 1 req/sec). `runs.log` lines now carry
  tier breakdown, `k`, `fanout_bucket`, and `deleted_expired`.
- **GO-LIVE**: edit `fanout.anchor` in `config.yaml` to the date of the first scheduled run
  **before merging** — every non-`--plan` run hard-exits while it is `SET-ON-GO-LIVE`.

Deterministic, zero-token refresh of Treverra's `search_cache` (dev). Replaces the
in-context Kiwi calls of the `kiwi-cache-enricher` Cowork skill with a plain-HTTP MCP
client + the skill's own `process_kiwi.py` (reused verbatim for parity) + a psycopg
upsert, wired to a daily self-gated GitHub Actions cron.

See `reference/PRD-kiwi-enricher-service.md` for the authoritative spec.

> **HARD GUARD:** writes target **treverra-dev** (`cxqcdjbuxetwecztmkxe`) only. Never prod.

## Layout

```
corridors.md   coverage list (single source of truth for destinations)
config.yaml    origins, cadence, window math, good-citizen knobs
kiwi_enricher/
  mcp_client.py   hardened stdlib MCP client (timeouts, retries, session re-init, contract check)
  windows.py      window math: T=today+56d (30d floor); centers T−5/T/T+5; window T±7
  gate.py         staleness self-gate against search_cache (NA rows only)
  cache_api.py    PostgREST reads (freshness + full rows) via the service-role key
  config.py       loads config.yaml + parses corridors.md
  orchestrate.py  main: gate → calls → process_kiwi → SQL → upsert
  upsert.py       psycopg2 execution of emitted SQL; --dry-run prints instead
tests/         test_dates / test_contract / test_gate / test_abort (unit, no network)
               parity_diff.py (DB read), run_unit.py (CI runner)
runs.log       one line per run (appended)
.github/workflows/kiwi-enricher.yml   daily cron + workflow_dispatch                     [M5]
```

## Setup

```bash
cp .env.example .env
pip install -r requirements.txt   # PyYAML + psycopg2 (the MCP client is stdlib-only)
```

`.env` holds three secrets (all dev; never prod, never committed):

| var | used by | notes |
|---|---|---|
| `SUPABASE_DEV_URL` | gate + parity reads | PostgREST base URL |
| `SUPABASE_DEV_SERVICE_ROLE_KEY` | gate + parity reads | PostgREST auth |
| `SUPABASE_DEV_DB_URL` | `--execute` upsert | Supabase **session-pooler** URI; psycopg2 needs a real DB password (the service-role JWT can't open a PG socket) |

## Usage

```bash
# Self-gated daily run (the cron entrypoint). --dry-run is the DEFAULT.
python -m kiwi_enricher.orchestrate                 # plan + fire stale corridors, SQL to disk
python -m kiwi_enricher.orchestrate --execute       # ...and write to treverra-dev

# Just the gate decision, no calls/writes (live, or offline from a snapshot):
python -m kiwi_enricher.orchestrate --plan
python -m kiwi_enricher.orchestrate --plan --cache-snapshot freshness.json

# Manual one-off: bypass the gate, run exactly one corridor:
python -m kiwi_enricher.orchestrate --corridor OPO --execute

# MCP client self-test (handshake + contract gate + one live call):
python -m kiwi_enricher.mcp_client --selftest
python -m kiwi_enricher.mcp_client --print-contract   # re-capture inputSchema hash to re-pin
```

The client pins a sha256 of `search-flight`'s `inputSchema` (`PINNED_SCHEMA_HASH`);
on drift it aborts before any calls so a human reviews the change. Each corridor
fires `3 × len(origins)` calls (T−5/T/T+5 per origin); origins write to one shared
cache row via the v1.4 merge.

### Exit codes (CI-readable)

| code | meaning |
|---|---|
| 0 | success (incl. a partial run — dropped corridors self-heal next day) |
| 2 | usage / unknown corridor |
| 3 | `search-flight` schema drift (aborted before any calls) |
| 4 | process_kiwi or upsert error |
| 5 | consecutive-failure ceiling hit mid-run |

### runs.log

One appended line per run, e.g.:

```
2026-06-04T14:11:24Z status=OK corridors=1 ok=DUB failed=- calls=6 call_ok=6 call_fail=0 rows_upserted=210 run_dir=range_2026-07-23_2026-08-06
```

`status` ∈ `OK | PARTIAL | DRYRUN | ABORTED`.

## Tests

```bash
python tests/run_unit.py                 # 13 unit tests, no network (CI gate)
python tests/parity_diff.py LIS MAD      # schema/shape parity vs existing skill rows (needs DB read)
```

Parity is **kiwi-vs-kiwi, modulo fares/timestamps**: it diffs the service's
current-window rows against the existing 2026-05-22 skill rows (same
`process_kiwi.py`, so they must match).

## Deployment (GitHub Actions)

`.github/workflows/kiwi-enricher.yml`:

- **Daily cron** `17 9 * * *` UTC (≈ 06:17 AR) → full self-gated sweep (`--execute`).
- **`workflow_dispatch`** with an optional `corridor` input → one-off single corridor
  (blank input = full sweep).
- Runs `setup-python`, `pip install -r requirements.txt`, then the orchestrator with
  the three Actions secrets (`SUPABASE_DEV_DB_URL`, `SUPABASE_DEV_URL`,
  `SUPABASE_DEV_SERVICE_ROLE_KEY`). `runs.log` is shown in the job summary, uploaded
  as an artifact, and best-effort committed back.

**Rollback** = disable the workflow (Actions → kiwi-enricher → Disable). The
`kiwi-cache-enricher` skill remains the manual fallback. Cutover state and the
multi-writer freshness note live in [HANDOFF.md](HANDOFF.md).
