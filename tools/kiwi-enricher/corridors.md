# Corridors — kiwi-enricher coverage list

**SINGLE SOURCE OF TRUTH** for which destination corridors the enricher refreshes.
Human-owned. The jma-os cockpit (`refresh-treverra`, `treverra-config.json`) reads
this file via the mounted Treverra folder; the old `cowork/treverra/inputs/corridors.md`
is demoted to a pointer at cutover.

Origins (`flyFrom`) are NOT here — they live in `config.yaml` (default New York + Los
Angeles). Each corridor below is searched from every configured origin.

The table is machine-parsed: rows of `| IATA | City | Region |` under the Tier 1
heading. IATA is the `flyTo`; Region is the `region_filter` family for the cache row
(currently every corridor is `north_america`, which also writes the NULL→`all` row).

## Tier 1 — curated corridors (v1, active)

| IATA | City | Region |
|------|---------------|---------------|
| OPO  | Porto         | north_america |
| AMS  | Amsterdam     | north_america |
| BCN  | Barcelona     | north_america |
| BKK  | Bangkok       | north_america |
| CDG  | Paris         | north_america |
| CPH  | Copenhagen    | north_america |
| CUN  | Cancún        | north_america |
| DUB  | Dublin        | north_america |
| EZE  | Buenos Aires  | north_america |
| FCO  | Rome          | north_america |
| GRU  | São Paulo     | north_america |
| HKG  | Hong Kong     | north_america |
| ICN  | Seoul         | north_america |
| IST  | Istanbul      | north_america |
| LHR  | London        | north_america |
| LIS  | Lisbon        | north_america |
| MAD  | Madrid        | north_america |
| MEX  | Mexico City   | north_america |
| NRT  | Tokyo         | north_america |
| PTY  | Panama City   | north_america |
| SIN  | Singapore     | north_america |

## Tier 2 — organic demand (deferred, config-flagged: `tier2_organic.enabled`)

Not enabled at launch. Per PRD §5: zero organic writes to `search_cache` today
(dev-only, prod inactive). Flip the flag when prod is live AND the site app
demonstrably writes user searches to `search_cache`.
