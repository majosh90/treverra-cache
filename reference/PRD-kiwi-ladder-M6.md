# PRD — kiwi-enricher M6: the date-bucket ladder → MOVED TO BUILD QUEUE

**This PRD was approved and moved to the jma-os build queue on 2026-06-04:**
`/Users/jma/Documents/Claude/builds/pending/kiwi-ladder-m6-PRD.md`

It follows the builder lifecycle from there (`pending → in-progress → done`); the full design
record returns to this location with the receipt when the build completes.

One-line summary: 20-rung epoch-grid bucket ladder (15-day buckets from today+14, one rung
refreshed/day) → 300 days of continuous fare coverage at ≤20d age, sized against the verified
21-day Edge-Function read-TTL; cockpit threshold then 22. Gated on M1–M5 burn-in + cutover
(not before 2026-06-12). Extends `PRD-kiwi-enricher-service.md`.
