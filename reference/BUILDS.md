# Treverra — Builds Pipeline

> Index of site builds: sequence, status, dependencies. One PRD per build in `reference/`. Update statuses as builds move; this file is the single place to see the pipeline.
> Statuses: `draft-prd` → `signed-off` → `in-build` → `in-review (PR)` → `live`. Decision items use `open` → `decided`.
> **Last updated:** 2026-06-09

## Shipped (context)

| Build | PRD | Status | Shipped |
|---|---|---|---|
| Homepage expansion (chrome, hero, trove row, how-it-works, latest guides) | PRD-homepage-expansion.md | **live** | 2026-06-07 |
| Trove prices (NA-origin min fares + price ordering, `homepage_min_prices` RPC) | PRD-homepage-expansion.md §6 | **live** | 2026-06-08 |
| 3.1 Search form Phase 1 + metro table (`region_code`/`metro_code`, unified `origin_filter`) | PRD-search-form-phase1.md | **live** | 2026-06-08 |
| 3.2 Multi-leg gateway stopover (origin-first two-leg: `origin_gateway_fares` RPC + `search-gateways` EF + progressive two-step UI, flag-gated) | PRD-multi-leg.md | **live** (dev) | 2026-06-09 |
| 3.2.1 Pivot polish (itinerary stay control 2–7 + EF `stay_nights` + hide Trip-Type in pivot) | PRD-pivot-form-polish.md | **live** (dev) | 2026-06-09 |

## Pipeline

| # | Build | PRD | Status | Depends on | Notes |
|---|---|---|---|---|---|
| 0 | **Pivot decision** (origin-required two-leg) | pivot-decision-brief.md | **decided** (2026-06-08) | — | ADOPTED w/ refinements: region-required (point optional), geo-defaulted, NA regions (Eastern/Western/Central + NA-whole), flag-gated. #2 collapses to Variant P. Open sub-item: region boundaries + warmed-coverage threshold. |
| 1 | **3.1 Search form Phase 1** + metro table | PRD-search-form-phase1.md | **LIVE** (merged to dev 2026-06-08) | — | Shipped: `region_code` + `metro_code` migrations; `search-flights` unified `origin_filter` (region+country, v35); form reorder + gated NA region taxonomy. Scope cut to 3.3 (country picker UI) / 3.2 (geo-default). |
| 2 | **3.2 Multi-leg** (origin-first two-leg, Variant P) | PRD-multi-leg.md | **LIVE** (merged to dev 2026-06-09) | #1 done ✓ | Shipped: date-aware `origin_gateway_fares` RPC + `search-gateways` EF (cache-first leg-2 + live fallback, origin-continent exclusion, three-state savings) + progressive two-step "side quest" UI w/ PostLink (flag-gated; browse path at `?pivot=0`, flag defaults ON on dev). Fast-follows: real IP geo-default (v1 used NA stand-in), stay-duration slider, Trip-Type toggle removal, leg-2 corridor warming (ops backlog), prod flag-default go-live decision. |
| 3 | **3.4 User auth** (email/password) | PRD-user-auth.md | draft-prd | — | Model-independent. RLS audit of `authenticated`-role policies is mandatory before signup goes live. |
| 4 | **3.3 Search form Phase 2** (unified origin field) | PRD-search-form-phase2.md | draft-prd | #1, #2 | City tier fans out via metro_code, ≤3 airports. Filter-vs-comparison boundary locked. |
| 5 | **3.5 Saved searches** | PRD-saved-searches.md | draft-prd | #3, form stable | RESCOPED: save-on-demand; the handoff's anon-history migration targets a feature that doesn't exist. |
| 6 | **Tiered search on both ends** (country/region as origin + destination) | brief-tiered-search-both-ends.md | **idea (brief)** | 3.3, EF | "Spain" not "Barcelona". Origin side cheap (EF ready); destination-country = new EF build. Expands 3.3 + needs own EF PRD. Promote to PRD when prioritized. |
| 7 | **Scheduled publishing** (admin date-picker + 3-state model + calendar) | PRD-scheduled-publishing.md | **LIVE** (verified end-to-end on dev 2026-06-09) | — | No infra: public gate is `published_at <= now()`, so future timestamps self-publish. Shipped: 3-state model (Draft/Scheduled/Live; replaced `isPublished` in 5 spots), `SchedulePostDialog` (future-only, :00/:30, AR tz) on both publish paths, `import-post --publish-at`, `/admin/calendar` + nav. Verified: scheduled post went live on its own at the set time, hidden until then. Prod publish remains manual. |
| 8 | **3.2.1 Pivot polish** (stay control + hide Trip-Type) | PRD-pivot-form-polish.md | **LIVE** (merged to dev 2026-06-09) | #2 (live) | Stay control **2–7 nights (default 3) on the ITINERARY** (Step 2, per-route leg-2 re-price) → EF `stay_nights` param; hide Trip-Type in pivot mode. Flag-gated; browse untouched. |
| 9 | **3.2.2 Satellite inspiration** (gateway day-trip posts on the itinerary) | companion of 3.2.1 — PRD TBD | idea | #2 (live) + satellite content | Surface `{gateway}-satellites` posts w/ `meta_description` snippet on Step 2 to justify a longer stay. Feasible (tag-based); content sparse now (only `lis-satellites`). Draft PRD when prioritized. |
| 10 | **SEO rendering / indexability** (server-render or prerender blog routes; dedupe head meta; wire hero alt) | PRD-seo-rendering.md | in-build | — | Built on `feature/seo-rendering` 2026-06-09: Phase 0 (hero_image_alt column [dev migration applied] + import-post.js + BlogPost.tsx + useBlogPost; index.html meta dedupe + @Lovable removed) + Phase B Cloudflare Worker (`ops/seo-edge-worker/`, SSR-from-Supabase for crawlers). Awaiting Josh: PR→dev + `wrangler deploy` + Cloudflare proxy toggle. **ROOT CAUSE of ~zero organic traffic** (SEO audit 2026-06-09): blog is a CSR SPA — per-post title/meta/canonical/JSON-LD inject client-side only; `site:treverra.com` returns nothing indexed. **Phase 0** quick wins (remove duplicate static meta in `index.html`; add `hero_image_alt` column + map in import-post.js + render in BlogPost.tsx). **Phase 1** = edge dynamic-rendering layer (**Option B, decided 2026-06-09**; framework migration deferred) — bot user-agents get a prerendered snapshot with correct per-post head/canonical; honors #7 self-publish (re-caches, no rebuild). Proven root cause: raw fetch of any `/blog/*` returns the identical homepage head, no canonical → GSC "Duplicate without user-selected canonical". IndexNow deferred (Bing/Yandex only). |

## Ops backlog (not site builds)

| Item | Where | Notes |
|---|---|---|
| Enricher merge-gate TTL 5d → 21d | kiwi-cache-enricher skill (`process_kiwi.py` emit_upsert_sql) | Skill discards cache entries the EF would serve for 16 more days. Fix before any pivot-driven origin scale-up. Version-snapshot before editing. |
| Enricher region-key taxonomy (2 → Eastern/Western/Central NA + NA-whole) | kiwi-cache-enricher + search_cache region_filter + EF/RPC region filtering | **Now gating (pivot adopted).** Cache must be keyed so leg-1 can serve per-region recent lows. Prerequisite for 3.2 launch coverage. **Shape → §Ops detail: region-key taxonomy.** |
| Enricher origin scale-up plan | kiwi-cache-enricher cadence | Pivot adopted: which regions warm first (Eastern NA clean), in what order, at what cadence. |
| Leg-2 corridor warming (gateway→dest) | treverra-cache (enricher ext) — **PRD-leg2-corridor-warming.md** (draft 2026-06-09) | 3.2's leg-2 is mostly LIVE (enricher only warms NA-origin/leg-1). Extend enricher: gateway cities as origins, pruned to feasible onward legs. Open: pruning rule + volume budget (compounds w/ kiwi-ladder-M6). Recommend warm-corridors now, short-TTL leg-2 cache later. |
| Legacy cache-row hygiene | search_cache (dev) | Pre-2026-05-22 rows carry mislabeled region_filter / mixed origins. Mitigated by item-level origin filtering everywhere; optional cleanup pass to delete them outright. |
| `tooling-docs/search_cache_handoff.md` regeneration | site repo | Handoff rule: regenerate after any schema/TTL change. TTL changed to 21d; doc still says otherwise (also line-125 "any"-vs-"all" nit). |

## Ops detail: region-key taxonomy

> Shaped 2026-06-08. Gating prerequisite for 3.2 launch coverage. **Couples with the merge-gate TTL fix** (same file, `process_kiwi.py` emit_upsert_sql) — do both under one version-snapshot, not two.

**Goal:** the search_cache is keyed so leg-1 can return per-region recent lows for Eastern / Western / Central NA, with NA-whole resolved as the union. Today the enricher writes ~2 NA region keys.

**Three coupled changes (all must land together or leg-1 reads break):**

1. **Airport→region map** — the source of truth for which origin airport belongs to which region. Same mapping 3.1's backfill uses (Eastern=ET, Central=CT, Western=MT+PT; Mountain→Western pending Josh confirm). Decide once, share between the enricher and the `airports` backfill — do not let the two drift.
2. **Enricher write path** — `kiwi-cache-enricher` tags each cached row with its region key per the map (replacing the current ~2-key scheme). NA-whole is *not* stored; it's a query-time union.
3. **Read path** — `search-flights` EF + the leg-1 RPC (the generalized `homepage_min_prices`) filter on the new region key; NA-whole reads the union across keys. Verify empirically (anon-key invocation) before any 3.2 UI work, per working rules.

**Sequencing:** start in parallel with 3.1 (not at 3.2 kickoff) — re-keying + re-warming is a multi-day cadence job, and 3.2's coverage can't be tested until at least Eastern NA is keyed. Re-warm order follows the scale-up plan (Eastern NA first; it's already clean).

**Guards:** version-snapshot the skill before editing. Item-level region filtering on every read path (legacy rows mislabel `region_filter`). Don't auto-overwrite the skill's inputs.

**Open:** (a) re-key existing rows in place vs. let them age out under the 21d TTL and only new writes carry keys? (b) Mountain-TZ placement (Western vs. Central) — flip is cheap but must be identical in the map and the airports backfill.

## Working rules (apply to every build)

- PRD sign-off before code. Claude builds on `feature/<name>` after Josh pulls dev; Josh pushes/merges PRs; Lovable deploys `dev`.
- DB changes: Supabase MCP migration + mirrored SQL in `site/supabase/migrations/`.
- Edge-function changes verified empirically (anon-key invocation from sandbox) before UI work.
- Open product decisions get surfaced to Josh, never resolved unilaterally.
