# Treverra SEO edge Worker (Build #10, Phase B)

Server-renders `treverra.com/blog` and `/blog/:slug` **for crawlers only**, directly from
Supabase. Humans are passed through untouched to the Lovable SPA. This is the fix for the
"Duplicate without user-selected canonical" / ~0-indexed problem: crawlers now get a unique
per-post `<title>`, meta description, canonical, OG tags, Article + FAQ JSON-LD, and readable
body HTML instead of the empty SPA shell.

Why an edge Worker (Option B) and not a rebuild-time prerender: posts can self-publish without
a deploy (Build #7, `published_at <= now()`). The Worker reads live Supabase data per request
(300s edge cache), so a self-published post gets a correct snapshot with no rebuild.

## Files

- `src/worker.js` — the Worker. Bot detection, Supabase REST fetch, markdown→HTML (incl.
  `<Figure>` → `<figure><img>` and dropping `<FlightCTA>`), JSON-LD, short edge cache.
- `wrangler.toml` — name, routes (`treverra.com/blog`, `/blog/*`), and vars (Supabase URL +
  **public** anon key + site origin).
- `package.json` — `marked` dependency; `wrangler` for deploy.

## Deploy (one time)

Run these in Terminal from this folder (`ops/seo-edge-worker`):

```bash
npm install
npx wrangler login          # opens a browser; authorize the treverra.com Cloudflare account
npx wrangler deploy         # publishes the Worker + attaches the /blog routes
```

Then in the **Cloudflare dashboard** for treverra.com:

1. **DNS** → set the `treverra.com` A record (and the `www` record) to **Proxied** (orange
   cloud). The Worker can only run on a proxied record; today they are DNS-only (grey).
2. **SSL/TLS → Overview** → set encryption mode to **Full** (so Cloudflare→Lovable stays
   HTTPS).

> ⚠️ Deployment risk to watch: Lovable custom domains sometimes expect DNS-only. After you
> flip the orange cloud, immediately load `https://treverra.com` in a browser. If it errors
> (520/522/525), just toggle the record back to grey cloud (instant, safe revert) and ping me
> — the fallback is to point the Worker at an unproxied `origin.treverra.com` record instead.

## Test (after deploy)

```bash
# Crawler view — should show the PORTO title + meta description + canonical, not the homepage:
curl -A "Googlebot/2.1" https://treverra.com/blog/3-days-porto-portugal-starter | head -40

# Human view — should still be the SPA shell (passthrough), i.e. the generic homepage <title>:
curl -A "Mozilla/5.0" https://treverra.com/blog/3-days-porto-portugal-starter | head -20

# Blog index for crawlers — should list every published post as <a href> links:
curl -A "Googlebot/2.1" https://treverra.com/blog | head -40
```

Then in **GSC → URL inspection**, run **Test live URL** on a post and confirm the rendered
HTML now has the post's own title/description/canonical. Use **Request indexing** on a couple
of posts to prime it; the Pages report should move from 1 indexed upward over following weeks.

## Rollback

- Worker: `npx wrangler delete` (or remove the routes in the dashboard) → all traffic returns
  to the SPA. The site keeps working either way; the Worker only ever *adds* crawler HTML.
- DNS proxy: toggle the records back to grey cloud.
