# PRD — Search Form Phase 2: Unified Origin Field (Build 3.3)

**Status:** DRAFT — pending Josh sign-off. **Sequenced after 3.2** (assumes multi-leg shape is locked).
**Date:** 2026-06-08 (rev. post-decision) · **Depends on:** 3.1 (metro table + region taxonomy landed), 3.2 (multi-leg locked), pivot decision (DECIDED — region-required, point-optional; see §2)

> **Inbound scope (2026-06-08):** the **country picker UI** deferred from 3.1 lands here (the unified field is its proper home; the `search-flights` EF already supports `origin_filter` country tier, deployed v35). Also see `brief-tiered-search-both-ends.md` — the idea to apply this tiered field symmetrically to the **destination** too ("Spain" not "Barcelona"); decide whether 3.3 absorbs that or it becomes its own build before kickoff.

## 1. Problem

Origin is split across two fields ("Flying from" airport + "Origin Region" filter) with implicit override behavior. Phase 1 reorders them and adds the NA region taxonomy; Phase 2 collapses them into one Origin field with explicit precision tiers. Post-decision, this field is the home of the **region-required / point-optional** invariant: it always carries *at least* a region (geo-defaulted, never empty), with finer tiers as optional refinement.

## 2. Scope

**One Origin field, four precision tiers:** Region / Country / City / Airport.

- **Region tier (NA):** Eastern / Western / Central NA + North America (whole), per 3.1's taxonomy. The field is **never empty** — it defaults to the geo-resolved region (or NA-whole). This is the required floor.
- **Locked boundary (carried from handoff):** Region + Country = filter only, no comparison math. City + Airport = comparison fires (home → gateway → destination two-leg breakdown).
- **City tier:** resolves via `airports.metro_code` (landed in 3.1) and fans out across up to **3 airports per metro**. Comparison math runs in parallel per airport; results show cheapest origin airport per gateway with an expander for the others.
- Typeahead UX: one input that matches airports, cities/metros, countries, and regions, with tier labeling in the dropdown.
- **Required vs. optional, post-decision:** the field is *required only at region grain* — it must resolve to a region (always does, via geo-default), but the user is never forced to a finer point. "Flying from (optional)" doesn't die so much as **fold into this field as its optional finer tiers** (country/city/airport). Refining past region narrows leg-2; staying at region runs leg-1 discovery only. Finer regions remain gated to warmed coverage (3.1).

## 3. Success criteria

1. Two origin fields replaced by one; all four tiers selectable from a single typeahead; zero behavioral regression for airport-tier searches (today's "Flying from" path).
1a. Field always resolves to at least a region (geo-default or NA-whole), never empty; refining to country/city/airport is optional and narrows leg-2; region-only runs leg-1 discovery.
2. NYC city-tier search fans out JFK+EWR+LGA, returns cheapest-per-gateway with expander; per-airport comparisons correct (validated against three independent airport-tier searches).
3. Filter-vs-comparison boundary enforced and tested: Region/Country selections never trigger comparison math.
4. Saved home "airport" in localStorage migrates cleanly to the new field shape (it currently stores an airport object — keep reading it; widen the schema only if needed).

## 4. Constraints & facts (verified)

- `metro_code` does not exist yet — 3.1 delivers it. City *names* cannot substitute (Newark ≠ New York).
- Edge function fan-out: 3 parallel comparison computations per search — check `search-flights` cost/latency; may need a batched param rather than 3 client calls.
- The form's zod schema, localStorage home-airport hydration, and `?destination=` prefill all touch the field being replaced — inventory before build.

## 5. Plan

1. Build kickoff plan-mode: resolve open questions, inventory touchpoints.
2. EF: accept unified origin param (tier + code); implement city fan-out server-side.
3. Form: unified typeahead replacing both fields; tier boundary logic.
4. Results: cheapest-per-gateway + expander UI.
5. Verify empirically (EF first, then UI), tests on tier boundary + fan-out math, PR.

## 6. Open questions

1. **>3-airport metros** (e.g. London has 4+ in table): top-3 by passenger volume (hardcode in metro backfill) vs. configurable? (Recommend: a `rank` column on the metro backfill, top 3 by rank.)
2. Does the unified param land in the EF during 3.1 (country tier) so Phase 2 is UI-only? Coordinate with 3.1's open question 1.
3. Comparison display when only some of a metro's airports have results.
