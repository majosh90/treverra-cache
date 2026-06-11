# Corridors — kiwi-enricher v2.0 coverage list

**SINGLE SOURCE OF TRUTH** for which destination corridors the enricher refreshes.
Human-owned; the Mission-Control workspace is the human reader of this file.

Origins (`flyFrom`) are NOT here — they live in `config.yaml`. Tier 1 corridors are
searched from every fan-out origin airport (`fanout.origins_iata`); Tier 2 corridors
from every legacy origin city (`origins`).

Both tables are machine-parsed: rows of `| IATA | City | Region |` under each tier
heading. IATA is the `flyTo`; Region is the `region_filter` family for the cache row
(currently every corridor is `north_america`, which also writes the NULL→`all` row).

## Tier 1 — fan-out EU (daily, date-driven)

Refreshed EVERY run, no staleness gate: each daily run covers one anchor-indexed
7-day departure window per corridor (see `windows.compute_fanout_window`).

| IATA | City | Region |
|------|---------------|---------------|
| OPO  | Porto         | north_america |
| MAD  | Madrid        | north_america |
| LIS  | Lisbon        | north_america |
| KEF  | Reykjavik     | north_america |
| ORY  | Paris Orly    | north_america |
| BRU  | Brussels      | north_america |
| DUB  | Dublin        | north_america |
| NAP  | Naples        | north_america |
| BCN  | Barcelona     | north_america |
| CDG  | Paris         | north_america |
| LHR  | London        | north_america |
| FCO  | Rome          | north_america |
| AMS  | Amsterdam     | north_america |
| IST  | Istanbul      | north_america |
| MUC  | Munich        | north_america |
| FRA  | Frankfurt     | north_america |
| ZRH  | Zurich        | north_america |
| VIE  | Vienna        | north_america |
| PRG  | Prague        | north_america |
| ATH  | Athens        | north_america |
| BER  | Berlin        | north_america |
| MXP  | Milan         | north_america |
| CPH  | Copenhagen    | north_america |

## Tier 2 — legacy sweep (10-day self-gated)

Refreshed only when the newest `north_america` cache row is >= `cadence_days` (10)
stale or missing — the v1 self-gate, unchanged.

| IATA | City | Region |
|------|---------------|---------------|
| BKK  | Bangkok       | north_america |
| CUN  | Cancún        | north_america |
| EZE  | Buenos Aires  | north_america |
| GRU  | São Paulo     | north_america |
| HKG  | Hong Kong     | north_america |
| ICN  | Seoul         | north_america |
| MEX  | Mexico City   | north_america |
| NRT  | Tokyo         | north_america |
| PTY  | Panama City   | north_america |
| SIN  | Singapore     | north_america |
