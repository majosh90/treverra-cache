/**
 * Treverra SEO edge Worker — Build #10, Phase B (Option B: edge dynamic rendering).
 *
 * Treverra's site is a client-side-rendered SPA on Lovable: every /blog/* URL serves the
 * same homepage shell with no per-post <title>/description/canonical until JS runs. Crawlers
 * see duplicate empty shells → "Duplicate without user-selected canonical" in GSC, ~0 indexed.
 *
 * This Worker sits on the treverra.com/blog* route. For CRAWLER user-agents it renders the
 * post (or the blog index) server-side directly from Supabase REST — correct head + readable
 * body — and returns it. HUMANS are passed straight through to the Lovable origin (the SPA is
 * untouched). Because it reads live Supabase data per request (short edge cache), posts that
 * self-publish via Build #7 (published_at <= now()) get a correct snapshot with no rebuild.
 *
 * No headless browser, no third-party prerender dependency. Reads the public anon key only.
 */

import { marked } from "marked";

marked.setOptions({ gfm: true, breaks: false });

// Crawlers that should receive the server-rendered HTML. Humans (anything not matching) are
// passed through to origin, so a missed bot just gets the normal SPA — never a broken page.
const BOT_RE =
  /(googlebot|google-inspectiontool|bingbot|slurp|duckduckbot|baiduspider|yandex|sogou|exabot|facebookexternalhit|facebot|twitterbot|linkedinbot|embedly|quora link preview|pinterest|slackbot|slack-imgproxy|telegrambot|whatsapp|discordbot|applebot|ahrefsbot|semrushbot|rogerbot|screaming frog|mj12bot|dotbot|petalbot|bytespider|gptbot|google-extended|oai-searchbot|chatgpt-user|perplexitybot|claudebot|amazonbot)/i;

const SELECT_POST =
  "slug,title,body_markdown,hero_image_url,hero_image_alt,meta_description,og_image_url,faqs,published_at,updated_at,post_destinations(iata_code)";

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);
    const ua = request.headers.get("user-agent") || "";

    // Only intercept crawlers; everyone else gets the live SPA from Lovable origin.
    if (request.method !== "GET" || !BOT_RE.test(ua)) {
      return fetch(request);
    }

    try {
      const slugMatch = url.pathname.match(/^\/blog\/([^/]+)\/?$/);
      const isIndex = url.pathname === "/blog" || url.pathname === "/blog/";

      if (!slugMatch && !isIndex) return fetch(request);

      // Short-TTL edge cache, isolated from the normal (human) cache by a private key so we
      // never serve crawler HTML to a browser.
      const cache = caches.default;
      const cacheKey = new Request(
        new URL(url.pathname + "?__ssr=1", url.origin).toString(),
        { method: "GET" },
      );
      const cached = await cache.match(cacheKey);
      if (cached) return cached;

      const html = slugMatch
        ? await renderPost(decodeURIComponent(slugMatch[1]), env, request)
        : await renderBlogIndex(env);

      if (html == null) return fetch(request); // not found / error → let the SPA handle it

      const res = new Response(html, {
        headers: {
          "content-type": "text/html; charset=utf-8",
          "cache-control": "public, max-age=300, s-maxage=300",
          "x-treverra-ssr": "1",
        },
      });
      ctx.waitUntil(cache.put(cacheKey, res.clone()));
      return res;
    } catch (err) {
      // Never serve a crawler a broken page — fall back to origin.
      return fetch(request);
    }
  },
};

// ---- Supabase REST -----------------------------------------------------------

async function supabaseGet(env, pathAndQuery) {
  const r = await fetch(`${env.SUPABASE_URL}/rest/v1/${pathAndQuery}`, {
    headers: {
      apikey: env.SUPABASE_ANON_KEY,
      authorization: `Bearer ${env.SUPABASE_ANON_KEY}`,
      accept: "application/json",
    },
  });
  if (!r.ok) throw new Error(`supabase ${r.status}`);
  return r.json();
}

// ---- Renderers ---------------------------------------------------------------

async function renderPost(slug, env, request) {
  const nowIso = new Date().toISOString();
  const rows = await supabaseGet(
    env,
    `posts?slug=eq.${encodeURIComponent(slug)}` +
      `&select=${encodeURIComponent(SELECT_POST)}` +
      `&published_at=not.is.null&published_at=lte.${encodeURIComponent(nowIso)}&limit=1`,
  );
  const post = rows && rows[0];
  if (!post) return null;

  const siteUrl = env.SITE_ORIGIN || "https://treverra.com";
  const canonical = `${siteUrl}/blog/${post.slug}`;
  const title = `${post.title} — Treverra`;
  const description = (post.meta_description || "").trim();
  const image = post.og_image_url || post.hero_image_url || "";
  const heroAlt = (post.hero_image_alt || post.title || "").trim();

  const faqs = Array.isArray(post.faqs)
    ? post.faqs.filter((f) => f && f.question && f.answer)
    : [];

  const articleLd = {
    "@context": "https://schema.org",
    "@type": "Article",
    headline: post.title,
    description,
    author: { "@type": "Organization", name: "Treverra" },
    publisher: { "@type": "Organization", name: "Treverra" },
    datePublished: post.published_at,
    dateModified: post.updated_at,
    mainEntityOfPage: { "@type": "WebPage", "@id": canonical },
  };
  if (image) articleLd.image = image;

  const faqLd =
    faqs.length > 0
      ? {
          "@context": "https://schema.org",
          "@type": "FAQPage",
          mainEntity: faqs.map((f) => ({
            "@type": "Question",
            name: f.question,
            acceptedAnswer: { "@type": "Answer", text: f.answer },
          })),
        }
      : null;

  const head = [
    `<title>${esc(title)}</title>`,
    description && `<meta name="description" content="${esc(description)}" />`,
    `<link rel="canonical" href="${esc(canonical)}" />`,
    `<meta property="og:type" content="article" />`,
    `<meta property="og:title" content="${esc(post.title)}" />`,
    description && `<meta property="og:description" content="${esc(description)}" />`,
    `<meta property="og:url" content="${esc(canonical)}" />`,
    image && `<meta property="og:image" content="${esc(image)}" />`,
    `<meta name="twitter:card" content="summary_large_image" />`,
    `<meta name="twitter:title" content="${esc(post.title)}" />`,
    description && `<meta name="twitter:description" content="${esc(description)}" />`,
    image && `<meta name="twitter:image" content="${esc(image)}" />`,
    `<script type="application/ld+json">${jsonLd(articleLd)}</script>`,
    faqLd && `<script type="application/ld+json">${jsonLd(faqLd)}</script>`,
  ]
    .filter(Boolean)
    .join("\n    ");

  const hero = post.hero_image_url
    ? `<img src="${esc(post.hero_image_url)}" alt="${esc(heroAlt)}" />`
    : "";

  const bodyHtml = marked.parse(preprocessBody(post.body_markdown || ""));

  const faqHtml =
    faqs.length > 0
      ? `<section><h2>Frequently asked questions</h2>` +
        faqs
          .map(
            (f) =>
              `<div><h3>${esc(f.question)}</h3><p>${esc(f.answer)}</p></div>`,
          )
          .join("") +
        `</section>`
      : "";

  return page(
    head,
    `<article>
      ${hero}
      <h1>${esc(post.title)}</h1>
      ${bodyHtml}
      ${faqHtml}
      <p><a href="${esc(siteUrl)}/blog">← Back to all guides</a></p>
    </article>`,
  );
}

async function renderBlogIndex(env) {
  const nowIso = new Date().toISOString();
  const posts = await supabaseGet(
    env,
    `posts?select=slug,title,meta_description,published_at` +
      `&published_at=not.is.null&published_at=lte.${encodeURIComponent(nowIso)}` +
      `&order=published_at.desc&limit=500`,
  );
  const siteUrl = env.SITE_ORIGIN || "https://treverra.com";
  const canonical = `${siteUrl}/blog`;

  const head = [
    `<title>Travel guides — Treverra</title>`,
    `<meta name="description" content="Destination-first travel guides: cheap gateway cities, day trips, rail hops and side quests." />`,
    `<link rel="canonical" href="${esc(canonical)}" />`,
    `<meta property="og:type" content="website" />`,
    `<meta property="og:title" content="Travel guides — Treverra" />`,
    `<meta property="og:url" content="${esc(canonical)}" />`,
  ].join("\n    ");

  const items = (Array.isArray(posts) ? posts : [])
    .map(
      (p) =>
        `<li><a href="${esc(siteUrl)}/blog/${esc(p.slug)}">${esc(
          p.title,
        )}</a>${p.meta_description ? ` — ${esc(p.meta_description)}` : ""}</li>`,
    )
    .join("\n      ");

  return page(head, `<h1>Travel guides</h1>\n    <ul>\n      ${items}\n    </ul>`);
}

// ---- Body preprocessing ------------------------------------------------------
// Convert Treverra's custom JSX-ish tags into crawlable HTML before markdown parsing.

function preprocessBody(md) {
  let s = md;
  // <FlightCTA to="OPO" ></FlightCTA> — interactive CTA, no crawl value → drop.
  s = s.replace(/<FlightCTA\b[\s\S]*?<\/FlightCTA>/g, "");
  s = s.replace(/<FlightCTA\b[\s\S]*?\/>/g, "");
  // <Figure src="" alt="" caption="" credit="" ...></Figure> → real <figure><img>.
  s = s.replace(/<Figure\b([\s\S]*?)>\s*<\/Figure>/g, (_m, attrs) => {
    const src = attr(attrs, "src");
    if (!src) return "";
    const alt = attr(attrs, "alt");
    const caption = attr(attrs, "caption");
    const credit = attr(attrs, "credit");
    const cap = [caption, credit].filter(Boolean).map(esc).join(" ");
    return (
      `<figure><img src="${esc(src)}" alt="${esc(alt)}" loading="lazy" />` +
      (cap ? `<figcaption>${cap}</figcaption>` : "") +
      `</figure>`
    );
  });
  return s;
}

function attr(s, name) {
  const m = s.match(new RegExp(name + '\\s*=\\s*"([^"]*)"'));
  return m ? m[1] : "";
}

// ---- HTML helpers ------------------------------------------------------------

function esc(s) {
  return String(s == null ? "" : s)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function jsonLd(obj) {
  return JSON.stringify(obj).replace(/<\/(script)/gi, "<\\/$1");
}

function page(head, body) {
  return `<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    ${head}
  </head>
  <body>
    ${body}
  </body>
</html>`;
}
