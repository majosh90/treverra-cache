# PRD — SEO Rendering / Indexability

> Status: **in-build** (signed off + built on `feature/seo-rendering` 2026-06-09; awaiting PR→dev + Worker deploy) · Build #10 in `reference/builds.md` · Authored 2026-06-09
> One-line: blog posts are client-side rendered, so search engines see an empty shell with the wrong meta. Fix the rendering path so posts are indexable, and close two head-tag bugs that ride along with it.

## Problem

Treverra is a **client-side-rendered SPA** (`vite_react_shadcn_ts`, a Lovable export; `vite build` with no SSR or prerender). Every blog URL ships the *same* `site/index.html` shell:

- static `<title>Treverra — Every great trip has side quests.</title>`
- static homepage `<meta name="description">`

All per-post SEO — title, description, canonical, Open Graph, and the Article/FAQ JSON-LD in `site/src/components/blog/BlogSEO.tsx` — is injected **client-side by react-helmet-async, only after React mounts and fetches the post from Supabase.** A crawler that doesn't execute JS sees the homepage shell on every post; a crawler that does (Googlebot, Ahrefs JS-render) sees the real tags but on a slow, second-wave pass that a young, low-authority domain can't rely on.

**Empirical signal:** `site:treverra.com` returns zero pages from the domain (only the unrelated Cornwall cottage and `trevera.com` consultancy). Combined with the reported ~zero organic traffic, the most likely cause is that **posts are barely being indexed** — not keyword targeting. Keyword work (Build: keyword-themes-workflow) is downstream of this and largely wasted until it lands.

Two head-tag defects compound it, both confirmed in code:

1. **Duplicate meta description.** `index.html` hard-codes one `<meta name="description">`; Helmet injects a second per-post one at runtime without removing the static one (it only manages tags it created). JS-rendering crawlers see two. This is the "multiple meta description tags" the audit flagged.
2. **Hero image alt text is dropped.** `site/src/pages/blog/BlogPost.tsx` renders the hero with hard-coded `alt=""`. The polisher *generates* `hero_image_alt`, but `tools/import-post/import-post.js` never stores it and there's no `hero_image_alt` column. So every hero ships with empty alt. (Body `<Figure>` images do carry alt from the polisher and are fine.)

## Success criteria

- A blog post URL, fetched with **JS disabled** (`curl` / view-source), returns the post's real `<title>`, `<meta name="description">`, canonical, OG tags, and Article JSON-LD in the initial HTML.
- Exactly **one** `<meta name="description">` per rendered page.
- Hero images render a non-empty, descriptive `alt` sourced from `hero_image_alt`.
- Google Search Console Pages report shows published posts moving from "Discovered/Crawled – not indexed" to "Indexed" over the weeks following deploy.
- No regression to the existing (good) canonical/OG/JSON-LD/sitemap setup.

## Scope

**In.** Blog post routes (`/blog/:slug`) and the blog index. Head-tag correctness. Hero alt data path (DB column → import → render). The rendering-strategy decision and its implementation.

**Out (this build).** IndexNow (Bing/Yandex only — negligible for Google-organic goal; park it). Keyword targeting (separate build). Non-blog routes beyond what the rendering fix covers for free. Any prod publish (manual, per hard guard).

## Constraints

- **Hosting is Lovable**, which deploys the static SPA build (`working rules`, builds.md). Lovable does not do SSR. Whatever we choose must either (a) be producible by the Lovable `vite build` as static output, or (b) live in a layer in front of Lovable, or (c) require migrating the site's hosting/framework. This is the load-bearing constraint.
- **Build #7 (scheduled publishing) self-publishes without a rebuild** — `published_at <= now()` flips a post live with no deploy. Any *build-time* prerender only snapshots posts that exist at build time; self-published-later posts wouldn't get a snapshot until the next build. The rendering choice has to account for this.
- DB change → Supabase MCP migration + mirrored SQL in `site/supabase/migrations/` (dev only; never prod).
- Builds on `feature/seo-rendering` after Josh pulls dev; Josh merges PRs; Lovable deploys dev.

## Plan

**Phase 0 — quick wins (independent, low-risk, shippable in a day):**

1. Remove the hard-coded `<title>`/`<meta name="description">`/OG/Twitter description from `index.html` *or* convert them to clearly-homepage defaults that Helmet overrides — eliminating the duplicate-description tag. (Verify rendered DOM has exactly one.)
2. Add `hero_image_alt` column (migration), map it in `import-post.js`, render it in `BlogPost.tsx`. Backfill existing posts from their frontmatter where available.

These ship regardless of the Phase 1 decision and remove two confirmed defects immediately.

**Phase 1 — the rendering decision (the real fix).** Pick one; each surfaced to Josh, not chosen unilaterally:

| Option | What it is | Pros | Cons / risk |
|---|---|---|---|
| **A. Build-time prerender** | Add react-snap / `vite-plugin-prerender` (Puppeteer) to crawl routes at build and emit static HTML per post. | Smallest change; stays on Lovable if Lovable runs the full build + serves emitted files. | Only covers posts at build time → **breaks against #7 self-publish** unless every publish triggers a rebuild. Need to confirm Lovable runs/serves it. |
| **B. Edge prerender layer** | Put a CDN/worker (e.g. Cloudflare) in front that serves a server-rendered snapshot to bots, app to humans. | Keeps the SPA; covers dynamically-published posts (renders on request). | New infra + a hosting layer in front of Lovable; "cloaking" must be done correctly; another moving part. |
| **C. Migrate to SSR/SSG framework** | Port the site to Next.js or Astro with per-request/ISR rendering off Supabase. | The correct long-term answer; true server `generateMetadata`; covers self-publish natively. | Largest lift; leaves Lovable's authoring/deploy loop; biggest disruption to the current build cadence. |

**DECISION (2026-06-09): Option B — edge dynamic-rendering layer.** Framework migration (C) explicitly deferred ("strictly later"). Mechanics:

- Put a proxy/CDN in front of treverra.com (e.g. Cloudflare) or a prerender service (Prerender.io / self-hosted Rendertron). For **bot user-agents** (Googlebot, Bingbot, etc.), it renders the SPA headlessly and serves cached HTML containing the **hydrated head** — correct per-post title, meta description, canonical, OG, and Article/FAQ JSON-LD. Humans continue to get the SPA from Lovable.
- This directly fixes "Duplicate without user-selected canonical": the bot snapshot carries a unique per-post head + a real canonical.
- It honors Build #7's self-publish-without-rebuild: prerender renders on demand and re-caches, so a post that flips live via `published_at <= now()` gets a correct snapshot without a deploy. (This is the specific reason B beat the build-time prerender option.)
- **Parity requirement:** the bot snapshot must be equivalent to what users see — dynamic rendering is permitted, cloaking (different content) is penalized. Note Google treats dynamic rendering as a transitional workaround, which is consistent with deferring the real SSR move to C.

Phase 0 is still required even with B: the prerendered snapshot reflects the hydrated DOM, where the static `index.html` description **and** the Helmet description both exist — so the duplicate-meta dedupe still has to happen, and the hero-alt wiring is unaffected. Also clear the `twitter:site: @Lovable` leftover while in `index.html`.

## Resolved (2026-06-09)

- **Rendering strategy:** Option B (edge dynamic rendering). Framework move deferred.
- **Edge platform = Cloudflare Worker.** `dig` confirms treverra.com nameservers are Cloudflare (`laura/sam.ns.cloudflare.com`); apex resolves to Lovable origin `185.158.133.1`, currently DNS-only (grey cloud). So we enable the proxy (orange cloud) on the blog routes and run a Worker that serves bots a rendered snapshot and passes humans through to Lovable. No nameserver migration, no new hosting platform.
- **Lovable build mechanics:** confirmed working — the live `sitemap.xml` lists all 16 posts with `lastmod` as recent as the same day, so Lovable runs the full `vite build` and serves its output. Discovery is not the bottleneck; rendering is.
- **GSC ownership:** verified (Josh confirmed; verification meta serves on every route).

## Open questions (for Josh)

1. **Render source for the Worker** — the one remaining architecture call (see AskUserQuestion 2026-06-09): (A) Worker does lightweight SSR by fetching post JSON from Supabase REST + emitting head + body HTML — cheapest, no headless browser, reuses fields import already stores, handles #7 live; (B) Worker proxies bots to Prerender.io (headless-renders the real SPA — exact parity, monthly cost, third-party dep); (C) Cloudflare Browser Rendering (headless in-Worker, Workers Paid). Lean: **A**.
2. **Cache invalidation on publish:** trigger to refresh a post snapshot when it goes live (short TTL + revalidate vs scheduled-publish purge). Couples with Build #7. (With option A, a short TTL against live Supabase data largely self-solves this.)
3. **Sitemap submission:** sitemap is healthy but GSC only knows 4 URLs — confirm `sitemap.xml` is submitted under GSC → Sitemaps; if not, submit it (discovery win; indexing still waits on the render fix).

## GSC baseline (2026-06-09)

Google Search Console Pages report, captured 2026-06-09 — the before-state and success metric:

- **4 URLs total known to Google; 1 indexed, 3 not.** The 1 indexed page is almost certainly the homepage — the only route whose *raw* HTML carries real content + meta. Blog posts are effectively undiscovered/unindexed.
- Not-indexed reasons (both downstream of CSR):
  - **"Duplicate without user-selected canonical" (1)** — canonical is Helmet-injected, absent from raw HTML; every route also serves the same shell, so Google treats posts as duplicates and can't honor a canonical it never saw. Phase 1 (server-rendered canonical + unique per-post HTML) resolves this.
  - **"Page with redirect" (2)** — 2 URLs 301 elsewhere; Google drops the redirecting form. Likely domain canonicalization (www vs apex / http→https / trailing slash) or sitemap listing redirecting URLs. **Quick separate diagnosis: URL-inspect the 2 to see source→target; fix the sitemap or the redirect.**

**Success metric restated concretely:** indexed count climbs from 1 toward the full published-post count; "Duplicate without user-selected canonical" and "Page with redirect" buckets drain to ~0.

## Evidence (live fetch, 2026-06-09)

Raw HTML (no JS) of `https://treverra.com/blog/3-days-porto-portugal-starter` returns the **identical homepage head** — `title: Treverra — Every great trip has side quests.`, homepage description, homepage OG image, `twitter:site: @Lovable`, and **no `<link rel="canonical">`**. Same head as the homepage and every other post. This is the duplicate-shell that produces "Duplicate without user-selected canonical." `sitemap.xml` and `robots.txt` are healthy; `www → apex` 301 works (apex is canonical).

## Evidence (verified in code)

- `site/index.html` L6–7, L21–28 — static title + meta description + OG/Twitter.
- `site/src/components/blog/BlogSEO.tsx` — all per-post head tags inside `<Helmet>` (client-side).
- `site/package.json`, `site/vite.config.ts` — plain `vite build`; only build plugin is the sitemap generator; no SSR/prerender.
- `site/src/pages/blog/BlogPost.tsx` — hero `<img alt="">` hard-coded.
- `tools/import-post/import-post.js` — `postRow` omits `hero_image_alt`.
- `reference/builds.md` working rules — "Lovable deploys dev."
