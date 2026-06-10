# PRD — Search Form Phase 1 + Metro Table (Build 3.1)

**Status:** IN-BUILD → ready for PR (`feature/search-form-phase1`, 2026-06-08). Dev: `region_code` + `metro_code` migrations applied; `search-flights` EF gained unified `origin_filter` (region+country), deployed v35; form reordered with gated NA region taxonomy, tsc/eslint clean.
**Scope cut (2026-06-08):** the **country picker UI** moves to 3.3 (unified typeahead is its proper home; building an interim dropdown is rework — EF support is already deployed/ready). **Geo-default** moves to 3.2 (it's part of the region-required pivot UX). Both were originally listed here.
**Date:** 2026-06-08 (rev. post-decision) · **Pivot exposure:** PIVOT DECIDED 2026-06-08 — this build now carries the NA region taxonomy + airport→region backfill (see §2.2a, §2.4). Sequencing first still holds. · **Depends on:** nothing

## 1. Problem

The search form orders fields Destination → Flying From → trip/dates → Origin Region, splitting the two origin concepts and burying the region filter at the bottom. The region selector offers continent-level granularity only, though `airports.country` is fully populated. Separately, multi-airport metros have no first-class representation — the trove row's Paris card works only because ORY/CDG share a city *name*; origin metros break on names entirely (Newark ≠ New York).

## 2. Scope

1. **Reorder:** Origin Region moves directly under Destination (origin concepts adjacent, region filter promoted).
2. **Country tier on the Origin Region selector** — filter-only, reuses the existing region-filter mechanism end-to-end (form → edge function `search-flights` → cache/SerpApi filtering). No comparison math at region or country level (locked boundary, carried from the handoff).
2a. **NA region taxonomy (NEW — post-decision):** replace continent-level "North America" with **Eastern / Western / Central North America + North America (whole)**. Banded by time zone — Eastern = ET, Central = CT, Western = MT+PT (Mountain folded into Western); NA-whole = union and the geo-default fallback. This is the required-region gate the pivot depends on (region-required, point-optional); the selector exposes these as first-class options. UI gates finer regions to warmed enricher coverage so a user can't pick an empty region (launch: Eastern NA + NA-whole warmed; Western/Central appear as corridors warm).
2b. **Region geo-default (NEW):** default the Origin Region via **IP-based geolocation** (region grain — no browser permission prompt); user-editable; geo failure / VPN / unresolved → NA-whole (never blank). Region is now always populated. *Build-kickoff call: land geo-default here in 3.1, or in 3.2 where multi-leg consumes it? (see open Q4.)*
3. **Metro mapping (pulled forward from 3.3 as a freebie):** add `airports.metro_code text null` + backfill the multi-airport metros we care about (NYC: JFK/EWR/LGA; LON: LHR/LGW/STN/LTN; PAR: CDG/ORY; TYO: NRT/HND; MIL: MXP/LIN; plus any others present in the 433-row table). Migration applied to dev via MCP AND mirrored in `site/supabase/migrations/`. No UI consumes it yet (3.3 does); optionally harden the trove row's city grouping with it.
4. **Airport→region backfill (NEW — post-decision):** alongside `metro_code`, assign each NA-origin airport to Eastern / Western / Central NA by time zone (Mountain → Western). Eastern: JFK/EWR/LGA, BOS, PHL, IAD/DCA, ATL, MIA/FLL, MCO, CLT, DTW, YYZ/YUL/YOW, CUN. Central: ORD/MDW, DFW/DAL, IAH/HOU, MSP, STL, MCI, MSY, AUS/SAT, BNA, YWG, MEX/GDL/MTY. Western: LAX, SFO, SAN, SEA, PDX, LAS, SJC, DEN, PHX, SLC, YVR/YYC/YEG. NA-whole = union (no stored value; resolved at query time). Mechanism TBD at kickoff: a `region_code` column on `airports` vs. deriving from existing tz/country data — prefer whatever the leg-1 RPC (3.2) can filter on cheaply. Migration mirrored in repo.
5. **RESOLVED (was HOLD):** the "Origin Region required when Flying From is empty" conditional is **gone** — the decision makes region *always populated* (geo-defaulted) and point optional, so there's no two-field conditional to build. The selector simply always carries a region.

## 3. Success criteria

1. Field order on `/`: Destination → Origin Region (with country tier) → Flying from (optional) → trip type → dates.
2. Origin Region selector offers Eastern / Western / Central NA + NA-whole; finer regions gated to warmed coverage (un-warmed regions not selectable or clearly marked); NA-whole always available; region is pre-populated via geo (or NA-whole fallback) and never blank.
3. A country-level filter (e.g. "Portugal") returns only results whose origin airports are in that country, via the same code path as region filtering — verified empirically against the edge function before UI work.
4. `metro_code` populated for all airports in multi-airport metros; null elsewhere; trove behavior unchanged (or strictly improved if hardened).
5. NA-origin airports carry a resolvable region assignment (Eastern/Western/Central); leg-1 (3.2) can filter on it; NA-whole resolves as the union.
6. No regression: existing region filtering, comparison banner, map view, PostLink. `npm test` + build pass.

## 4. Constraints & facts (verified)

- `airports`: 433 rows, `country` populated, 127 distinct countries. No `city_code`/`metro_code` today.
- Edge function currently filters by `origin_region`; country needs a parallel `origin_country` param (or a unified filter param) — prefer whichever shape the Phase 2 unified field can adopt without another EF change.
- Form is react-hook-form + zod in `SearchForm.tsx`; selector is a shadcn Select. Country tier likely needs a grouped/typeahead control (127 entries don't fit a flat Select) — UX call below.

## 5. Plan

1. Branch `feature/search-form-phase1` (after Josh pulls dev).
2. Migration: `metro_code` + backfill (MCP + repo mirror).
3. Edge function: accept + apply country filter; test empirically with anon-key invocations from the sandbox before touching UI.
4. Form: reorder; country tier UI; wire param.
5. Verify (tsc/tests/build/lint + manual), commit, PR.

## 6. Open questions

1. Country tier UX: grouped Select (region → countries) vs typeahead within the selector? (Recommend: single selector listing the NA regions first, then countries grouped under region headers.)
2. Backfill list: confirm which metros beyond NYC/LON/PAR/TYO/MIL exist in the airports table and matter.
3. Should the trove row switch to `metro_code` grouping in this build or stay name-based until 3.3?
4. **Geo-default placement:** land the IP-geo region default in 3.1 (region always-populated from first paint) or in 3.2 (when multi-leg actually consumes it)? Leaning 3.1 so the required-region invariant holds form-wide from the start.
5. **Region storage mechanism:** `region_code` column on `airports` vs. derive from tz/country at query time — decide with the 3.2 leg-1 RPC's filter needs in view.
6. **Mountain TZ placement:** confirmed Western (DEN/PHX/SLC). Flip to Central is a one-line backfill change if Josh prefers.
