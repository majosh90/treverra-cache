# Brief — Tiered search on both ends (country/region as origin AND destination)

**Status:** IDEA / brief (Josh, 2026-06-08) — not yet a buildable PRD. Capture so it isn't lost; decide scope later.
**Relates to:** PRD-search-form-phase2 (3.3, unified origin field), PRD-multi-leg (3.2, pivot), the `search-flights` EF.

## The idea

Let a user specify **origin and destination at any precision tier** — airport / city / country / region — symmetrically on both ends. Headline case: type **"Spain"** instead of "Barcelona" as the destination, and the platform surfaces the cheapest way into the country (then, under the pivot, the onward legs). This fits the destination-first promise ("tell us where you're going") and pairs naturally with the origin tiering already specced for 3.3.

## Why it's two different sizes of work

- **Origin country/region** — *cheap, mostly done.* It's a filter on the gateway list. The `search-flights` EF already accepts `origin_filter {tier: region|country, value}` (deployed 2026-06-08, Build 3.1 Stage 3). 3.3's unified field is the proper UI home; no new engine work.
- **Destination country/region** — *a real new capability.* Today the EF queries cheapest fares into ONE airport (`destination=BCN`). "Spain" requires searching cheapest fares into *any* Spanish airport and ranking across them — a change to the core destination query — plus the destination autocomplete must offer country/region entries. Compounds with the pivot: a country-level final destination makes leg-2 "gateway → cheapest airport in {country}."

## Scope shape (proposed, to be confirmed)

1. **3.3 expansion:** apply the unified tiered field to BOTH origin and destination (not origin-only).
2. **EF change:** destination-country/region support in `search-flights` (multi-airport / cheapest-into-country query + ranking). Likely its own PRD.
3. **Pivot interaction:** define leg-2 when the final destination is a country/region (gateway → cheapest qualifying airport).

## Open questions

- Does "destination = country" return one cheapest-airport result per gateway, or fan out per destination airport?
- Region-as-destination (e.g., "Iberia", "Southeast Asia") — in scope, or country is the coarsest destination tier?
- Ranking when both ends are fuzzy (region origin + country destination) — total-cost across the cartesian product, capped how?
- Does this supersede/merge with 3.3, or slot after it as 3.6?

## Next step

When prioritized: promote to a PRD (or fold into an expanded 3.3 PRD) and add a pipeline row. Until then this stays a captured idea — do not build.
