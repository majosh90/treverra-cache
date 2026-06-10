# PRD — Homepage Expansion (treverra.com)

**Status:** v2 — decisions locked 2026-06-07, pending final build sign-off
**Repo:** `site/` (Lovable-synced GitHub `majosh90/treverra`, deploys from `dev`)

## 1. Problem

The homepage is a bare search form. The build already contains a full blog surface (`/blog`, `PublicLayout` nav+footer, `BlogPostCard`) but the homepage links to none of it. Cold visitors get no explanation of the product; 12 published posts across 7 destinations are invisible from the front door; and the search tool requires already knowing your destination — there is nothing for the visitor who doesn't know where to go yet.

## 2. Success criteria

1. Search remains the hero — form visible without scrolling, mobile and desktop.
2. A first-time visitor understands the product from the hero + How-it-works band alone.
3. Destination-inspiration cards render live from published posts (no hardcoding), one per destination, and grow automatically as new destinations publish.
4. Homepage shares site chrome (nav Search | Blog, footer) and gets Helmet meta (title, description, canonical, OG).
5. When search results are active, marketing bands hide — page becomes the focused tool (Decision: results-vs-bands = option B).
6. No regressions: search flow, PostLink cross-links, map, admin untouched. `npm test` + `vite build` pass.
7. Copy passes templates v2.1 cliché/honest-pricing rules.

## 3. Decisions log (2026-06-07)

- **Hero copy (locked 2026-06-07):** H1 **"Every great trip has side quests."** (replaces "Flights, in reverse.") + subline **"A trove of unexpected destinations."** Division of labor: H1 = worldview, subline = brand, clarifier line = mechanics (proposed: "Tell us where you're going — we'll surface the cheapest gateway cities, and the side trips worth taking from there." Final copy at build review). Side-quest energy also echoes in How-it-works step 3.
- **Discover row heading:** **"From the trove"** — hero names the trove, the row opens it.
- **Results behavior:** option B — hide all bands below the search column while results are showing.
- **Card strategy:** primary row = destination-inspiration cards (one per destination, max). Secondary row = Latest guides (3 most recent + "All guides →").
- **Flagship-post selection rule:** per primary destination, prefer tag `itinerary` (earliest published = the primer), fall back to `listicle`, then any. Optional future override: a `featured-destination-card` tag beats the heuristic (tags already editable in admin — no schema change).
- **Prices on destination cards:** FAST-FOLLOW, not this round (see §6).
- **Email capture band:** deferred.
- **Workflow:** Claude edits + commits locally on `feature/homepage-expansion` (no push access — credentials stay in Josh's keychain); Josh pushes the branch and merges the PR into `dev`; Lovable auto-syncs from GitHub (no manual re-upload). Don't prompt Lovable to edit homepage files while the branch is open. Never force-push `dev`/`main`.

## 4. Page structure (top → bottom)

1. **Site chrome:** `PublicLayout` (nav Search | Blog + footer) wraps the page.
2. **Hero + search:** brandmark, "Every great trip has side quests.", "A trove of unexpected destinations.", clarifier line, `SearchForm`. Behavior unchanged. Active results render under the form and suppress bands 3–5.
3. **"From the trove"** — destination cards, one per destination (currently 7: Porto, Lisbon, Madrid, Reykjavik, Dublin, Paris/Orly, Brussels), each linking to the destination's flagship post. Card shows hero image, destination name (city, country), post title. Price slot reserved for fast-follow.
4. **"How it works"** — 3 steps: pick where you're going → see the cheapest ways in → build the trip from there.
5. **"Latest guides"** — 3 most recent published posts (existing `BlogPostCard`), "All guides →" to `/blog`.
6. **Footer** (from `PublicLayout`).

Order rationale: inspiration (3) outranks explanation (4) for return visitors and feeds the search loop; How-it-works still above the fold-adjacent zone for cold visitors via short hero clarifier.

## 5. Constraints

- **Live-on-dev:** site reads `treverra-dev` with the anon key; all homepage queries must filter `published_at is not null and <= now()` exactly like `useBlogList`. Drafts must never leak.
- **Data note:** `posts` has no `post_type` column — type lives in `tags` (verified: `itinerary`/`listicle`/`satellite`/`value-prop` consistently applied across all 12 published posts).
- **Design language:** existing shadcn tokens + treverra palette (terra #C4621D family). No new deps.
- **Mobile-first:** bands `max-w-6xl`; search column keeps its narrow width.
- SPA stays; meta-only SEO (no SSR/prerender this round).

## 6. Fast-follow — price enrichment (separate build, not blocking; decisions updated 2026-06-07)

Goal: destination cards show a price line between city and post title — "**from $233**" (terra accent, 500 weight) + muted "one-way from North America". **No as-of date displayed** (Josh) — staleness handled by silent suppression instead.

- **Source rule — item-level origin filter is mandatory.** `region_filter='north_america'` rows are NOT trustworthy: legacy rows (≤2026-05-20) carry 100+ European origins ($14–24 intra-Europe fares — the misleading-min source). Fresh enricher rows (≥2026-05-22) are clean (EWR/JFK/LGA/LAX). The endpoint must compute min over result items whose `origin_iata` is in a North America airport set, never trust the row label.
- **City-level aggregation:** price per card = min across all the city's airports (Paris = min(ORY, CDG) → CDG $233 covers the ORY-flagship card).
- **Access:** `search_cache` RLS has zero policies → anon can't read (verified). Expose via small edge function or `SECURITY DEFINER` view returning only `{destination_iata, min_price}` computed with the rules above.
- **Suppression:** no price line when no clean NA-origin data or freshest qualifying row >21 days old.
- **Ordering switch (Josh, 2026-06-07):** "From the trove" orders by lowest NA-origin price ascending; unpriced cards follow, newest-first. Until this lands, interim order = newest-flagship-first.
- Coverage: clean NA prices exist for Paris $233, Madrid $238, Dublin $271, Porto $281, Lisbon $294 (June 4). **KEF + BRU need one enricher corridor run each (NYC origin) before enabling.**

## 7. Build plan

1. Branch `feature/homepage-expansion` off `dev`.
2. Wrap `Index.tsx` in `PublicLayout`; verify search/results/map unaffected.
3. New `useDestinationCards` hook (published posts + tags + post_destinations + airports; flagship-per-destination rule client-side — corpus is small) + `DestinationCard` + "From the trove" section.
4. `HowItWorks` section (static copy).
5. `LatestGuides` section (slim `useBlogList`, limit 3).
6. Hide bands 3–5 when `searchParams !== null`.
7. Helmet meta on `/`.
8. Verify: `npm test`, `vite build`, manual click-through; copy check against templates v2.1.
9. Update HANDOFF.md; PR to `dev`; Josh reviews + merges; Lovable deploys.

## 8. Remaining open items

1. Clarifier-line copy (proposed: "Tell us where you're going — we'll surface the cheapest gateway cities, and the side trips worth taking from there.") — approve at build review.
2. Destination card visual treatment (image-led like BlogPostCard vs. tighter destination tile) — Claude proposes in the PR; Josh judges in preview.
3. Fast-follow build (§6) — schedule after homepage merges.
