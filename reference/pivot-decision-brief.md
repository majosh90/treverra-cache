# Decision Brief — The Origin-Required Pivot

**Status:** DECIDED 2026-06-08 (Josh). Adopted with refinements. This brief is now a decision record; the build spec lives in PRD-multi-leg (3.2, Variant P).
**Date:** 2026-06-08 · Supersedes the pivot framing in `treverra_remaining_build_handoff.md` (2026-05-29) with verified current-state facts.

## Decision (2026-06-08)

**Adopted:** the two-leg gateway-stopover architecture, with these refinements that resolve the original binary:

1. **Origin REGION is required; origin POINT ("Flying From") stays optional.** Region is the input leg-1 actually needs to return real fares; the point only refines leg-2. This is the key reframe — "required" applies at region grain, not airport grain, so it matches what the cache can serve and sidesteps the airport-coverage problem.
2. **Region is always populated, never blank.** Default it via **IP-based geolocation** (region grain needs no browser permission prompt); user can override. Geo failure / VPN / unresolved → a region picker, not an empty state. So "required" is satisfied silently, not as friction.
3. **Region taxonomy (North America):** **Eastern, Western, Central North America**, plus **North America (whole continent)** as a fourth, broadest option. Each anchored by major international airports. The whole-continent option is the natural geo-default fallback when a finer region can't be resolved, and the widest leg-1 net. (Upstream dependency: the cache must be keyed to support these; today it carries ~2 NA region keys — see ops backlog.)
4. **Reversibility is a build requirement, not a hope.** Ship region-required behind a **feature flag** and **keep the origin-optional browse path alive** rather than removing it. The pivot is largely additive at the data layer (leg-1 generalizes a live RPC; leg-2 is the existing search; separate tickets, no interlining), so reverting the funnel is a flag flip, not a rebuild — *as long as the old path isn't deleted.*

**Variant A (reject) is dead** — PRD-multi-leg collapses to the single adopted variant; no Option A re-spec needed.

## Remaining open item (gates launch coverage, not architecture)

**(a) Region boundaries — RESOLVED 2026-06-08.** Banded by time zone: Eastern = ET, Central = CT, Western = MT + PT (Mountain folded into Western). NA-whole = union (no stored value; resolved at query time). Anchor-airport lists + the storage mechanism (`region_code` column vs. derive-at-query) live in PRD-search-form-phase1 §2.4 / open Q5–6.

**(b) Warmed coverage — still open (gates launch, not architecture).** Which regions are warm enough at launch: Eastern NA (NYC) is clean today; Western/Central need enricher scale-up. Launch = **Eastern NA + NA-whole** live, Western/Central fast-follow as corridors warm; the UI gates un-warmed regions so users can't select an empty one.

## What's changed since the May 29 handoff (verified 2026-06-08) — rationale

**For adoption:**
1. **Leg-1 is proven in production.** The homepage trove row ships cached one-to-many discovery today: `homepage_min_prices()` SECURITY DEFINER RPC, item-level NA-origin filtering, 21-day staleness suppression, honest "from $X" framing. The pivot's leg-1 is a generalization of code that's live.
2. **Cache TTL is 21 days** (edge function `CACHE_TTL_DAYS`) — already a discovery-friendly window.
3. **Cache breadth:** 33 destinations, windows spanning Apr–Oct 2026 (~6 months).
4. **Workflow:** direct repo access on feature branches replaced Lovable-prompting — build risk on a structural change is far lower than when the handoff was written.

**Costs accepted:**
1. **Coverage is region-bound.** "Region-required" means we can only answer leg-1 for warmed regions. Real cost = enricher scale-up per region — far lighter than the per-airport matrix the original framing implied, but a standing ops commitment.
2. **Data hygiene debt:** legacy cache rows mislabel `region_filter` (mixed European origins). Every leg-1 read path must filter item-level by region (the RPC already does).
3. **Enricher merge-gate bug:** v1.4 merge SQL gates existing entries at 5 days vs the EF's 21 — fix before scale-up (ops backlog). The region-key expansion (2 → 4 NA) lands here too.

**Synergy:** trove tiles become deep-links into a prefilled region+destination two-leg search — homepage inspiration → product loop closes.

## What didn't depend on this

3.1 (form reorder + country tier + metro table) and 3.4 (auth) were sequenced first regardless. Note: 3.1 now also carries the 4-region NA taxonomy (see ripple in builds.md / the 3.1 PRD).
