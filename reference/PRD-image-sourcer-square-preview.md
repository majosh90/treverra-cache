# PRD — treverra-image-sourcer: square contact-sheet previews

**Status:** SUPERSEDED BY v1.4 ADDENDUM (below) 2026-06-07 — the all-slots-square premise was wrong; site repo verification (plan step 4) overturned it. v1.4 BUILT + packaged; pending Josh reinstall. **Do not install the v1.3 package.**
**Date:** 2026-06-07
**Owner:** Josh (admin) / Claude (build)
**Skill:** `skills/treverra-image-sourcer/` (`source-images.js`, `writeContactSheet`)

## Problem

The contact sheet renders every candidate thumbnail at **240×150 (16:10, `object-fit:cover`)** — `source-images.js:166`. The live site renders **all post image slots (hero and body Figures) as squares** (Josh, 2026-06-07). So Josh picks images from a preview whose crop doesn't match what readers see: a shot that looks great wide can lose its subject in the square crop (edges chopped left/right), and vice versa. Three destinations have now been picked through the mismatched preview.

## Success criteria

1. Contact-sheet thumbnails render **1:1 square** for every slot (hero, og, body figures).
2. The square shown approximates the site's actual crop — i.e. a center cover-crop of the **original** image, not of an already-cropped provider thumbnail.
3. No change to candidate search, JSON output, `--apply` behavior, or any other skill function.
4. Future single-slot re-runs and merged "full" sheets inherit the square preview automatically (same generator).

## Scope

**In:** the HTML/CSS emitted by `writeContactSheet`; the thumbnail URL chosen per provider.
**Out (existing backlog, separate fixes):** fixed `_image-candidates.html` filename collision; auto-query mangling ("roport"); single-slot re-run clobbering the full sheet; Pexels dummy-key 200s.

## Design

Two small changes in `source-images.js`:

1. **CSS:** `.c img{width:100%;height:150px;…}` → `.c img{width:100%;aspect-ratio:1/1;object-fit:cover;…}` (renders 240×240 in the existing 240px card).
2. **Thumb URLs (crop fidelity):**
   - *Unsplash* `urls.thumb` is a resize of the full image (aspect preserved) — CSS cover-crop of it ≈ the site's crop. **No change**, or optionally append `&fit=crop&w=240&h=240` for a server-exact square.
   - *Pexels* `src.tiny` is **pre-cropped to 280×200** — CSS-squaring it double-crops. Switch to a square server crop by rewriting the URL params (`?auto=compress&cs=tinysrgb&fit=crop&w=240&h=240`) or use `src.medium` (aspect-preserved, h=350) and let CSS crop.

Optional nicety (cheap, decide at build): a small "shown as the post renders: 1:1 center crop" note in the sheet header.

## Assumptions & open questions

- **ASSUMED: the site crops center (CSS `object-fit:cover` style).** Unverified — the frontend isn't in this folder. If the site crops top-anchored or uses focal points, the preview will still be wrong in the same way. **Verify once against a live post** (e.g. the published Porto post or a dev draft) before calling this done.
- Hero **and** og are square per Josh. Note: og images are consumed by social platforms at ~1.91:1 regardless of site rendering — out of scope here, but if og cards ever look badly cropped on social, that's a site-side issue, not a sourcer issue.

## Plan

1. Snapshot `skills/treverra-image-sourcer/` → `skills/_archive/treverra-image-sourcer-2026-06-07-v1-pre-square-preview/` (version-first rule).
2. Apply the two edits to `source-images.js`.
3. **Verify offline:** regenerate a sheet from an existing candidates JSON (`outputs/Brussels/` has three) and eyeball that squares render and Pexels crops aren't double-cropped.
4. **Verify against the site:** compare one filled slot's square preview vs. the same image on a dev-rendered post; confirm the crop matches (the center-crop assumption).
5. Repackage to `skills/_packages/`; Josh reinstalls; next image-sourcing run confirms live.

Effort: ~30 min build + verification. Fully reversible (archived snapshot).

---

## ADDENDUM — v1.4 (2026-06-07): site repo ground truth overturns the square premise

Plan step 4 executed against the site clone (`Treverra/site/`). **The site does not render post images square:**

| Surface | Code | Rendering |
|---|---|---|
| Body figures | `src/components/markdown/Figure.tsx:67` | `w-full h-auto` — **no crop**, natural aspect |
| Post hero | `src/pages/blog/BlogPost.tsx:80` | `w-full max-h-96 object-cover`, full-bleed — **viewport-dependent center crop** (desktop ~ultra-wide letterbox, mobile ~square) |
| Blog list card | `src/components/blog/BlogPostCard.tsx` | `AspectRatio 16/9 object-cover` |
| Admin edit form | `src/components/admin/post-edit/ImageUrlPreview.tsx:35` | `h-20 w-20 object-cover` — **80×80 square; the source of the original premise** |

**v1.4 design (Josh signed off, 16:9-single for hero):** hero candidates preview as a 16:9 server center crop (480×270, both providers) with a header note that desktop letterboxes wider and mobile is near-square — keep subjects centered; body figure candidates preview **uncropped** at natural aspect (Unsplash `urls.thumb`, Pexels `src.medium` — both aspect-preserving). Slot type flows search → thumb URL → per-row CSS. Search/`--apply`/JSON unchanged.

**Verified live:** hero thumbs 480×270 exact; figure thumbs aspect-preserved; sheet rows classed `hero`/`figure` with matching CSS. Snapshots: v1.2→`_archive/...-v1-pre-square-preview/`, v1.3→`_archive/...-v2-square-preview/`. Package: `_packages/treverra-image-sourcer-v1.4-site-true-previews.skill` (v1.3 package retained for the record — do not install; reproducible from `_archive`).

**Carried learning:** the admin form's 80×80 thumbnail misrepresents both real crops. Optional site-side follow-up (out of scope): make `ImageUrlPreview` 16:9 to match the dominant rendering.
