# Claude Code build prompt — kiwi-enricher service (M1–M5)

> Run this in Claude Code from the Treverra repo root. Build milestone by milestone; stop after each
> milestone, report the acceptance result, and wait for go-ahead. **Read
> `reference/PRD-kiwi-enricher-service.md` first** — it is the authoritative spec (status:
> approved-pending-build; all open questions resolved 2026-06-04).

## Context (1 paragraph)

The Cowork skill `skills/kiwi-cache-enricher` refreshes the `search_cache` table in Supabase
`treverra-dev`, but every Kiwi payload transits an LLM context (~22K tokens/call, ~1.4M/batch),
capping throughput at 1–2 cities/day. This service replaces it with a deterministic Python job:
plain-HTTP MCP client → `mcp.kiwi.com` → reuse `skills/kiwi-cache-enricher/scripts/process_kiwi.py`
verbatim for filter/normalize/merge-SQL → psycopg upsert → GitHub Actions daily self-gated cron.
Zero tokens, full batch in minutes. The skill stays installed as fallback until cutover.

## Verified facts (spiked 2026-06-03 — do NOT re-derive, just use)

- Endpoint: `POST https://mcp.kiwi.com/mcp` — JSON-RPC, no auth.
  Headers: `Content-Type: application/json`, `Accept: application/json, text/event-stream`.
- Lifecycle: `initialize` (capture `Mcp-Session-Id` response header; send it on all subsequent
  requests) → `notifications/initialized` → `tools/list` → `tools/call`. Responses may arrive as
  SSE (`data:` lines) or plain JSON — handle both.
- Tools: `search-flight`, `feedback-to-devs`. `search-flight` required args: `flyFrom`, `flyTo`,
  `departureDate` (**dd/mm/yyyy**); useful optional: `departureDateFlexRange` (0–3), `curr`, `sort`.
- Measured: one call ≈ 6.3s, ~90KB, ~105 itineraries. Itinerary fields: `flyFrom, flyTo, cityFrom,
  cityTo, departure, arrival, totalDurationInSeconds, durationInSeconds, price, deepLink, currency, layovers`.
- A proven minimal client is in the Appendix — port it to Python and harden; don't reinvent.

## Hard guards (never violate)

- **Dev only.** All writes target `treverra-dev` (`cxqcdjbuxetwecztmkxe`). Never prod.
- **Reuse `process_kiwi.py` as-is** (import or subprocess). Its NormalizedResult schema, filters
  (direct + 1-stop), cache-key semantics (`destination | region | window | trip_type`), and v1.4
  ON-CONFLICT merge SQL (union, dedup by `origin_iata + depart_date`, new-wins, 5-day TTL) are the
  parity contract. Do not rewrite or "improve" them.
- **Good citizen:** concurrency ≤ 2, 1–2s jitter between calls, exponential backoff on 429/5xx,
  abort the run after 3 consecutive failures. The public server is free and unversioned.
- **Secrets** (`SUPABASE_DEV_URL`, `SUPABASE_DEV_SERVICE_ROLE_KEY`) come from env / `.env`
  (gitignored, same pattern as `tools/import-post/.env`) locally, GitHub Actions secrets in CI.
  Never committed, never logged.
- Do not modify the existing skill, the `search_cache` schema, or anything outside
  `tools/kiwi-enricher/` (plus the workflow file in `.github/workflows/`).

## Deliverables

```
tools/kiwi-enricher/
├── corridors.md            # coverage list (seeded below) — SINGLE SOURCE OF TRUTH for corridors
├── config.yaml             # origins, cadence_days=10, flex=3, curr=USD, concurrency, T-offset 56d (30d floor)
├── kiwi_enricher/
│   ├── mcp_client.py       # hardened client: timeouts, retries, session re-init, schema contract check
│   ├── windows.py          # T = today+56d (≥ today+30d); centers T−5, T, T+5; window = T±7
│   ├── gate.py             # staleness self-gate: newest search_cache row per corridor; refresh if ≥ cadence_days
│   ├── orchestrate.py      # main: gate → calls (results to disk) → process_kiwi → SQL → upsert
│   └── upsert.py           # psycopg2 execute of emitted SQL; --dry-run prints SQL instead
├── runs.log                # one line per run: timestamp, corridors ok/failed, rows upserted
├── tests/                  # date-format unit test; schema contract test; parity diff helper
├── .env.example  /  .gitignore  /  README.md
.github/workflows/kiwi-enricher.yml   # daily cron + workflow_dispatch(corridor)
```

## Corridors seed (write into `corridors.md` — 21 north_america corridors)

OPO Porto · AMS Amsterdam · BCN Barcelona · BKK Bangkok · CDG Paris · CPH Copenhagen · CUN Cancún ·
DUB Dublin · EZE Buenos Aires · FCO Rome · GRU São Paulo · HKG Hong Kong · ICN Seoul · IST Istanbul ·
LHR London · LIS Lisbon · MAD Madrid · MEX Mexico City · NRT Tokyo · PTY Panama City · SIN Singapore

Origins (config default): `["New York", "Los Angeles"]`.

## Milestones (stop + report after each)

**M1 — Scaffold + hardened MCP client.**
Port the Appendix client to Python (`httpx` or stdlib). Add: 30s timeouts, 3 retries w/ backoff,
session re-init on 4xx session errors, and a **schema contract check** — pin a hash of
`search-flight`'s inputSchema; on mismatch at run start, log + abort.
*Accept:* `python -m kiwi_enricher.mcp_client --selftest` → initialize + tools/list + contract OK;
one live call (NYC→DUB, T+56d) saves >0 itineraries to disk and prints only counts/sizes.

**M2 — Orchestrator + self-gate.**
Parse `corridors.md` + `config.yaml`; compute windows; query `search_cache` for newest row per
corridor; select corridors ≥ 10 days stale (or no rows). Fire 3 calls per selected corridor
(centers T−5/T/T+5, flex ±3), results to per-corridor JSON files.
*Accept:* `--plan` prints the gate decision per corridor with reasons, no calls;
`--corridor OPO` runs exactly one corridor live.

**M3 — Normalize + upsert.**
Wire `process_kiwi.py` over the per-corridor results → v1.4 merge SQL → `upsert.py`.
`--dry-run` (default) writes SQL to disk and prints a summary; `--execute` runs it.
*Accept:* dry-run SQL on OPO matches the skill's known SQL shape; `--execute` on OPO advances the
row's `updated_at` and `north_america → OPO` gains its first rows.

**M4 — Parity + ops polish.**
Parity diff helper: service rows vs a Cowork-skill run on the same corridor (match modulo fares/
timestamps). Wire `runs.log`, failure-abort policy, and exit codes CI can read.
*Accept:* parity clean on 2 corridors; a forced failure aborts after 3 consecutive errors with a
non-zero exit.

**M5 — GitHub Actions.**
`kiwi-enricher.yml`: daily cron (e.g. `17 9 * * *` UTC ≈ 06:17 AR), `workflow_dispatch` with an
optional `corridor` input, setup-python, secrets from Actions, `--execute`. README + a HANDOFF.md
note documenting the service + cutover state.
*Accept:* a manual `workflow_dispatch` run is green in Actions and `runs.log`/`search_cache` reflect it.

## Cutover checklist (after M5 + one clean self-gated week — per PRD §8)

1. Confirm a week of green runs; cache-health shows 0 stale.
2. **Cowork side (Josh asks Cowork/jma-os to do these):** bump `cache_staleness_threshold_days`
   10 → 12 in `cowork/treverra/inputs/treverra-config.json`; repoint its corridors source to
   `Treverra/tools/kiwi-enricher/corridors.md`; demote `cowork/treverra/inputs/corridors.md` to a
   pointer; update `refresh-treverra.md` wording.
3. Demote the `kiwi-cache-enricher` skill to documented fallback in HANDOFF.
4. Rollback at any point = disable the workflow; the skill still works.

## Appendix — proven JS spike client (port to Python; verified 2026-06-03)

```js
// initialize → capture Mcp-Session-Id header → notifications/initialized → tools/call
// POST https://mcp.kiwi.com/mcp ; Accept: application/json, text/event-stream
// SSE responses: take the last `data:` line that parses to a JSON-RPC result.
async function rpc(ep, session, body) {
  const headers = { 'Content-Type': 'application/json', 'Accept': 'application/json, text/event-stream' };
  if (session) headers['Mcp-Session-Id'] = session;
  const r = await fetch(ep, { method: 'POST', headers, body: JSON.stringify(body) });
  const sid = r.headers.get('mcp-session-id');
  const text = await r.text();
  let json = null;
  if ((r.headers.get('content-type') || '').includes('text/event-stream')) {
    for (const line of text.split('\n')) {
      if (!line.startsWith('data:')) continue;
      try { const j = JSON.parse(line.slice(5).trim()); if (j.id !== undefined || j.result || j.error) json = j; } catch (_) {}
    }
  } else { try { json = JSON.parse(text); } catch (_) {} }
  return { status: r.status, sid, json };
}
// call shape that returned 105 itineraries in 6.3s:
// tools/call { name: 'search-flight', arguments: { flyFrom: 'New York', flyTo: 'DUB',
//   departureDate: '29/07/2026', departureDateFlexRange: 3, curr: 'USD', sort: 'price' } }
```
