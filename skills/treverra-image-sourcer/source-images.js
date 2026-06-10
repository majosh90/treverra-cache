#!/usr/bin/env node
/*
 * treverra-image-sourcer v1.4.1 — the "wide polisher".
 *
 * v1.4.1: contact-sheet thumbnails and URLs link to the full-sized image (target=_blank) —
 *         the cropped thumbs are previews only; click through to judge the uncropped photo.
 *
 * v1.4: per-slot-type previews matching the site's ACTUAL rendering (verified against the
 *       cloned site repo, 2026-06-07 — supersedes v1.3's all-square assumption, which came
 *       from the admin form's 80×80 ImageUrlPreview, not the public post):
 *       - hero: 16:9 center cover crop (site: BlogPost.tsx w-full max-h-96 object-cover —
 *         desktop letterboxes WIDER, mobile is near-square; BlogPostCard.tsx card is 16:9).
 *         Keep the subject centered.
 *       - body figures: NO crop (site: Figure.tsx w-full h-auto) — natural aspect ratio.
 *       Search/apply unchanged.
 *
 * Fills the empty image slots in a POLISHED Treverra draft:
 *   - frontmatter hero_image_url / og_image_url ("TODO") + hero_image_credit ("Photo: TBD")
 *   - each body <Figure ... src="TODO" ... credit="Photo: TBD"> tag
 * Does NOT touch alt text or captions (the polisher wrote those).
 *
 * Modes:
 *   node source-images.js --draft <path> [--city <name>] [--per-provider 3]
 *                         [--query "<terms>" [--slot <id>]] [--contact-sheet <path.html>]
 *       -> prints per-slot candidates JSON + writes an HTML contact sheet (thumbnails render in a real browser).
 *   node source-images.js --draft <path> --apply <selections.json>
 *       -> writes chosen url+credit in place; pings Unsplash download; reconciles the polisher report.
 *
 * Keys (in order): process.env (pass inline in Cowork/sandbox runs) -> $IMAGE_SOURCER_ENV
 *   -> .env beside the script -> ./.env (cwd) -> canonical cowork .env.  (v1.1 #1)
 */
'use strict';
const fs = require('fs');
const path = require('path');

// ---- env (v1.1 #1: more candidates so sandbox/installed runs find keys) ----
function loadEnv() {
  const candidates = [
    process.env.IMAGE_SOURCER_ENV,
    path.join(__dirname, '.env'),
    path.join(process.cwd(), '.env'),
    '/Users/jma/Documents/Claude/Treverra/skills/treverra-image-sourcer/.env',
  ].filter(Boolean);
  const out = {};
  for (const envPath of candidates) {
    try {
      if (!fs.existsSync(envPath)) continue;
      for (const line of fs.readFileSync(envPath, 'utf8').split('\n')) {
        const m = line.match(/^\s*([A-Z0-9_]+)\s*=\s*(.*)\s*$/);
        if (m && !out[m[1]]) out[m[1]] = m[2].replace(/^["']|["']$/g, '');
      }
    } catch (_) {}
  }
  return {
    unsplash: process.env.UNSPLASH_ACCESS_KEY || out.UNSPLASH_ACCESS_KEY || '',
    pexels: process.env.PEXELS_API_KEY || out.PEXELS_API_KEY || '',
  };
}

function parseArgs(argv) {
  const a = { perProvider: 3 };
  for (let i = 2; i < argv.length; i++) {
    const k = argv[i];
    if (k === '--draft') a.draft = argv[++i];
    else if (k === '--city') a.city = argv[++i];
    else if (k === '--per-provider') a.perProvider = parseInt(argv[++i], 10) || 3;
    else if (k === '--apply') a.apply = argv[++i];
    else if (k === '--query') a.query = argv[++i];
    else if (k === '--slot') a.slot = argv[++i];
    else if (k === '--contact-sheet') a.contactSheet = argv[++i];
  }
  return a;
}

const STOP = new Set(('a an the of in on at from to and or with for wide frame shot view over near' +
  ' ideally authentic not over saturated source stock library commissioned no ai generated images photo image' +
  ' across visible water warm tones golden hour upper deck colored').split(/\s+/));

function keywords(text, max = 4) {
  return (text || '').toLowerCase()
    .replace(/[^a-z0-9\s'-]/g, ' ')
    .split(/\s+/).filter(w => w.length > 2 && !STOP.has(w))
    .slice(0, max);
}

// v1.1 #2: dedup tokens, never double the city, cap length.
function buildQuery(city, text, override) {
  if (override) return override;
  const seen = new Set(); const out = [];
  const cityLc = (city || '').toLowerCase();
  if (city) { out.push(city); seen.add(cityLc); }
  for (const t of keywords(text)) {
    if (seen.has(t)) continue;
    seen.add(t); out.push(t);
    if (out.length >= 5) break;
  }
  return out.join(' ');
}

// v1.5: Commons matches on subject/place names (accents intact), not stock-style keyword
// bags. Use the leading subject phrase of the alt (before the first comma/dash). The stock
// keyword() helper is ASCII-only and mangles Catalan ("romà" -> "rom"), so Commons needs its own.
function buildCommonsQuery(slot, args) {
  if (args.query) return args.query;
  const t = (slot.alt || slot.caption || '').trim();
  const head = t.split(/,| — | – | - /)[0].trim();        // subject phrase before any clause break
  // Keep the leading proper-noun run (place/landmark name), dropping trailing descriptive filler:
  // "Plaça Major de Vic arcaded square on a market" -> "Plaça Major de Vic".
  const conn = new Set(['de', 'la', 'del', 'dels', 'les', 'el', 'i', "d'", "l'", 'da', 'do', 'of', 'the', 'a', 'an', 'sant', 'santa']);
  const words = head.split(/\s+/); const out = [];
  for (const w of words) {
    const isCap = /^[A-ZÀ-Ý]/.test(w);
    const isConn = conn.has(w.toLowerCase());
    if (isCap || (isConn && out.length > 0)) out.push(w); else break;
  }
  let q = out.join(' ').trim();
  if (q.split(/\s+/).filter(Boolean).length < 2) q = words.slice(0, 6).join(' ');   // fallback: first 6 words
  return q || (args.city || '');
}

function splitFrontmatter(raw) {
  const m = raw.match(/^---\n([\s\S]*?)\n---\n?/);
  return m ? { fm: m[1], fmRaw: m[0], body: raw.slice(m[0].length) } : { fm: '', fmRaw: '', body: raw };
}
function fmField(fm, key) {
  const m = fm.match(new RegExp('^' + key + '\\s*:\\s*(.*)$', 'm'));
  return m ? m[1].trim().replace(/^["']|["']$/g, '') : null;
}
function cityFromDraft(fm, args) {
  if (args.city) return args.city;
  const title = fmField(fm, 'title') || '';
  const m = title.match(/\bin\s+([A-Z][\w'’-]+(?:\s+[A-Z][\w'’-]+)?)/);
  if (m) return m[1];
  const slug = fmField(fm, 'slug') || '';
  const sm = slug.match(/-([a-z]+)-(?:portugal|spain|iceland|italy|france|ireland)/);
  return sm ? sm[1].charAt(0).toUpperCase() + sm[1].slice(1) : '';
}

function collectSlots(raw, args) {
  const { fm, body } = splitFrontmatter(raw);
  const city = cityFromDraft(fm, args);
  const slots = [];
  if ((fmField(fm, 'hero_image_url') || '').toUpperCase() === 'TODO') {
    const alt = fmField(fm, 'hero_image_alt') || '';
    const cap = fmField(fm, 'hero_image_caption') || '';
    slots.push({ id: 'hero', type: 'hero', alt, caption: cap, query: buildQuery(city, alt || cap, args.query) });
  }
  const figRe = /<Figure\b[^>]*?>/g; let m, idx = 0;
  while ((m = figRe.exec(body)) !== null) {
    const tag = m[0];
    if (!/src\s*=\s*"TODO"/i.test(tag)) { idx++; continue; }
    const alt = (tag.match(/alt\s*=\s*"([^"]*)"/i) || [, ''])[1];
    const cap = (tag.match(/caption\s*=\s*"([^"]*)"/i) || [, ''])[1];
    slots.push({ id: 'figure-' + idx, type: 'figure', figureIndex: idx, alt, caption: cap,
      query: buildQuery(city, alt || cap, args.query) });
    idx++;
  }
  return { city, slots };
}

async function searchUnsplash(query, key, n, slotType) {
  if (!key) return [{ error: 'no_unsplash_key' }];
  const url = 'https://api.unsplash.com/search/photos?orientation=landscape&per_page=' + n +
    '&query=' + encodeURIComponent(query);
  const r = await fetch(url, { headers: { Authorization: 'Client-ID ' + key } });
  if (r.status === 401) return [{ error: 'unsplash_unauthorized' }];
  if (!r.ok) return [{ error: 'unsplash_' + r.status }];
  const j = await r.json();
  return (j.results || []).map(p => ({
    provider: 'Unsplash', url: p.urls.regular,
    // v1.4: hero previews as a 16:9 server center crop (imgix); body figures are shown
    // natural-aspect because the site never crops them (Figure.tsx w-full h-auto).
    thumb: (slotType === 'hero' && p.urls.raw)
      ? p.urls.raw + '&fit=crop&w=480&h=270&q=80&auto=format'
      : p.urls.thumb,
    photographer: p.user && p.user.name, photographer_url: p.user && p.user.links && p.user.links.html,
    credit: 'Photo by ' + (p.user ? p.user.name : '?') + ' on Unsplash',
    download_location: p.links && p.links.download_location,
    // v1.6: the image's own description, for caption↔image reconciliation
    depicts: [p.alt_description, p.description, (p.tags || []).map(t => t && t.title).filter(Boolean).slice(0, 6).join(', ')].filter(Boolean).join(' — '),
  }));
}
async function searchPexels(query, key, n, slotType) {
  if (!key) return [{ error: 'no_pexels_key' }];
  const url = 'https://api.pexels.com/v1/search?orientation=landscape&per_page=' + n +
    '&query=' + encodeURIComponent(query);
  const r = await fetch(url, { headers: { Authorization: key } });
  if (r.status === 401) return [{ error: 'pexels_unauthorized' }];
  if (!r.ok) return [{ error: 'pexels_' + r.status }];
  const j = await r.json();
  // v1.1 #3: a bad key can still 200 — treat a missing photos array / error body as auth failure.
  if (j.error || !Array.isArray(j.photos)) return [{ error: 'pexels_bad_response (likely invalid key)' }];
  return j.photos.map(p => ({
    provider: 'Pexels', url: (p.src && (p.src.large2x || p.src.large)),
    // v1.4: hero = 16:9 server center crop of the original (src.tiny is pre-cropped 280×200
    // and would double-crop); body figures = src.medium (aspect-preserved, h=350) uncropped.
    thumb: p.src && (
      slotType === 'hero'
        ? (p.src.original ? p.src.original + '?auto=compress&cs=tinysrgb&fit=crop&w=480&h=270' : p.src.tiny)
        : (p.src.medium || p.src.tiny)),
    photographer: p.photographer, photographer_url: p.photographer_url,
    credit: 'Photo by ' + p.photographer + ' on Pexels', download_location: null,
    depicts: p.alt || '',   // v1.6: Pexels alt text, for caption↔image reconciliation
  }));
}

// v1.5: Wikimedia Commons provider (license-clear, attribution captured). Fills the
// off-radar-subject gap Unsplash/Pexels miss — heritage sites, museums, regional food,
// specific monuments. Keyless. Honors CC/PD licensing: every credit carries author + license.
async function searchCommons(query, n, slotType) {
  const BAD = /\.svg$|escut|coat of arms|\bmap\b|\bmapa\b|locator|diagram|\blogo\b|plànol|seal|blason/i;
  const url = 'https://commons.wikimedia.org/w/api.php?action=query&format=json&origin=*' +
    '&generator=search&gsrnamespace=6&gsrlimit=' + (n * 2) +
    '&gsrsearch=' + encodeURIComponent(query + ' filetype:bitmap') +   // exclude PDF/DjVu book scans
    '&prop=imageinfo&iiprop=url|extmetadata|mime|size&iiurlwidth=520';
  let j;
  try {
    const r = await fetch(url, { headers: { 'User-Agent': 'Treverra-image-sourcer/1.5 (editorial; license-clear search)' } });
    if (!r.ok) return [];
    j = await r.json();
  } catch (_) { return []; }
  const pages = (j && j.query && j.query.pages) ? Object.values(j.query.pages) : [];
  pages.sort((a, b) => (a.index || 0) - (b.index || 0));
  const out = []; const seen = new Set();
  for (const p of pages) {
    const ii = p.imageinfo && p.imageinfo[0]; if (!ii) continue;
    if (!/^image\/(jpeg|png)/.test(ii.mime || '')) continue;   // no svg/gif/tiff
    if ((ii.width || 0) < 800) continue;                         // usable resolution
    if (BAD.test(p.title || '')) continue;                      // skip logos/maps/coats-of-arms
    if (seen.has(ii.url)) continue; seen.add(ii.url);
    const em = ii.extmetadata || {};
    const artist = ((em.Artist && em.Artist.value) || '').replace(/<[^>]+>/g, '').replace(/\s+/g, ' ').trim() || 'Unknown';
    const license = (em.LicenseShortName && em.LicenseShortName.value) || (em.License && em.License.value) || 'see source';
    out.push({
      provider: 'Wikimedia Commons', url: ii.url, thumb: ii.thumburl || ii.url,
      photographer: artist, photographer_url: ii.descriptionurl,
      credit: artist + ' / Wikimedia Commons (' + license + ')',
      license, download_location: null,
      // v1.6: file title + object name + description, for caption↔image reconciliation
      depicts: [
        (p.title || '').replace(/^File:/, '').replace(/\.[a-z0-9]+$/i, '').replace(/_/g, ' '),
        ((em.ObjectName && em.ObjectName.value) || '').replace(/<[^>]+>/g, '').trim(),
        ((em.ImageDescription && em.ImageDescription.value) || '').replace(/<[^>]+>/g, '').replace(/\s+/g, ' ').trim(),
      ].filter(Boolean).join(' — '),
    });
    if (out.length >= n) break;
  }
  return out;
}

// v1.1 #4: standalone HTML contact sheet (thumbnails render in a real browser).
function writeContactSheet(file, draft, slots) {
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  let h = '<!doctype html><meta charset="utf-8"><title>image candidates</title>' +
    '<style>body{font:14px system-ui;margin:24px;background:#0f1117;color:#e7e9ee}h2{margin:24px 0 6px}' +
    '.row{display:flex;gap:12px;flex-wrap:wrap}.c{width:240px;border:1px solid #2a2f3c;border-radius:10px;overflow:hidden;background:#171a23}' +
    // v1.4: hero rows preview the site's 16:9 center cover crop; figure rows are uncropped
    // (the site renders body Figures w-full h-auto — natural aspect).
    '.c img{width:100%;display:block}.row.hero .c img{aspect-ratio:16/9;object-fit:cover}.row.figure .c img{height:auto}' +
    '.m{padding:8px 10px;font-size:12px}.m b{color:#6ea8fe}' +
    'code{background:#262b38;padding:1px 5px;border-radius:4px;word-break:break-all}.q{color:#9aa3b2}' +
    'a{color:inherit}.m a{color:#9ecbff;text-decoration:none}.m a:hover{text-decoration:underline}</style>';
  h += '<h1>Image candidates</h1><p class="q">' + esc(draft) +
    '<br>hero: 16:9 center crop (desktop letterboxes wider, mobile near-square — keep the subject centered) · body figures: uncropped, as the post renders</p>';
  for (const s of slots) {
    h += '<h2>' + esc(s.id) + '</h2><div class="q">query: <code>' + esc(s.query) + '</code> · alt: ' + esc(s.alt || '') + '</div>' +
      '<div class="row ' + (s.type === 'hero' ? 'hero' : 'figure') + '">';
    (s.candidates || []).forEach(c => {
      if (c.error) { h += '<div class="c"><div class="m">⚠ ' + esc(c.error) + '</div></div>'; return; }
      // v1.4.1: thumbnail + URL both link to the full-sized image (crops are previews only).
      h += '<div class="c"><a href="' + esc(c.url) + '" target="_blank" rel="noopener"><img src="' + esc(c.thumb || c.url) + '" loading="lazy"></a>' +
        '<div class="m"><b>' + esc(c.provider) + ' #' + c.idx + '</b><br>' + esc(c.credit) +
        (c.depicts ? '<br><span class="q">depicts: ' + esc(String(c.depicts).slice(0, 130)) + '</span>' : '') +
        '<br><a href="' + esc(c.url) + '" target="_blank" rel="noopener"><code>' + esc(c.url) + '</code></a></div></div>';
    });
    h += '</div>';
  }
  fs.writeFileSync(file, h);
  return file;
}

async function pingUnsplash(loc, key) { try { if (loc && key) await fetch(loc + '&client_id=' + key); } catch (_) {} }
function setFm(fmRaw, key, value) {
  const re = new RegExp('^(' + key + '\\s*:\\s*).*$', 'm');
  return fmRaw.match(re) ? fmRaw.replace(re, '$1"' + value + '"') : fmRaw;
}

// v1.2 #5: rewrite the polisher report's HUMAN ACTION REQUIRED block from the draft's
// ACTUAL post-fill state. Counts remaining slots from COMMENT-STRIPPED content (so the
// report's own action-item text doesn't self-count), and when fully filled neutralizes
// residual TODO/TBD tokens inside the report so a naive QA grep stays clean.
function reconcileReport(out) {
  const m = out.match(/<!--\s*\r?\nPOLISHER REPORT[\s\S]*?-->/);
  if (!m) return out;
  const start = m.index, end = m.index + m[0].length;
  let report = m[0];

  const { fm, body } = splitFrontmatter(out);
  const bodyNoComments = body.replace(/<!--[\s\S]*?-->/g, '');
  const heroUrl = /hero_image_url\s*:\s*"TODO"/i.test(fm);
  const ogUrl = /og_image_url\s*:\s*"TODO"/i.test(fm);
  const heroCredit = /hero_image_credit\s*:\s*"Photo: TBD"/i.test(fm);
  const bodySrc = (bodyNoComments.match(/src\s*=\s*"TODO"/ig) || []).length;
  const bodyCredit = (bodyNoComments.match(/credit\s*=\s*"Photo: TBD"/ig) || []).length;
  const date = new Date().toISOString().slice(0, 10);
  const allClear = !heroUrl && !ogUrl && !heroCredit && bodySrc === 0 && bodyCredit === 0;

  const bullets = [];
  if (allClear) {
    bullets.push('  ✓ all image URL + credit slots filled by treverra-image-sourcer ' + date + ' — none remaining');
  } else {
    if (heroUrl || ogUrl) bullets.push('  ' + ((heroUrl ? 1 : 0) + (ogUrl ? 1 : 0)) + ' frontmatter image-URL slot(s) still pending');
    if (heroCredit) bullets.push('  1 frontmatter credit slot still pending');
    if (bodySrc) bullets.push('  ' + bodySrc + ' body image-URL slot(s) still pending');
    if (bodyCredit) bullets.push('  ' + bodyCredit + ' body credit slot(s) still pending');
    bullets.push('  (reconciled by treverra-image-sourcer ' + date + ')');
  }
  report = report.replace(/(HUMAN ACTION REQUIRED:\n)([\s\S]*?)(\n\n|\n-->)/,
    (mm, head, _b, tail) => head + bullets.join('\n') + tail);

  if (allClear) {
    report = report
      .replace(/hero_image_url=TODO/g, 'hero_image_url=filled')
      .replace(/og_image_url=TODO/g, 'og_image_url=filled')
      .replace(/"TODO"/g, '"filled"')
      .replace(/"Photo: TBD"/g, '"filled"')
      .replace(/Photo: TBD/g, 'filled');
  }
  return out.slice(0, start) + report + out.slice(end);
}

// v1.6: caption↔image reconciliation. The script can't see pixels, but it CAN read each
// image's own metadata (Unsplash alt/desc/tags, Pexels alt, Commons title/object/description)
// and flag when a caption asserts a named subject the chosen image's metadata doesn't support
// (e.g. caption says "Freixenet" but the file is titled "...Vilarnau"). Detection only — the
// rewrite stays an editorial step; this just surfaces the suspects so they don't ship mismatched.
function foldText(s) {
  return String(s || '').normalize('NFD').replace(/[̀-ͯ]/g, '')
    .toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();
}
const ENTITY_STOP = new Set(('the a an this that these those it its is are was were be of in on at to from for by with and or but ' +
  'day days one two three four five six seven you your we our most both each every here there then when where what why how ' +
  'take see walk plan book buy ride visit around after before near between along only first last widest world ' +
  'morning afternoon evening night today tomorrow yesterday note have has had will would can could').split(/\s+/));
function captionEntities(caption) {
  const toks = String(caption || '').split(/\s+/);
  const ents = new Set(); let phrase = [];
  const conn = new Set(['de', 'la', 'del', 'dels', 'les', 'el', 'i', "d'", "l'", 'da', 'do']);
  const flush = () => { if (phrase.length >= 2) ents.add(foldText(phrase.join(' '))); phrase = []; };
  for (const w of toks) {
    const bare = w.replace(/[’'`].*$/, '').replace(/[^A-Za-zÀ-ÿ\-]/g, '');   // drop possessive 's + punctuation
    const f = foldText(bare);
    const isCap = /^[A-ZÀ-Ý][A-Za-zÀ-ÿ\-]{1,}$/.test(bare);
    const isAcr = /^[A-ZÀ-Ý]{2,5}$/.test(bare);
    const strong = (isCap || isAcr) && f.length >= 3 && !ENTITY_STOP.has(f);
    const connector = conn.has(f);
    if (strong) { phrase.push(bare); ents.add(f); }
    else if (connector && phrase.length) { phrase.push(bare); }
    else { flush(); }
  }
  flush();
  return [...ents].filter(e => e && e.length >= 3);
}
// Returns {asserts:[...]} when the caption names a subject absent from the image metadata, else null.
function reconcileCaption(caption, depicts, extra) {
  const ents = captionEntities(caption);
  if (!ents.length) return null;                       // caption asserts no named subject — nothing to check
  const meta = foldText((depicts || '') + ' ' + (extra || ''));
  if (!meta || meta.length < 3) return null;           // no image metadata — can't judge, skip (don't false-flag)
  const matched = ents.some(e => meta.includes(e));
  return matched ? null : { asserts: ents };
}

async function apply(raw, selections, draftPath, keys) {
  let { fm, fmRaw, body } = splitFrontmatter(raw);
  const filled = [];
  const review = [];   // v1.6: caption↔image mismatches
  const heroSel = selections.find(s => s.id === 'hero');
  if (heroSel) {
    fmRaw = setFm(fmRaw, 'hero_image_url', heroSel.url);
    const ogSel = selections.find(s => s.id === 'og');
    fmRaw = setFm(fmRaw, 'og_image_url', (ogSel ? ogSel.url : heroSel.url));
    fmRaw = setFm(fmRaw, 'hero_image_credit', heroSel.credit);
    if (heroSel.download_location) await pingUnsplash(heroSel.download_location, keys.unsplash);
    if (heroSel.depicts) {
      const cap = fmField(fm, 'hero_image_caption'); const alt = fmField(fm, 'hero_image_alt');
      const r = reconcileCaption(cap || alt, heroSel.depicts);
      if (r) review.push({ slot: 'hero', caption: cap || alt || '', image_depicts: heroSel.depicts, asserts: r.asserts });
    }
    filled.push('hero');
  }
  let i = -1;
  body = body.replace(/<Figure\b[^>]*?>/g, (tag) => {
    i++; const sel = selections.find(s => s.id === 'figure-' + i);
    if (!sel) return tag;
    let t = tag.replace(/src\s*=\s*"TODO"/i, 'src="' + sel.url + '"')
               .replace(/credit\s*=\s*"Photo: TBD"/i, 'credit="' + sel.credit + '"');
    if (sel.download_location) pingUnsplash(sel.download_location, keys.unsplash);
    if (sel.depicts) {
      const cap = (tag.match(/caption\s*=\s*"([^"]*)"/i) || [, ''])[1];
      const alt = (tag.match(/alt\s*=\s*"([^"]*)"/i) || [, ''])[1];
      const r = reconcileCaption(cap || alt, sel.depicts);
      if (r) review.push({ slot: 'figure-' + i, caption: cap || alt || '', image_depicts: sel.depicts, asserts: r.asserts });
    }
    filled.push('figure-' + i);
    return t;
  });
  let out = fmRaw + body;
  // v1.2 #5: rewrite the polisher report's HUMAN ACTION REQUIRED block from actual post-fill state.
  let report_reconciled = false;
  if (filled.length && /POLISHER REPORT/i.test(out)) {
    const r = reconcileReport(out);
    if (r !== out) { out = r; report_reconciled = true; }
    else { // fallback if the block format was unexpected — append a note rather than silently skip
      out += '\n<!-- image-sourcer ' + new Date().toISOString().slice(0, 10) + ': filled ' + filled.length +
        ' slot(s); polisher report HUMAN ACTION REQUIRED block not matched — review manually. -->\n';
    }
  }
  // v1.6: emit a CAPTION REVIEW block for any caption the chosen image's metadata doesn't support.
  if (review.length) {
    const date = new Date().toISOString().slice(0, 10);
    let blk = '<!--\nCAPTION REVIEW (treverra-image-sourcer v1.6, ' + date + ') — ' + review.length +
      ' caption(s) may not match the chosen image. Each was compared against the image’s own metadata; ' +
      'rewrite so the caption is representative of the image actually used:\n';
    for (const r of review) {
      blk += '  - ' + r.slot + ': caption names [' + r.asserts.join(', ') + '] — not found in the image metadata\n' +
        '      image depicts: "' + String(r.image_depicts || '').slice(0, 180) + '"\n' +
        '      current caption: "' + String(r.caption || '').slice(0, 200) + '"\n';
    }
    blk += '(Heuristic on image metadata, not pixels — ignore any false positive.)\n-->\n';
    const rep = out.match(/<!--\s*\r?\nPOLISHER REPORT[\s\S]*?-->\n?/);
    if (rep) { const at = rep.index + rep[0].length; out = out.slice(0, at) + blk + out.slice(at); }
    else { out += '\n' + blk; }
  }
  fs.writeFileSync(draftPath, out);
  return { filled, report_reconciled, caption_review: review };
}

(async () => {
  const args = parseArgs(process.argv);
  const keys = loadEnv();
  if (!args.draft) { console.error('Usage: source-images.js --draft <path> [--city N] [--query "T" --slot id] | --apply <selections.json>'); process.exit(1); }
  const draftPath = path.resolve(args.draft);
  if (!fs.existsSync(draftPath)) { console.error('Draft not found: ' + draftPath); process.exit(1); }
  const raw = fs.readFileSync(draftPath, 'utf8');

  if (args.apply) {
    const selections = JSON.parse(fs.readFileSync(path.resolve(args.apply), 'utf8'));
    const res = await apply(raw, selections, draftPath, keys);
    console.log(JSON.stringify({ ok: true, draft: draftPath, ...res }, null, 2));
    return;
  }

  if (!keys.unsplash && !keys.pexels) {
    // v1.5: Wikimedia Commons is keyless, so the run can still proceed with Commons-only
    // candidates (the right mode for off-radar destinations). Stock keys just add options.
    console.error('Note: no Unsplash/Pexels keys — sourcing from Wikimedia Commons only. Pass UNSPLASH_ACCESS_KEY / PEXELS_API_KEY inline to add stock providers.');
  }
  let { city, slots } = collectSlots(raw, args);
  if (args.slot) slots = slots.filter(s => s.id === args.slot);
  for (const s of slots) {
    const cq = buildCommonsQuery(s, args);   // v1.5: subject-phrase query for Commons
    const [u, p, w] = await Promise.all([
      searchUnsplash(s.query, keys.unsplash, args.perProvider, s.type),
      searchPexels(s.query, keys.pexels, args.perProvider, s.type),
      searchCommons(cq, args.perProvider, s.type),   // v1.5: license-clear fallback for off-radar subjects
    ]);
    s.candidates = [...u, ...p, ...w].filter(c => c && (c.url || c.error)).map((c, i) => ({ idx: i, ...c }));
  }
  const sheet = args.contactSheet || path.join(path.dirname(draftPath), '_image-candidates.html');
  writeContactSheet(sheet, draftPath, slots);
  console.log(JSON.stringify({ draft: draftPath, city, slot_count: slots.length, contact_sheet: sheet, slots }, null, 2));
})();
