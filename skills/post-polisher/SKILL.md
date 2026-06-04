---
name: post-polisher
description: Resolve image markers in a Treverra blog post draft. The hero marker, which lives in frontmatter as `hero_image_marker:`, is resolved into frontmatter `hero_image_url`, `og_image_url`, `hero_image_alt`, `hero_image_caption`, `hero_image_credit` slots. Body inline `[IMAGE: ...]` markers (section-break, per-item) are replaced with paired Figure shortcode tags (paired opening and closing form), filling alt, caption, credit, width, and source attributes. Use this skill whenever the user has a draft from `post-drafter` and wants to convert image markers before QA — whether they say "polish the Porto draft," "fill in the image markers," "convert markers to figures," "run polisher on this draft," or anything similar. The skill consumes the draft and dossier, and produces a polished draft that the admin reviewer fills with real image URLs and credits before passing to `post-qa-reviewer`.
---

# Post Polisher (v1.2)

## What this skill does

This skill takes a Treverra blog post draft from `post-drafter` v1.2 and resolves all of its image markers:

- The **frontmatter hero marker** (`hero_image_marker:` and `og_image_marker:`) is resolved into frontmatter `hero_image_url`, `og_image_url`, `hero_image_alt`, `hero_image_caption`, `hero_image_credit` slots. The two marker fields are removed from the output frontmatter.
- Every **body inline `[IMAGE: section-break Day N — ...]` or `[IMAGE: item N — ...]` marker** is replaced with a paired `<Figure></Figure>` Markdown shortcode tag whose attributes are populated from the marker contents and the destination research dossier.

The output is a polished draft, ready for the admin reviewer to:
1. Paste a real image URL into frontmatter `hero_image_url` (replacing `"TODO"`)
2. Paste a real image URL into frontmatter `og_image_url` (replacing `"TODO"`; usually the same as hero unless the OG is being differentiated)
3. Replace frontmatter `hero_image_credit="Photo: TBD"` with the actual photographer / source
4. Paste a real image URL into each body `src="TODO"`
5. Replace each body `credit="Photo: TBD"` with the actual photographer / source
6. Pass the polished draft to `post-qa-reviewer` for the final audit before publish

This is the "narrow polisher" — it does the editorial labor (caption writing, alt-text generation, width assignment, credit format) but does NOT source URLs. URL sourcing is a future "wide polisher" SKILL that will integrate with Unsplash/Pexels APIs. The shortcode shape and frontmatter slots are stable, so narrow polisher's output is forward-compatible.


## What this skill does NOT do

- It does NOT fetch or source image URLs. Frontmatter `hero_image_url` / `og_image_url` and every body `<Figure>` it emits carry `"TODO"` placeholders. The admin reviewer pastes URLs manually.
- It does NOT modify any prose outside marker swaps. Headings, body paragraphs, FlightCTA tags, and all non-image frontmatter fields pass through unchanged. Drafter v1.2 writes drafter metadata to a sidecar file, not in the draft itself; polisher does not touch the sidecar.
- It does NOT add new `<Figure>` tags where the drafter didn't emit a body marker. The body marker count and body figure count must match exactly. The hero is the only exception: it moves from frontmatter `hero_image_marker:` to frontmatter URL slots, not from a body marker to a body figure.
- It does NOT remove body markers without replacing them. Every body `[IMAGE: ...]` becomes a `<Figure></Figure>`.
- It does NOT emit a body hero `<Figure>`. The hero is in frontmatter only. If polisher ever sees a body `[IMAGE: hero — ...]` marker (which drafter v1.2 should not emit), polisher flags it as malformed in the report and does NOT silently relocate it to frontmatter — the upstream drafter needs the fix.
- It does NOT modify the dossier or brief. Both are read-only inputs.
- It does NOT run QA on its output. That's `post-qa-reviewer`'s job.
- It does NOT invent facts. Captions and alt text are derived from the marker depiction and dossier §9 — never from outside knowledge.
- It does NOT call image source APIs (Unsplash, Pexels, etc.). That's wide-polisher's job in a future phase.

## Inputs the skill expects

The user invokes this skill with:

1. **Path to the draft** — the markdown file produced by `post-drafter`, typically named `{slug}_draft.md` and located in the dossier directory.
2. **Path to the dossier** — the same destination research dossier the drafter consumed. Required because polisher reads §9 (Image direction notes) for captioning guidance and required/recommended image lists.

If either path is missing, ask once. If only the draft path is provided, look in the draft's parent directory for a `*dossier*.md` file and confirm with the user before proceeding.

The draft tells polisher *where* to put figures and *what* they should depict. The dossier tells polisher *how* to write the captions and *which* depictions matter most.

## Required reading before writing

Before producing output, read in this order:

1. **The draft** — fully. Two passes:
   - **Frontmatter pass.** Parse the YAML frontmatter block at the top of the file. Identify `hero_image_marker:` and `og_image_marker:` — both are depiction strings (or `og_image_marker: same-as-hero` for the default case). Note the other frontmatter fields too (slug, title, post_type, etc.) — these pass through unchanged.
   - **Body pass.** Identify every body inline `[IMAGE: ...]` marker. Markers can span multiple lines if the drafter wrapped a long depiction. The opening `[IMAGE:` and closing `]` are the boundaries; anything between is the marker contents. Drafter v1.2 only emits `section-break Day N` or `item N` descriptors in body markers — never `hero`. If a body `hero` marker is seen, flag it as malformed (drafter v1.2 contract violation) and do NOT process it as if it belonged in body.

2. **The dossier's §9 (Image direction notes)** — fully. Extract:
   - The captioning notes subsection (if present) — house style guidance for caption voice
   - The "Required images" numbered list — these are the highest-priority anchors for caption matching (item #1 is typically the hero anchor)
   - The "Recommended images" numbered list — secondary anchors
   - The "Avoid" list — constraints that should NOT appear in any caption or alt text

3. **The rest of the dossier** — skim for any place names, neighborhood names, or location specifics that might match marker depictions. Captions benefit from location specificity per the house style.

If the dossier has no §9 section or the section is empty, polisher uses default editorial rules (see "Caption generation rules" below) and flags every figure (frontmatter hero included) in the report as "no §9 anchor."

## Marker parsing

Polisher v1.2 handles **two marker sources**:

### Source 1: Frontmatter hero marker (mandatory for destination posts; optional for treverra-promote)

The drafter writes the hero depiction as a YAML string in frontmatter:

```yaml
hero_image_marker: "{depiction string}"
og_image_marker: same-as-hero       # OR a separate depiction string
```

The depiction string is the same shape as a body marker's depiction (subject, framing, lighting, sourcing notes). There is no `[IMAGE: ...]` wrapper here — it's a YAML scalar value.

If `hero_image_marker` is empty, missing, or whitespace-only and the post type requires a hero (`gateway-primer-itinerary`, `gateway-primer-listicle`, `satellite-day-card`, `satellite-weekend-card`), flag it as a hard polisher failure and stop. If the post type is `treverra-promote` and `hero_image_marker` is empty, polisher emits no hero URL slots and flags it as `info` in the report.

`og_image_marker: same-as-hero` (literal string) is the default and most common case. Polisher resolves it by reusing the hero's resolved URL/alt/caption for og. If `og_image_marker` is a separate depiction string, polisher generates a separate alt+caption for og, but the OG image still gets `src="TODO"` for the admin to paste.

### Source 2: Body inline markers

A body marker has the form:

```
[IMAGE: {descriptor} — {depiction}]
```

Where:
- **`descriptor`** is the structural label: `section-break Day N`, `item N`, or any free-form label. Drafter v1.2 must NOT emit a `hero` descriptor in body — that lives in frontmatter. If polisher sees a body `[IMAGE: hero — ...]` marker, it flags it as malformed and stops (drafter v1.2 contract violation).
- **`—`** is an em-dash (Unicode `U+2014`). Hyphen-minus or en-dash variants are tolerated but should be normalized.
- **`depiction`** is the editorial description of what the image shows; can include sourcing notes (e.g., "Source: stock library", "NO AI-generated images").

Parse each body marker into `{descriptor, depiction}`. If a body marker is malformed (missing em-dash, missing closing bracket, empty descriptor or depiction), flag it in the polisher report and emit a `<Figure>` with `width="normal"`, `alt="TODO — malformed marker"`, `caption=""`, and `<!-- POLISHER: malformed marker, manual review required -->` as an HTML comment adjacent to the figure. Do not attempt to fix the marker source.

## Width assignment

Width assignment applies to body figures only. Frontmatter hero is not a `<Figure>` and has no width attribute — it's a set of frontmatter fields (`hero_image_url`, `hero_image_alt`, `hero_image_caption`, `hero_image_credit`). The blog template renders it as the banner image; width is implicit in the template's layout, not a polisher concern.

For body figures:

- All body markers (`section-break Day N`, `item N`, or any non-hero descriptor) → `width="normal"`

Rationale: section breaks, list items, and incidental images stay at prose width. The hero — which would have gotten `width="wide"` in v1.1 — is no longer a body figure as of v1.2; it lives in frontmatter and the template handles its presentation.

If a non-standard descriptor appears (rare but possible — e.g., drafter emits `[IMAGE: pull-quote — ...]`), default to `width="normal"` and flag in the report. Reviewers can manually flip a section-break figure to `width="wide"` post-polisher if a particular shot genuinely earns the desktop spillover.

## Alt text generation

Alt text is for screen readers and SEO, not editorial voice. The same rules apply to both the frontmatter hero alt (`hero_image_alt:`) and body figure `alt=` attributes:

- **Factual** — describes what is visible in the image
- **Brief** — 8–16 words target, 20 words maximum
- **Subject-first** — leads with the primary subject, not the mood or framing
- **No editorial voice** — avoid words like "stunning," "defining," "iconic," "must-see"
- **No location-specific filler** — "in Porto, Portugal" is implied by the post; only include location if it disambiguates (e.g., "Vila Nova de Gaia" vs. "Porto" when the depiction is specifically across the river)

**Generation procedure:** Extract the factual subject from the marker depiction (frontmatter `hero_image_marker:` value, or body marker depiction). Strip framing/mood/lighting cues. Strip sourcing notes. Strip "Source: ..." and "NO AI-generated images" suffixes. The result is the alt text.

**Example (frontmatter hero):**

Frontmatter input:
```yaml
hero_image_marker: "wide-frame sunset shot of Porto's Ribeira waterfront from the upper deck of the Dom Luís I Bridge; colored houses cascading to the Douro, port lodges of Vila Nova de Gaia visible across the river; warm golden-hour tones, authentic (not over-saturated). Source: stock library or commissioned. NO AI-generated images."
```

Frontmatter output:
```yaml
hero_image_alt: "Porto's Ribeira waterfront viewed from the upper deck of the Dom Luís I Bridge"
```

**Example (body section-break):**

Body marker:
```
[IMAGE: section-break Day 1 — São Bento station azulejo wall, close enough to read the figures, wide enough to show the scale]
```

Body figure alt attribute: `alt="São Bento station azulejo wall, Porto"`

**Missing alt fallback:** If the depiction is so abstract that no factual alt can be generated (rare — typically only happens for malformed markers), emit `alt="TODO — needs alt text"` (or in frontmatter, `hero_image_alt: "TODO — needs alt text"`) and flag in the report.

## Caption generation

Captions follow the dossier's §9 captioning notes when present. The Treverra default house style (used when §9 has no captioning notes) is:

- **One sentence**
- **Location-specific** — name the place, neighborhood, or landmark explicitly
- **Additive** — say something the image alone doesn't show (context, traveler angle, time-of-day suggestion)
- **Not flowery** — avoid "stunning," "breathtaking," "iconic," "must-visit"
- **Target 10–20 words**

Captions are generated for the frontmatter hero (output to `hero_image_caption:`) and for each body figure (output to `caption=` attribute). Same rules, same procedure.

**Generation procedure:**

1. **Try to match the marker to a dossier §9 entry.** Match by keywords: place names, neighborhoods, landmarks, subject (food/architecture/transit/landscape). For the frontmatter hero marker, dossier §9 #1 (the "Required hero") is the highest-priority match anchor. If §9 #N has editorial framing that matches the marker depiction, lift the editorial framing as the basis for the caption.

2. **If a §9 match is found,** prefer wording that:
   - Names the location precisely (per §9 typically does)
   - Adds the traveler angle if §9 surfaces one (e.g., "walk the lower deck on the way over" → caption can hint at the lower-deck angle)
   - Stays within 20 words

3. **If no §9 match is found,** generate caption from the marker depiction alone. Strip framing/lighting, keep the subject, add location specificity if it's recoverable from the depiction.

4. **Always apply the dossier's §9 captioning notes** if present. The Porto dossier's captioning notes specify: "brief, descriptive, with location specificity ... Captions should add context, not restate what's visible." Polisher must honor this.

**Example (frontmatter hero with §9 match):**

Frontmatter input depiction: "wide-frame sunset shot of Porto's Ribeira waterfront from the upper deck of the Dom Luís I Bridge..."

Dossier §9 entry #1: "*The Ribeira-from-the-Dom-Luís-upper-deck shot.* This is the defining Porto image. Sunset framing, colored houses, port lodges across the river, ideally with a rabelo boat in frame. Hero image candidate."

Frontmatter output:
```yaml
hero_image_caption: "Sunset over Porto's Ribeira from the upper deck of the Dom Luís I Bridge — the defining shot."
```

**Example (body figure, no §9 match):**

Body marker depiction: "interior of a small Cedofeita pastry shop, mid-morning, mostly empty"

Body figure caption attribute: `caption="A quiet Cedofeita pastry shop in the lull between breakfast and the lunch rush."`

## Credit field

Always emit `credit="Photo: TBD"` for every body figure, and `hero_image_credit: "Photo: TBD"` for the frontmatter hero. These are literal placeholders. The admin reviewer replaces them with the actual photographer / source attribution when the image URL is pasted.

Rationale: the human knows the photographer because the human picked the photo. Polisher has no information to infer it from at v1.

(Future wide-polisher will know the photographer because it called the Unsplash/Pexels API and will emit a populated credit.)

## Source field

Always emit `source=""` (empty string) for every body figure. The shortcode renderer accepts this attribute, parses it, and discards it from the DOM — it is a forward-compatibility slot for future wide-polisher to populate with `source="unsplash:photoId"` references. The frontmatter hero does NOT carry a `source` slot in v1.2 — wide-polisher will add `hero_image_source:` to the frontmatter when it ships, if needed.

## src field (body) / hero_image_url + og_image_url (frontmatter)

For body figures: always emit `src="TODO"` on every `<Figure>`. The renderer treats `src="TODO"` as the placeholder trigger and renders a dashed-border "Image pending" block.

For the frontmatter hero: always emit `hero_image_url: "TODO"` and `og_image_url: "TODO"`. The import script (`import-post.js`) accepts `"TODO"` as a placeholder during draft import, but QA-reviewer's check 4.10 in `pipeline_stage="publish-ready"` mode will fail the draft if `"TODO"` remains. The admin replaces both with real URLs before passing to QA-reviewer.

When `og_image_marker: same-as-hero` is in the input frontmatter, polisher writes `og_image_url: "TODO"` (same placeholder shape as hero) and leaves a polisher-report note that the admin should paste the same URL into both fields (or override the OG with a different URL if desired).

## Output format

The output is the **full draft markdown**, with:

1. **Frontmatter rewritten:**
   - `hero_image_marker:` is removed; `og_image_marker:` is removed.
   - `hero_image_url: "TODO"`, `og_image_url: "TODO"`, `hero_image_alt: "{generated}"`, `hero_image_caption: "{generated}"`, `hero_image_credit: "Photo: TBD"` are added.
   - All other frontmatter fields (slug, title, meta_description, post_type, sub_shape, length_floor, destinations, tags, faqs) pass through unchanged.
2. **HTML-comment polisher report inserted above the body** (immediately after the closing `---` of the frontmatter block, before the first body paragraph).
3. **Every body `[IMAGE: ...]` marker replaced** with a populated `<Figure></Figure>` tag at the same line position as the original marker.
4. **All other body content unchanged** — body prose, FlightCTA tags pass through verbatim. There is no body H1, no body FAQ section, and no drafter metadata footer in the v1.2 input draft, so polisher does not need to handle them. (If polisher sees any of those legacy elements in a v1.1-shaped input, it flags them in the report but passes them through unchanged — fixing legacy input is drafter's job, not polisher's.)

Save to: `{dossier_directory}/{slug}_draft_polished.md`

### Polisher report format

The report is a single HTML comment block. It renders as nothing in the published post but is the first thing a human reviewer sees when scanning the file.

```markdown
<!--
POLISHER REPORT — {timestamp ISO 8601}
Draft: {draft filename}
Dossier: {dossier filename}
Post type: {post type from frontmatter or "unknown"}

HERO (frontmatter):
  hero_image_marker resolved → hero_image_url=TODO, og_image_url=TODO
  hero_image_alt: "{generated alt}"
  hero_image_caption: "{generated caption}"
  §9 anchor: {matched §9 entry number, or "no §9 match"}

BODY MARKERS PROCESSED: {N}
  {N} → width="normal" (section-break / item / other)

§9 ANCHORING (body markers):
  {M1} body markers matched to dossier §9 entries (caption framing lifted)
  {M2} body markers had no §9 match (caption generated from depiction alone)
  {M3} body markers flagged for ambiguous §9 match (multiple candidates)

MALFORMED MARKERS: {K} (0 = clean)
  {if K>0: list with line numbers and reasons. Includes a body `[IMAGE: hero — ...]` marker if drafter v1.2 mistakenly emitted one — that's a hard fail.}

HUMAN ACTION REQUIRED:
  2 frontmatter slots — hero_image_url="TODO" and og_image_url="TODO" (paste image URLs; same URL if og inherits hero, different if differentiating)
  1 frontmatter slot — hero_image_credit="Photo: TBD" (replace with photographer / source)
  {N} body src="TODO" slots — paste image URLs
  {N} body credit="Photo: TBD" slots — replace with photographer / source
  {K} figures flagged for manual caption review (if any)

§9 AVOID CONSTRAINTS:
  {list bullets from dossier §9 "Avoid" section, as a reviewer reminder}
-->
```

The report's `BODY MARKERS PROCESSED` count must equal the count of `<Figure>` tags in the output body, and the `HUMAN ACTION REQUIRED` body slot counts must match. The frontmatter hero counts are 1-1-1-1 by design (one URL slot, one OG URL slot, one credit slot, one alt-caption pair) for any post type that has a hero. If counts don't reconcile, polisher has a bug — stop and surface the discrepancy rather than emitting inconsistent output.

## Hard rules (must enforce at output time)

Before returning the polished draft, polisher must run these checks programmatically:

1. **No `[IMAGE:` substring remains in the body.** Polisher's job is to replace every body marker; if any survives, polisher failed. (Frontmatter `hero_image_marker:` and `og_image_marker:` are also gone from the output frontmatter — these have been replaced by the resolved URL/alt/caption slots.)
2. **Frontmatter `hero_image_marker:` and `og_image_marker:` are NOT present in the output frontmatter.** If either survives, polisher failed.
3. **Frontmatter contains all hero URL slots** when the input frontmatter had `hero_image_marker:`: `hero_image_url`, `og_image_url`, `hero_image_alt`, `hero_image_caption`, `hero_image_credit`. Missing any one is a hard fail.
4. **`hero_image_url` and `og_image_url` are exactly `"TODO"`.** Polisher never emits a real URL.
5. **`hero_image_credit` is exactly `"Photo: TBD"`.**
6. **Every body `<Figure>` is paired with a `</Figure>`.** Self-closing `<Figure />` will silently break rehype-raw — polisher must never emit it. Count of `<Figure ` (with trailing space, opening tag) must equal count of `</Figure>`.
7. **Every body `<Figure>` has all required attributes:** `src`, `alt`, `caption`, `credit`, `source`, `width`. Missing any one is a hard fail.
8. **`width` is exactly `"normal"` for every body figure.** v1.2 emits no `width="wide"` body figures — the hero (the only thing that earned wide treatment in v1.1) is now in frontmatter. If a body figure somehow ends up with `width="wide"`, it's a polisher bug.
9. **`src` is exactly `"TODO"` for every body figure.** Polisher never emits a real URL.
10. **`credit` is exactly `"Photo: TBD"` for every body figure.** No exceptions in v1.
11. **No content outside marker positions has been modified.** Run a diff-line-count check: every non-marker, non-frontmatter line in the input draft must appear identically in the output draft (modulo the inserted polisher-report HTML comment).
12. **Avoid-list constraint check:** for each generated caption (frontmatter hero caption AND every body figure caption), verify no caption contains terms from the dossier §9 "Avoid" list (e.g., "Livraria Lello" if the avoid list flags it). If a caption violates, regenerate; flag if regeneration also violates.

If any hard rule fails, polisher does NOT silently emit broken output. It stops and surfaces the failure in the response, including which marker triggered the failure.

## Determinism

Given the same draft + dossier, polisher should produce stably comparable output across runs. Minor wording differences in captions are acceptable (LLM nondeterminism), but:

- Width assignments must be identical run-to-run
- Marker count and figure count must be identical
- §9 match assignments should be stable (same marker → same §9 entry across runs)

This matters because the human reviewer may re-run polisher (e.g., after a dossier §9 edit) and shouldn't see unrelated caption churn.

## Example

### Input draft (excerpt — drafter v1.2 output)

```markdown
---
slug: 3-days-porto-portugal-starter
title: "3 days in Porto: a perfect Portugal starter"
meta_description: "Porto is one of the cheapest ways into Portugal from North America..."
post_type: gateway-primer-itinerary
sub_shape: standard
length_floor: 1800
destinations:
  - OPO
  - LIS
tags: [Portugal, Porto, gateway, itinerary]
faqs:
  - question: "Is 3 days enough for Porto?"
    answer: "Three days in Porto is enough to ..."
  # ... 4–6 entries
hero_image_marker: "wide-frame sunset shot of Porto's Ribeira waterfront from the upper deck of the Dom Luís I Bridge; colored houses cascading to the Douro, port lodges of Vila Nova de Gaia visible across the river; warm golden-hour tones, authentic (not over-saturated). Source: stock library or commissioned. NO AI-generated images."
og_image_marker: same-as-hero
---

Porto sits where the Douro meets the Atlantic, a city of azulejo-tiled houses cascading down to the river...

## Day 1 — Arrival and Ribeira

[IMAGE: section-break Day 1 — a São Bento station azulejo wall, close enough to read the figures, wide enough to show the scale]

Land at OPO around midday...
```

### Output draft (excerpt — polisher v1.2 output)

```markdown
---
slug: 3-days-porto-portugal-starter
title: "3 days in Porto: a perfect Portugal starter"
meta_description: "Porto is one of the cheapest ways into Portugal from North America..."
post_type: gateway-primer-itinerary
sub_shape: standard
length_floor: 1800
destinations:
  - OPO
  - LIS
tags: [Portugal, Porto, gateway, itinerary]
faqs:
  - question: "Is 3 days enough for Porto?"
    answer: "Three days in Porto is enough to ..."
  # ... 4–6 entries
hero_image_url: "TODO"
og_image_url: "TODO"
hero_image_alt: "Porto's Ribeira waterfront viewed from the upper deck of the Dom Luís I Bridge"
hero_image_caption: "Sunset over Porto's Ribeira from the upper deck of the Dom Luís I Bridge — the defining shot."
hero_image_credit: "Photo: TBD"
---

<!--
POLISHER REPORT — 2026-05-13T14:30:00Z
Draft: 3-days-porto-portugal-starter_draft.md
Dossier: porto_research_dossier.md
Post type: gateway-primer-itinerary

HERO (frontmatter):
  hero_image_marker resolved → hero_image_url=TODO, og_image_url=TODO
  hero_image_alt: "Porto's Ribeira waterfront viewed from the upper deck of the Dom Luís I Bridge"
  hero_image_caption: "Sunset over Porto's Ribeira from the upper deck of the Dom Luís I Bridge — the defining shot."
  §9 anchor: matched to §9 #1 (Ribeira-from-the-Dom-Luís-upper-deck shot)

BODY MARKERS PROCESSED: 3
  3 → width="normal" (section breaks: Day 1, Day 2, Day 3)

§9 ANCHORING (body markers):
  3 body markers matched to dossier §9 entries (caption framing lifted)
  0 body markers had no §9 match
  0 body markers flagged for ambiguous §9 match

MALFORMED MARKERS: 0

HUMAN ACTION REQUIRED:
  2 frontmatter slots — hero_image_url="TODO" and og_image_url="TODO" (paste image URL; same URL for both if og inherits hero)
  1 frontmatter slot — hero_image_credit="Photo: TBD" (replace with photographer / source)
  3 body src="TODO" slots — paste image URLs
  3 body credit="Photo: TBD" slots — replace with photographer / source

§9 AVOID CONSTRAINTS (reviewer reminder):
  - No Livraria Lello interior shots
  - No generic "European city" stock shots
  - No tour group photos
  - No crowded daytime Clérigos Tower shots
  - No identifiable individuals without a clear license
-->

Porto sits where the Douro meets the Atlantic, a city of azulejo-tiled houses cascading down to the river...

## Day 1 — Arrival and Ribeira

<Figure
  src="TODO"
  alt="São Bento station azulejo wall, Porto"
  caption="São Bento station's blue-and-white azulejos — Porto's most photographed interior."
  credit="Photo: TBD"
  source=""
  width="normal"
></Figure>

Land at OPO around midday...
```

Note that the body no longer contains a `# H1` (title is rendered from frontmatter), no body hero figure (hero is in frontmatter), and no body `## FAQ` section (FAQs are in frontmatter `faqs:`).

## Failure modes and recovery

- **Draft has no body markers and no frontmatter hero marker.** Polisher emits a report noting "BODY MARKERS PROCESSED: 0" and "HERO: no frontmatter marker" and returns the draft unchanged (plus the report comment). This is acceptable only for some `treverra-promote` definitional variants. For `gateway-primer-itinerary`, `gateway-primer-listicle`, `satellite-day-card`, and `satellite-weekend-card` posts, the absence of a frontmatter hero marker is a hard failure — polisher flags it as `MALFORMED` and stops.

- **Frontmatter has `hero_image_marker` but body also has `[IMAGE: hero — ...]`.** Drafter v1.2 contract violation. Flag the body marker as malformed, do NOT relocate it, and surface the conflict in the report for human resolution. The fix is upstream in drafter, not in polisher.

- **Dossier path missing.** Ask once, then proceed without dossier if user confirms. Without dossier, polisher generates captions from depictions alone and flags every figure (frontmatter hero and body) as "no §9 anchor" in the report.

- **Dossier present but no §9 section.** Same handling as missing dossier — generate from depictions, flag in report.

- **Marker depiction matches §9 "Avoid" list.** This should never happen if drafter is well-behaved (drafter reads the avoid list too), but if it does: flag the marker in the report with `MALFORMED MARKERS: 1 (avoid-list collision at line N)`. For body figures: emit `alt="TODO — manual review"` and `caption=""`. For the frontmatter hero: emit `hero_image_alt: "TODO — manual review"` and `hero_image_caption: ""`. Do not regenerate; surface the conflict for human resolution.

- **Frontmatter YAML doesn't parse.** Polisher stops, surfaces the parse error, does NOT emit any output. The user re-runs after fixing the frontmatter in drafter's output.

- **Hard rule check fails.** Polisher stops, surfaces the specific failure, does NOT emit a partially polished draft. The user re-runs after fixing the underlying issue (typically a malformed marker in the source draft, or a missing frontmatter `hero_image_marker:` in a destination post).

## Pipeline position reminder

```
brief-builder → drafter (v1.2) → polisher (v1.2) → qa-reviewer (v1.2)
                                       ↑
                                (you are here)
```

After polisher: the admin reviewer opens the polished draft and:

1. Pastes a real image URL into frontmatter `hero_image_url` (replacing `"TODO"`).
2. Pastes a real image URL into frontmatter `og_image_url` (typically the same URL as the hero; can differ if differentiating the OG image).
3. Replaces frontmatter `hero_image_credit: "Photo: TBD"` with the actual photographer / source attribution.
4. Pastes real image URLs into every body `src="TODO"` slot.
5. Replaces every body `credit="Photo: TBD"` with real attributions.
6. Passes the resulting fully-attributed draft to `post-qa-reviewer` for the final audit.

QA-reviewer v1.2's check 4.10 enforces that no `"TODO"` or `"Photo: TBD"` slots remain at publish time, in either frontmatter or body. Check 4.12 enforces that the frontmatter has all required fields including the resolved hero slots. Check 6.12 enforces that `destinations[0]` matches the brief's primary IATA.
