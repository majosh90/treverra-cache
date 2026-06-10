---
name: treverra-image-sourcer
description: Fill the empty image-URL and credit slots in a POLISHED Treverra draft using license-clear photos from Unsplash, Pexels, and Wikimedia Commons — the "wide polisher". Use when a polished draft (post-polisher output) still has hero_image_url and og_image_url set to TODO, hero_image_credit set to "Photo: TBD", or body Figure tags whose src is TODO, and Josh says "source images", "fill the image slots", "find images for the Porto draft", or similar. Interactive: presents candidates per slot; Josh picks; never publishes.
---

# treverra-image-sourcer (the "wide polisher")

Fills only the **URL + credit** slots a polished draft carries. It does **not** write alt text or captions — `post-polisher` already wrote those. Pairs with `post-polisher` (narrow) → this (wide) → admin review → `post-qa-reviewer`.

## When to use
A draft that has been through `post-polisher`, so it has frontmatter `hero_image_url: "TODO"`, `og_image_url: "TODO"`, `hero_image_credit: "Photo: TBD"` and/or body `<Figure ... src="TODO" ... credit="Photo: TBD">` tags. (Raw pre-polish `[IMAGE: ...]` markers are NOT this skill's input — run `post-polisher` first.)

## Inputs
- The polished draft path — directly, or a destination word resolved against `treverra/data/pipeline-state.json` (the `draft_path`).
- API keys: read from `UNSPLASH_ACCESS_KEY` / `PEXELS_API_KEY` env vars first, else `$IMAGE_SOURCER_ENV`, else `.env` beside the script, else `./.env`, else the canonical `/Users/jma/Documents/Claude/Treverra/skills/treverra-image-sourcer/.env` (gitignored; **not** shipped in the `.skill`). No `npm install` — Node 18+ built-in `fetch`.
  - **Cowork/sandbox runs:** the host `.env` path isn't mounted in the sandbox, so `Read` the canonical `.env` and pass the keys **inline**: `UNSPLASH_ACCESS_KEY=… PEXELS_API_KEY=… node source-images.js --draft …`.

## Flow (interactive — Josh picks)
1. **Find candidates.** Run (inline keys in Cowork):
   `node source-images.js --draft "<polished-draft-path>" [--city "<City>"]`
   It parses every still-`TODO` slot, builds a **deduped** query (city + a few strong nouns, no repeats) from the polisher's alt/caption, queries **Unsplash + Pexels + Wikimedia Commons** (landscape, license-clear), prints per-slot `candidates` JSON, and writes an **HTML contact sheet** next to the draft (`_image-candidates.html`) — open it in a normal browser to see thumbnails (the inline Cowork widget can't load the image hosts).
   - **v1.5 — Wikimedia Commons provider (keyless).** Fills the off-radar-subject gap Unsplash/Pexels miss: specific heritage sites, museums, regional food, named monuments (e.g. Temple Romà de Vic, Codorníu's Modernista cellars, the Santa Maria de Ripoll portalada). Commons matches on **subject/place names with accents intact**, so it uses its own query — the leading proper-noun phrase of the slot's alt (`buildCommonsQuery`), plus `filetype:bitmap` to exclude book/PDF scans — rather than the stock keyword bag (which is ASCII-only and mangles Catalan). Every Commons candidate carries its **license** (CC-BY / CC-BY-SA / CC0 / PD) and author, captured into `credit` as `"{author} / Wikimedia Commons ({license})"`. Commons works with **no API keys**, so a keyless run sources from Commons alone — the right mode for off-radar destinations.
2. **Present + pick.** Show Josh the contact sheet / candidate list (provider · photographer · thumb · **depicts** = the image's own description) and let him **choose one per slot**. The `depicts` line makes subject mismatches visible at pick time. To re-query a single slot with better terms: `--query "<terms>" --slot <id>`. Collect picks into a selections array: `[{ "id": "hero", "url": "...", "credit": "...", "download_location": "...", "depicts": "..." }, { "id": "figure-0", ... }]`. **Include each pick's `depicts`** (copy it from the candidate JSON) — it drives the v1.6 caption reconciliation. `og` defaults to hero unless he wants a separate `{ "id": "og", ... }`.
3. **Apply.** Write selections to a temp file and run:
   `node source-images.js --draft "<polished-draft-path>" --apply selections.json`
   It writes the chosen `url` + `credit` in place (hero + og + each figure), pings Unsplash's `download_location` per their terms, returns a `filled` manifest, and **reconciles the polisher report**: it rewrites the report's `HUMAN ACTION REQUIRED` block from the draft's actual post-fill state (remaining slots counted from comment-stripped content, so the report's own text doesn't self-count). When every slot is filled it also neutralizes the residual `TODO` / `Photo: TBD` tokens inside the report — so `post-qa-reviewer`'s placeholder check passes cleanly with no manual edit.
   - **v1.6 — caption↔image reconciliation.** Because `post-polisher` writes captions from the dossier's *assumed* depiction before the real image is chosen, a picked image can drift from its caption. At apply, the script compares each filled slot's caption against the chosen image's own metadata (`depicts`) and, when the caption **names a subject the image's metadata doesn't support** (e.g. caption says "Freixenet" but the file is titled "…Vilarnau"), it flags the slot: a `caption_review` array in the apply output **and** a `CAPTION REVIEW` comment block in the draft (slot · asserted names not found · what the image depicts · current caption). Detection only — Claude/admin rewrites the flagged captions to match the real image (matching pixels + house voice needs eyes). Sparse/empty image metadata is skipped, not false-flagged. Requires `depicts` on the selections (see step 2).
4. **Report + hand off.** Summarize what was filled. The draft still goes through admin review + `post-qa-reviewer` before import. QA/publish stays the human gate.

## Known constraints (from first live run, 2026-06-01)
- Sandbox can't reach the host `.env` → pass keys inline (see Inputs).
- Thumbnails render in the standalone contact sheet, not the inline Cowork widget (host allowlist).
- A bad Pexels key now surfaces as an auth error rather than silent "no results".

## Hard guards
- Providers: **Unsplash + Pexels + Wikimedia Commons only.** All license-clear; attribution always captured into `credit`; Unsplash download endpoint pinged on use. **Commons licensing:** images are CC-BY / CC-BY-SA / CC0 / public-domain — keep them **unmodified**, display the captured author + license (the `credit` field carries both), and treat CC-BY-SA's share-alike as an attribution-and-license-notice obligation (displaying a photo in a post is not a derivative of the photo). Do not pull from the open web / Google Images / arbitrary sites — "we're not selling anything" does not make all-rights-reserved images usable.
- **Path-confined** to the draft passed in (a file under the Treverra `outputs/` dir). Never writes anywhere else; never writes any `inputs/`.
- **Never publishes, never touches prod.** Only fills draft slots. The post still passes QA + a manual import gate.
- Touches only `src`/`url` and `credit` (+ `og_image_url`). Leaves alt, caption, width, and all prose unchanged.

## Notes
- If a slot returns no usable candidates, leave it `TODO` and flag it for manual sourcing rather than guessing. For off-radar satellites, **Commons is usually the slot that delivers** when stock sites return generics — but a niche interior (a specific forge/museum hall) can still come up empty; drop the figure rather than run a mismatched image, and fix the figure's caption if you repurpose a representative shot.
- Rate limits: Unsplash demo tier is ~50 req/hr — fine for a single draft; batch large jobs. Commons (MediaWiki Action API) is generous but send a descriptive `User-Agent` (the script does).
- **v1.5 (2026-06-09):** added the Wikimedia Commons provider — see Flow step 1. Validated against the Barcelona satellite set (Vic, Sant Sadurní, Ripoll), where Unsplash/Pexels returned only off-subject generics and Commons had the exact heritage subjects, license-clear.
- **v1.6 (2026-06-09):** caption↔image reconciliation — `depicts` captured per candidate (shown in the contact sheet) and a `CAPTION REVIEW` flag at apply when a caption names a subject the chosen image's metadata doesn't support. Motivated by past posts whose captions didn't match the image; caught (and we hand-fixed) two such cases on the Barcelona set before the check existed.
