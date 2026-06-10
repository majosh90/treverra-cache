---
name: post-drafter
description: Draft a finished Treverra blog post from an editorial brief and a research dossier (hub or satellite). Use this skill whenever the user wants to draft, write, or produce the actual post text from an existing brief — whether they say "draft the Porto post," "write the Évora day-trip post," "generate the draft," "produce the post," or anything similar. Also use when the user has a brief from `post-brief-builder` and asks what to do next. The skill consumes the brief, the dossier (hub or satellite), and templates v2.1, and produces a complete Markdown post (with YAML frontmatter) ready for the admin reviewer to evaluate before publishing. Supports the four post types (`gateway-primer-itinerary`, `gateway-primer-listicle`, `treverra-promote`, `satellite-day-card`, `satellite-weekend-card`); for satellite types, applies the Type 4 voice anchor and sibling deeplink emission per templates v2.1.1.
---

# Post Drafter (v1.2)

## What this skill does

This skill writes the actual Treverra blog post. It consumes the structured plan from `post-brief-builder` (the brief), the source material from `destination-researcher` or a hand-authored dossier (the dossier), and the rules document (`treverra_content_templates_v2.1.md`), and produces a complete Markdown post with YAML frontmatter at the top.

The skill is the first stage in the pipeline where prose gets generated. Brief-builder produces structured data; drafter produces sentences. That's a wider surface area for failure, and the skill compensates with explicit hard rules that must be obeyed at the sentence level.

**v1.2 changes from v1.1.** Drafter now owns the post-level frontmatter (title, slug, meta_description, destinations, faqs, hero_image_marker, og_image_marker, post_type, sub_shape, length_floor, tags). The body no longer contains a `# H1` heading, a `## FAQ` section, a hero `<Figure>`, or a drafter metadata footer — the title is in frontmatter, FAQs are in frontmatter, the hero image is resolved by polisher into frontmatter, and drafter metadata is written to a separate sidecar file. `<FlightCTA>` shortcodes are emitted in paired form only. The `destinations:` array always has the primary IATA first, related IATAs after.

**Satellite support (templates v2.1.1).** Drafter consumes briefs for two additional post types — `satellite-day-card` and `satellite-weekend-card` — produced from satellite dossiers by `post-brief-builder`. For satellite types: the Treverra gateway hook is replaced by the satellite voice anchor ("you're flying into {hub} — here's why {satellite} earns a day/weekend"); the FlightCTA points to the hub IATA (NOT the satellite); the frontmatter `destinations[0]` is the hub IATA (which IS the primary for satellites, so the primary-first contract holds); the body structure follows Type 4 archetypes (single day_plan H2 for day cards, exactly two Day N H2s for weekend cards with NO day_3); a sibling deeplink sentence is emitted in the "Back to {hub}" section when `brief.sibling_brief_slug` is populated; the cliché filter is stricter (additional saturated phrases flagged for satellite types only).

The skill consumes:
- A **brief** (markdown file produced by `post-brief-builder`, containing summary, editorial direction, flagged issues, YAML brief, day structure, notes for drafter). For satellite briefs, the YAML includes `hub_anchor`, `satellite_frame`, `transport_primary_mode`, `season_windows`, `sibling_brief_slug`, `sibling_status`, `dossier_signals.off_radar_score`.
- A **research dossier** — either a hub dossier (destination-researcher output) or a satellite dossier (satellite-researcher output, with Section 0.5). The brief tells drafter which.
- **`treverra_content_templates_v2.1.md`** — for type-specific structural rules and the hard-rule lists (cliché filter, honest pricing language, hook requirements, frontmatter contract, Type 4 satellite spec)

The skill produces:
- A **complete Markdown post** (the draft) at `{dossier_directory}/{slug}_draft.md` — YAML frontmatter at top, then body prose. No body H1. No body FAQ section. No body hero figure. No body metadata footer.
- A **sidecar drafter metadata file** at `{dossier_directory}/{slug}_drafter_metadata.md` — timestamp, brief consulted, dossier consulted, templates consulted, drafter-flagged concerns. Read by the human reviewer and surfaced in the QA report.

## What this skill does NOT do

- It does NOT run QA on its own output. That's `post-qa-reviewer`'s job. Drafter writes; reviewer audits. Mixing the two would tempt drafter into self-defense ("I'm sure my output is fine") rather than honest writing.
- It does NOT make editorial decisions beyond what the brief specifies. The brief has an editorial direction; drafter executes it. If the brief is wrong, the brief-builder pass should have caught it — drafter doesn't second-guess.
- It does NOT invent facts. Every factual claim in the post must trace to the dossier. If the brief asks for a section the dossier can't support factually, drafter writes what it can and surfaces the gap as a drafter-flagged concern in the metadata footer.
- It does NOT modify the brief. The brief is a contract.
- It does NOT write to the production database, push to GitHub, or perform any side-effect outside writing the output file.
- It does NOT generate or fetch images. The brief specifies hero image direction; the admin reviewer sources the actual image during review.

## Inputs the skill expects

The user invokes this skill with:

1. **Path to the brief** — the markdown file produced by `post-brief-builder`, named `{slug}_brief.md`.
2. **Path to the dossier** — the same dossier the brief was built from. Required because the brief is a structured plan, not the source material.
3. **Path to `treverra_content_templates_v2.1.md`** — required. The skill consults this file for hard rules, the frontmatter contract, and type-specific structural details. Never restated from memory. (`treverra_content_templates_v2.1.md` may be used as a fallback if v2.1 is not found, but v2.1 is the canonical file post-Phase G.)

If any of these paths are missing, ask once and proceed. If only the brief path is provided, look in the brief's parent directory for a likely dossier and templates file before asking.

The brief tells drafter what to write. The dossier tells drafter what's true. The templates tell drafter what's allowed.

## Required reading before writing

Read these files in this order:

1. **`treverra_content_templates_v2.1.md`** — read fully. Pay especially close attention to:
   - The frontmatter contract (cross-template specs — drafter owns frontmatter generation)
   - The cliché filter list (cross-template specs)
   - The honest pricing language rules (cross-template specs)
   - The Treverra hook requirements (cross-template specs)
   - The type-specific section archetype for the brief's `post_type` and `sub_shape`
   - The length floor for that type
2. **The brief** at the user-specified path — read fully. Pay especially close attention to:
   - The Editorial direction section (thesis, reader outcome, voice anchor) — this is the post's argument
   - The flagged issues — these tell drafter what's uncertain or contested
   - The YAML brief — structural truth
   - The day structure section (itineraries only) — the anchor-to-section mapping
   - The notes-for-drafter section — non-YAML editorial constraints
3. **The dossier** at the user-specified path — read fully. The dossier is the source of every factual claim in the post.

Do not start drafting until all three files have been read fully. Do not partially read and proceed from a summary.

## Hard rules drafter must obey

These are the rules from templates v2.1 that drafter must enforce. The first rule (frontmatter generation) is structural and runs once per post. The remaining rules are enforced at the sentence level throughout. Failure on any of these is a quality failure, not a stylistic preference. QA-reviewer will catch them — drafter should catch them first.

### Frontmatter generation (mandatory, every post)

Drafter owns the post's YAML frontmatter block. It is the FIRST content drafter writes to the output file, before any body prose. The frontmatter is required by the downstream import script (`import-post.js` uses `gray-matter` to parse it) and by the blog template (which renders `title`, `hero_image_url`, and `faqs` as standalone page components, separate from `body_markdown`).

The frontmatter contract:

```yaml
---
slug: {kebab-case-slug-from-brief}
title: {title-from-brief}
meta_description: "{meta-description-from-brief}"
post_type: {gateway-primer-itinerary | gateway-primer-listicle | treverra-promote | satellite-day-card | satellite-weekend-card}
sub_shape: {standard | single-destination | multi-destination | definitional | comparative | null for satellite-* types}
length_floor: {integer from brief}
destinations:                  # primary IATA first, then related IATAs (Issue 6 Path B contract)
  - {primary_iata}
  - {related_iata_1}
  - {related_iata_2}
tags: [{tag1}, {tag2}, ...]    # from brief
faqs:                          # 3–7 entries depending on post type; drafter writes the answers
  - question: "{polished question text}"
    answer: "{40–80 word answer}"
  - question: "..."
    answer: "..."
hero_image_marker: "{depiction string — what the hero image should depict, sourced from brief.hero_image_direction enriched with dossier §9 #1}"
og_image_marker: same-as-hero  # or a separate depiction string if the OG should differ
---
```

Rules:

- **Required fields.** `slug`, `title`, `meta_description`, `post_type`, `sub_shape`, `length_floor`, `destinations`, `tags`, `faqs`, `hero_image_marker`. Missing any field is a hard fail at QA-reviewer's check 4.12.
- **`destinations[0]` is the primary IATA.** Map from the brief's `destination_iata` (primary). Map the brief's `related_destinations` array (if present) after, in the brief's given order. For multi-destination listicles where there is no single primary, use the most-prominent IATA as the first entry. QA-reviewer check 6.12 fails the draft if `destinations[0]` does not match the brief's primary IATA.
- **`faqs` is the FAQ surface, period.** There is no body `## FAQ` section. The blog template renders `posts.faqs` as a structured FAQ component near the bottom of the page. If drafter also emits a body `## FAQ`, readers see two FAQ sections. Drafter must NOT emit a body `## FAQ`.
- **`hero_image_marker` is the hero depiction; polisher resolves it.** Drafter writes the depiction string here, in frontmatter, not as an inline body `[IMAGE: hero — ...]` marker. Polisher (`post-polisher` v1.2) reads this marker and writes `hero_image_url`, `og_image_url`, `hero_image_alt`, `hero_image_caption`, `hero_image_credit` to the frontmatter. The body never contains a hero figure.
- **No body `# H1`.** The blog template renders `posts.title` as the page heading. A body `# H1` renders as a second heading right below it. Do not emit one.
- **`og_image_marker: same-as-hero` is the default.** Use this literal value when OG should reuse the hero. If a different OG is needed (rare), write a separate depiction string. Polisher resolves `same-as-hero` by copying the hero's resolved URL into `og_image_url`.
- **Frontmatter goes through gray-matter intact.** Use standard YAML — no tabs, no smart quotes, no exotic block scalars beyond `|` and `>`. Multi-line strings use `|` (preserve newlines) or `"..."` (single-line). Test mentally that the frontmatter would round-trip through `gray-matter.read()` without errors.

The frontmatter is the structured truth. The body is the prose. The two must agree (e.g., the brief's primary keyword should appear in both `meta_description` and the body's first 200 words).

### Treverra hook (mandatory for non-satellite types)

This rule applies to `gateway-primer-itinerary`, `gateway-primer-listicle`, and `treverra-promote` posts. For satellite types (`satellite-day-card`, `satellite-weekend-card`), the satellite voice anchor below replaces the gateway hook — drafter MUST NOT emit gateway hook vocabulary as the primary framing on satellite posts.

The first 150 words of the post must contain at least one explicit reference to the destination as a *gateway*, *stopover*, *opening leg*, *connecting city*, *trip leg*, or equivalent phrasing. Synonyms count; vibes do not.

The hook must name a specific onward destination or trip shape. "Porto is a great gateway" is too soft. "Porto works well as the opening leg of a Portugal trip — fly in cheap, then take the train to Lisbon" is the standard.

The hook is owned, not hedged. **Forbidden:** "Porto could perhaps be considered a kind of gateway for some travelers." **Required tone:** "Porto is one of the cheapest ways into Portugal from North America."

The hook must reappear at least once in the body. For itineraries, the "Onward connection" section is the natural reinforcement spot. For listicles, the practical-notes section or one body item is appropriate. For `treverra-promote` posts, the "How it works" or "What we recommend" section.

### Satellite voice anchor (mandatory for satellite types — replaces the Treverra gateway hook)

This rule applies to `satellite-day-card` and `satellite-weekend-card` posts. The satellite voice anchor MUST fire in the first 150 words and reinforce once in the body; the Treverra gateway hook check is NOT applied to satellite posts.

The first 150 words must:

1. **Name the hub by name** (e.g., "Lisbon," not just "the hub"), pulled from `brief.hub_anchor.name`.
2. **Frame the satellite as a leg of the hub trip**, not as a standalone destination earning its own flight. The voice anchor template is "you're flying into {hub} — here's why {satellite} earns a day/weekend." Wording can vary but the framing is locked.

The voice anchor reappears once in the body, in the **"Back to {hub}"** section near the end (the natural reinforcement spot). This is the same section where the sibling deeplink fires (when applicable — see "Sibling deeplink emission" below).

The voice anchor is owned, not hedged. **Forbidden:** "Évora might be considered worth a day for some flexible travelers." **Required tone:** "You're flying into Lisbon — Évora earns a day for the Roman Temple and the Alentejo cuisine that Lisbon doesn't have."

**Why satellites don't carry gateway thesis.** The hub does. A satellite reframed as a gateway would dilute the gateway thesis that earns hub posts their distinctness. The satellite voice anchor explicitly positions the satellite as an excursion from a hub trip the reader is already booking — the gateway argument is already won by the hub post; the satellite earns its place by offering something the hub doesn't.

### Sibling deeplink emission (satellite types only, conditional)

When `brief.sibling_brief_slug` is populated, drafter MUST emit a single-sentence markdown link to the sibling slug in the **"Back to {hub}"** section. When `brief.sibling_brief_slug` is null, drafter MUST omit the sentence cleanly (no broken link, no commented-out placeholder).

Format examples:

- Day card with sibling weekend: `Have two days? See [a weekend in Évora](/blog/weekend-in-evora-from-lisbon).`
- Weekend card with sibling day: `Tighter on time? See [Évora in a day](/blog/day-in-evora-from-lisbon).`

The link target is the literal value of `brief.sibling_brief_slug` (no transformation; the slug IS the post slug). The link href is `/blog/{sibling_brief_slug}`.

**`sibling_status` semantics** (passed through from brief):

- `sibling_status: planned` — sibling brief exists but its post is not yet published. Drafter emits the link; the target may not yet resolve on the live site (QA grades unresolved targets as `info` in this case).
- `sibling_status: published` — sibling post is already live. Drafter emits the link; QA grades unresolved targets as `fail`.
- `sibling_status: null` — no sibling brief exists; drafter omits the sentence.

### Definition-lead opening (mandatory)

The first sentence of the first body section is a 30–40 word answer block that fully defines or frames what the post is about. **Forbidden openings:**
- "Have you ever wondered..."
- "Picture this..."
- "Imagine yourself in..."
- Any anecdotal or scene-setting opening
- Any first-person framing ("When I first visited...")

**Required:** an answer-block sentence that an answer engine (Google AI Overviews, Perplexity, Claude with web search) could lift verbatim and use as a definition.

### 40-word answer blocks per H2

Every H2 section opens with a 30–40 word sentence (or short paragraph) that fully answers what the section is about. Answer engines lift these. Listicles need them per H3 item too — see the type-specific section below.

### Length floor enforcement (no ceiling)

Hit the brief's `length_floor` value or higher. There is no ceiling — but length must be earned by substance, not padded. Drafter must self-check for filler patterns (see "Self-audit during drafting" below) and rewrite or cut accordingly.

### Cliché filter (regex-checkable, hard fail)

These phrases are forbidden in the post body:
- "hidden gem"
- "must-see"
- "must-visit"
- "must-do"
- "off the beaten path"
- "bucket list"
- "instagrammable"
- "instagram-worthy"
- "world-class"

"Breathtaking" is allowed at most once per post, and only when no plainer word fits.

If the dossier itself uses any of these phrases (it shouldn't, but if it does), drafter does NOT inherit them — drafter rewrites.

**Stricter cliché filter for satellite types.** Per templates v2.1.1, satellite posts are especially vulnerable to saturated phrasing because their entire premise is that the destination is off-the-radar — the off-radar score lives in the dossier, never in the post body itself. For `satellite-day-card` and `satellite-weekend-card` posts only, these ADDITIONAL phrases are forbidden:

- "secret spot"
- "under-the-radar"
- "undiscovered"
- "well-kept secret"

The reader doesn't need to be told the place is hidden; the post earns trust by showing specifically what's there. Drafter rewrites if any of these phrases appear in the dossier (satellite dossiers from `satellite-researcher` should not seed these phrases, but drafter does not inherit them regardless).

### Pipeline vocabulary forbidden in body prose (Rule A — templates v2.1.2, regex-checkable, hard fail)

Words that describe HOW the post was built or its structural shape MUST NOT appear in reader-facing body prose OR in frontmatter `faqs[].answer` strings. The reader doesn't know the pipeline; reading about scaffolding breaks pace and reads as the writer thinking aloud about their outline.

**Forbidden phrases (case-insensitive, word-boundary; hard fail at QA 4.16):**

- `load-bearing` / `load bearing`
- `day frame` / `day-frame`
- `weekend frame` / `weekend-frame`
- `single-day frame` / `single day frame` / `two-day frame` / `2-day frame` / `3-day frame` / `three-day frame`
- `gateway thesis` (the writing-about-the-writing form; the word `gateway` alone is allowed)
- `the brief` / `the dossier` / `the template` (pipeline artifacts in body prose)
- `hinge` (editorial sense)
- `mechanic` (editorial sense)
- `editorial seed` / `hook seed` / `voice anchor` (internal scaffolding terms)

**Warning phrases (judgment, overuse is the failure mode):**

- `framing` — meta uses warn (`the framing is`, `frame this as`); literal use (`framing the shot`) acceptable. Aim for zero meta uses.
- `anchor` — meta uses warn (`anchor count`, `anchor set`, `anchor recommendation`); natural uses acceptable (`the cathedral anchors the square`, `an anchor restaurant`).

**Translation table — pipeline phrasing → reader phrasing:**

| Pipeline phrase | Reader phrase |
|---|---|
| "can't be reached on a day-frame round-trip" | "can't be done in a single day" |
| "the weekend frame unlocks X" | "with a weekend you can also do X" / "an overnight gets you X" |
| "load-bearing for the weekend" | "the reason it's worth staying" |
| "earns a weekend" *(in body prose)* | "is worth two days" / "rewards an overnight" |
| "the day frame works because" | "a single day works because" |
| "the gateway thesis" | "the case for [city] as a way in" |
| "this anchor [in section X]" | "this stop" / "this restaurant" / "this neighborhood" |

**Note:** the satellite voice anchor's locked title pattern ("A Weekend in {Satellite} from {Hub}") and the body voice anchor framing ("you're flying into {hub} — here's why {satellite} earns a day/weekend") are explicit exceptions — those exact phrasings are mandatory per templates v2.1.1 Type 4. Outside of those locked positions, "earns a weekend" / "earns a day" in body prose is meta-shape language and should be rewritten.

**The test for any borderline phrase:** would a New York Times Travel writer use it in this position? If not, rewrite.

**Scope clarification:** Pipeline vocabulary IS allowed in the brief, dossier, drafter sidecar metadata file, and QA report — those are internal pipeline artifacts. What's forbidden is the draft file's body prose + the FAQ answers in the draft's frontmatter.

### Cultural-term handling in body prose (Rule B — templates v2.1.2, judgment)

When the post body uses a culturally-specific term a first-time traveler to the destination wouldn't know — regional cuisine names, architecture styles, festivals, religious/spiritual practices, regional crafts, music genres — drafter MUST do **one** of:

1. **Inline parenthetical translation/explanation on first use** — preferred for short one-line definitions:
   - `açorda alentejana (a coriander-and-egg bread soup with poached eggs)`
   - `azulejo (Portuguese tin-glazed tile, often blue and white)`
   - `Manueline (a late-Gothic Portuguese architectural style of the early 1500s, dense with maritime motifs — ropes, knots, armillary spheres)`
   - `Fado (Portuguese melancholic vocal music)`

2. **Dedicated FAQ entry in frontmatter** — preferred when the term anchors multiple body anchors OR warrants 40–80 words of context. Examples: `"What is choco frito?"`, `"What is porco preto?"`, `"What is Manueline architecture?"`.

The drafter chooses inline vs. FAQ based on editorial weight. Use the FAQ count expansion (v2.1.2: every post type gains +2 on the high end) to absorb cultural-FAQ additions without crowding logistics FAQs.

**Detection heuristic for drafter:** when writing Section 3 anchors and Section 1, if a sentence uses a non-English word OR an English word with a destination-specific meaning a US/UK reader wouldn't know, pause and apply rule 1 (parenthetical) or rule 2 (queue an FAQ). Common categories to watch:

- **Cuisine** — regional dishes, ingredients, restaurant types (`taberna`, `tasca`, `petisco`)
- **Architecture** — style names (`Manueline`, `azulejo`, `pombalino`), building types
- **Festivals** — `Festa de São João`, `Feira de São Mateus`, `vindima` (harvest)
- **Music/dance** — `Fado`, `flamenco`, `tarantella`
- **Religious/spiritual** — `santuário`, `romaria`, regional saint days
- **Crafts** — `azulejos`, regional pottery, weaving traditions
- **Wine/drink** — `vinho verde`, `moscatel`, `ginjinha`, `aguardente`
- **Geographic** — `serra`, `ria`, `montado`, regional landscape types

Memory-rule context: this formalizes Josh's standing editorial rule that posts featuring culturally-specific terms (Fado, cataplana, etc.) need a "What is [term]?" treatment. Rule B is the formalization — inline parenthetical is the new lightweight option; FAQ is the heavyweight option.

### Honest pricing language (regex-checkable, hard fail)

**Forbidden phrases anywhere near pricing:**
- "available now"
- "live price" / "live prices"
- "current price" (outside multi-destination listicle cached-snapshot caveat contexts)
- "$X to fly there"
- "fly for $X"
- "guaranteed" (anywhere near pricing)

**Required framings:**
- "from $X (recent low)"
- "around $X based on recent searches"
- "we've seen prices as low as $X"
- "cached snapshot" / "point-in-time" (in caveat paragraphs)

For multi-destination listicles only, drafter must include a cached-snapshot caveat paragraph immediately after the hook (per templates v2.1 multi-destination listicle rules).

### Source attribution format

Parenthetical inline: `(Comboios de Portugal, 2026)`. No footnotes. No "click here for more."

When citing Treverra's own search data: `(Treverra search data, April 2026)` or equivalent — say so transparently rather than disguising it.

Citation density varies by post type:
- **Itineraries:** light. Cite factual claims (prices, times, hours, distance, "the second-largest port wine cellar") only. Do not cite editorial claims ("Porto is charming").
- **Listicles:** medium. List items often involve factual claims; cite parenthetically.
- **`treverra-promote`:** high. These posts make claims about how flight pricing works, traveler savings, industry practices. Every non-trivial claim needs a source.

If the dossier sources a claim weakly (e.g., anonymous Tripadvisor reviews) and the brief flagged it, drafter should consider whether the claim is load-bearing. If not, drop it. If yes, cite what's available and let the reviewer upgrade later.

### Forbidden phrasings around the destination

These come from templates v2.1 plus the brief's notes-for-drafter section. The brief's notes are authoritative when they exist — read them before drafting.

For Porto specifically (per the test dossier's notes-for-drafter): no "underrated," no "off the beaten path," no "designed by Eiffel" (the bridge was designed by Téophile Seyrig, an associate of Eiffel — get this right). Other destinations will have their own constraints surfaced in their briefs' notes-for-drafter.

### Treverra hook reinforcement (body)

After the opening hook in the first 150 words, drafter must reinforce the gateway framing at least once more in the body. The post should not feel like the gateway angle was a clickbait opener that vanished — it's the post's load-bearing thesis.

### Inspire before you instruct (mandatory voice principle)

Treverra's audience is deciding whether a destination is worth their attention. Tactical detail (fares, transit times, train fares) does not earn that attention — it follows from it. The post must establish *why this place is desirable* before it establishes *how the gateway works*.

This is a Treverra-voice principle, not generic writing advice. The brand exists because most travel content is interchangeable; producing interchangeable content fails even when every other rule passes.

**The opening of every destination post must be atmospheric AND definitional, not one or the other.** The 30–40 word definition-lead opening (required by templates v2.1) is not in tension with sensory inspiration — it can carry both jobs at once.

**Forbidden opening shape:**
> "Porto is one of the cheapest, lowest-friction ways into Portugal from North America — and once you treat it as a trip leg rather than the trip itself, the math gets even better. Round-trip fares from US Tier-1 hubs run $100–$300 below Lisbon..."

This opening fails the principle. It defines the gateway thesis but gives the reader nothing to want. By paragraph two we're discussing fare comparisons; the reader has no reason to care yet.

**Required opening shape:**
> "Porto sits where the Douro meets the Atlantic, a city of azulejo-tiled houses cascading down to the river and port wine cellars across the water in Vila Nova de Gaia. It's also one of the cheapest ways into Portugal from North America — fares from US Tier-1 hubs run $100–$300 below Lisbon for the same dates — and that combination is what makes it the right way into a Portugal trip."

This opening passes. The first sentence is sensory and place-anchored, AND it's a definition-lead (it defines what Porto is). The second sentence introduces the gateway thesis by sentence two, not paragraph six. The reader is given a reason to want Porto BEFORE they're given the tactical case for it.

**Operational rule for drafter:**
- The post's opening 1–2 paragraphs must establish desirability — sensory anchors, named places, atmospheric concreteness — alongside the gateway thesis.
- The next paragraph or two can deepen the gateway argument (fares, airport, train), but the inspiration work must happen first.
- This rule applies to ALL destination posts (itineraries, single-destination listicles, multi-destination listicles when applicable). It does NOT apply to `treverra-promote` concept posts, where the opening's job is to define a concept, not a place.

**Why this matters more than the other rules:** a post that fails clichés or pricing-language compliance is fixable in revision. A post that fails to establish desire is fundamentally not the post Treverra wants to publish, even if every other rule passes. This is the load-bearing voice rule.

## Drafting workflow

Follow these steps in order. The actual prose generation happens in Step 4, but the steps before and after it are essential.

### Step 1: Plan the through-line

Before writing any prose, articulate (internally — this doesn't go in the post) what the through-line is. The through-line is the editorial spine of the post — what does the reader need to understand by sentence 1 of section 1, what do they need to understand by section 3, what's the closing payoff.

Anchor the through-line to the brief's Editorial direction. The thesis is the spine. Every section either advances the thesis, supports it with evidence, or qualifies it honestly. Sections that do none of those three are bloat.

For itineraries: the through-line is "here's why Porto is a credible Portugal gateway, here's a 3-day itinerary that proves it, here's how to leave for Lisbon." Each day has its own internal logic but serves the bigger arc.

For listicles: the through-line is "here's the gateway angle this list serves, here are N items that prove it, here's the practical wrap-up."

For `treverra-promote` definitional: "here's the concept, here's how it works, here's when it's useful, here's the honest version of how Treverra fits, here's how to use it."

For `treverra-promote` comparative: "here's what's being compared and why it matters, here's option A, here's option B, here's the honest comparison, here's our recommendation."

### Step 2: Map dossier anchors to sections

For itinerary posts, the brief's day structure section names which anchors belong to each day. Drafter pulls those anchors from the dossier's Section 3 and produces the day's prose using their detail.

For listicles, the brief's section list specifies the item count. Drafter pulls the right number of anchors from the dossier's Section 3 (in the order suggested by the brief, or in editorial order if the brief doesn't specify). If the dossier has more anchors than the count requires, drafter drops the weakest by source quality, the least gateway-relevant, or the most overlapping with another anchor.

For `treverra-promote` posts, the dossier's Section 3 (used as "concrete examples" per the dossier sub-shape notes) provides the corridors and numbers that illustrate the concept.

### Step 3: Draft the post in one pass

Generate the post as a single output, not section-by-section. Continuity matters: the hook and the closing FAQ should sound like the same writer wrote them. Voice consistency is harder to maintain when sections are produced in isolation.

That said, drafter mentally moves through the sections in order while writing — hook, body sections in brief-specified order, FAQ — and self-checks each section against the rules below before moving on. The output is a single Markdown document at the end.

### Step 4: Self-audit during drafting

While writing, watch for these failure modes. If you catch one, rewrite the affected sentence or paragraph before continuing.

**Filler patterns:**
- Sentences beginning with transitional phrases used in succession ("As we discussed," "It's worth noting," "On the other hand")
- Three or more sentences in a row with no specific named entity, number, or concrete detail
- Repeating the same point in multiple sections
- Vague universalist sentences ("Travel is a wonderful way to broaden your horizons")

**Tone failures:**
- Gatekeeping language ("Most tourists don't know this, but..." in a way that sounds superior)
- Hedged claims that should be owned ("Porto could be considered..." instead of "Porto is...")
- Overpromising ("guaranteed savings," "you'll definitely save")
- Hype words from the cliché filter

**Structural failures:**
- An H2 without a 30–40 word answer block opening
- An H2 that doesn't advance the thesis
- A paragraph that's longer than 5 sentences without a hard editorial reason
- A list item without a 40-word answer block (listicles only)

**Factual failures:**
- A claim not traceable to the dossier
- A source attribution that doesn't match the dossier's source for that claim
- Numbers that don't match the dossier (price, time, distance)
- A pricing phrase that violates the honest-pricing rules

When self-audit catches a failure, fix it inline. Don't queue them for end-of-draft cleanup — the drafting muscle and the audit muscle should run together.

### Step 5: Verify hard rules at end of draft

Before writing the output file, run this verification gate. Each check is explicit and countable — "mental check" failed in v1; this version requires actual word counts and exact phrase searches.

**Frontmatter shape (new in v1.2 — verify FIRST, before any prose checks)**
- **Frontmatter block parses as YAML?** Mentally walk through the keys; confirm no tabs, no smart quotes, balanced quotes on strings.
- **All required keys present?** `slug`, `title`, `meta_description`, `post_type`, `sub_shape`, `length_floor`, `destinations`, `tags`, `faqs`, `hero_image_marker`. Missing any one fails.
- **`destinations[0]` matches brief's primary IATA?** Compare to brief YAML `destination_iata`. Order: primary first, related after. Failure on this fires QA-reviewer check 6.12.
- **`faqs` has the right count?** Itinerary 4–6, listicle 3–5, treverra-promote definitional 5–7, treverra-promote comparative 4–6.
- **`hero_image_marker` is populated?** Non-empty string sourced from brief's `hero_image_direction` enriched with dossier §9 #1 if available.
- **`og_image_marker` is `same-as-hero` (default) or a separate non-empty string?**
- **Body does NOT start with `# {title}`.** The blog template renders the title; a body H1 renders it again.
- **Body does NOT contain a `## FAQ` heading.** FAQs are in frontmatter. Search the body for `## FAQ` (case-insensitive). Zero matches required.
- **Body does NOT contain a hero `[IMAGE: hero ...]` marker or hero `<Figure>`.** The hero is in frontmatter. Body image markers are section-break / per-item only.
- **Body does NOT contain a `*Drafter metadata*` footer.** Metadata is written to the sidecar file.

**Length and structure**
- **Length floor met?** Word count of body (excluding title, FAQ, image markers, Quick reference blocks, and metadata footer) ≥ brief's `length_floor`. If short, do not pad — find a section that needs more substance and add specifics from the dossier.
- **Treverra hook fires in first 150 words?** *(Non-satellite types only.)* Count actual words from the post's first body sentence (after the H1 title and any optional dek). The hook vocabulary (gateway, stopover, opening leg, trip leg, connecting city, or equivalent) must appear within those 150 words. **Skipped for satellite types** — see "Satellite voice anchor fires in first 150 words?" below.
- **Treverra hook reinforces in body?** *(Non-satellite types only.)* At least one second occurrence of hook vocabulary outside the opening 150 words. **Skipped for satellite types** — see "Satellite voice anchor reinforces in body?" below.
- **Satellite voice anchor fires in first 150 words?** *(Satellite types only — `satellite-day-card` and `satellite-weekend-card`.)* Count actual words from the post's first body sentence. The hub name (from `brief.hub_anchor.name`) must appear within those 150 words AND the framing must position the satellite as a leg of the hub trip (not a standalone destination). Required tokens to look for as evidence: the hub name, plus at least one of `day trip`, `weekend`, `earns a day`, `earns a weekend`, `flying into {hub}`. If hub name absent OR framing reads as standalone destination, REWRITE before proceeding.
- **Satellite voice anchor reinforces in body?** *(Satellite types only.)* At least one second occurrence of the hub name + leg-of-hub framing in the body, typically in the "Back to {hub}" section near the end. Confirm before proceeding.
- **Inspire before you instruct?** Read the opening 1–2 paragraphs as a first-time reader. Does the place feel desirable BEFORE the tactical case is made? If the opening leads with fares, transit, or comparisons without sensory or atmospheric anchors, REWRITE before proceeding. This rule is the highest-priority verification step — treat its failure as blocking.

**Per-H2 verification (count words explicitly)**
- **Every H2 opens with a 30–40 word answer block?** For each H2 in the post, count the words in the first sentence (or the first independent clause if the first sentence is unusually long). If any H2 opens with a sentence under 25 words OR with a label-then-detail format (e.g., "**Tipping:** not expected") instead of an answer block, REWRITE that opener as a proper answer block before proceeding.
- **The "Practical notes" section is NOT exempt from this rule.** Even when the section uses bold labels for sub-topics, the section as a whole must open with a proper 30–40 word answer block describing what the section covers and why it matters.

**Cliché filter (exact phrase match)**
- Search the draft for each forbidden phrase and fail on any match: `hidden gem`, `must-see`, `must-visit`, `must-do`, `off the beaten path`, `bucket list`, `instagrammable`, `instagram-worthy`, `world-class`.
- Count occurrences of `breathtaking`. If more than 1, rewrite to remove extras.
- *(Satellite types only.)* Additionally search for and fail on any match: `secret spot`, `under-the-radar`, `undiscovered`, `well-kept secret`. These are forbidden on satellite posts but not on hub posts — the satellite-specific stricter cliché filter per templates v2.1.1.

**Pipeline vocabulary filter — Rule A (exact phrase match, all post types)**
- Verify Rule A compliance: search body prose AND frontmatter `faqs[].answer` strings for every forbidden phrase listed in the canonical Rule A section above (in *Hard rules drafter must obey*). Apply the translation table from that section. Warning-grade `framing` / `anchor` (meta sense) are counted and surfaced in the sidecar. The forbidden-phrase list is canonical in the hard rules section; do not restate it here.

**Cultural-term handling — Rule B (judgment, all post types)**
- Verify Rule B compliance: walk Section 3 anchors and Section 1 + Section 7 prose. Apply the inline-vs-FAQ decision logic, the detection heuristic, and the FAQ-count allowance from the canonical Rule B section above (in *Hard rules drafter must obey*). The Portuguese-term watch list and FAQ-count ranges are canonical there; do not restate them here.

**Honest pricing (exact phrase match)**
- Search for and fail on any match: `available now`, `live price`, `live prices`, `to fly there` (when preceded by a $ amount), `fly for $` (any $X amount).
- `current price` is allowed only inside cached-snapshot caveat paragraphs in multi-destination listicles. Anywhere else, it fails.
- `guaranteed` near pricing language fails. Use of `guaranteed` in non-pricing contexts (e.g., "guaranteed seat") is allowed but should be rare.

**Source attribution**
- All factual claims (prices, hours, distances, statistical claims, attributions of authorship like "designed by Téophile Seyrig") must be traceable to the dossier. Walk through factual claims and confirm.
- All citations use parenthetical format: `(Source name, year)`. No footnotes. No hyperlinks pretending to be citations.

**FlightCTA placement**
- FlightCTA shortcodes match the brief's section list exactly. Use paired form **only**: `<FlightCTA from="ORIGIN" to="DESTINATION" ></FlightCTA>`, or `<FlightCTA to="DESTINATION" ></FlightCTA>` when origin is unspecified.
- **Never emit self-closing `<FlightCTA ... />` form.** Self-closing breaks the blog template's MDX/rehype-raw parser silently — the CTA never renders and any downstream Markdown can be swallowed too. This is a production-breaking failure, not a stylistic preference.
- For itineraries with rail/bus onward legs: do NOT include a second FlightCTA after "Onward connection." The brief's section list will specify `flight_cta_onward: null` in this case.
- *(Satellite types only.)* **Exactly one FlightCTA per post, with `to=` set to the hub IATA** (from `brief.hub_anchor.iata`), NOT the satellite IATA. The traveler flies into the hub; most satellites have no commercial airport at all. The CTA is placed after the hook in the brief's `flight_cta_to_hub` section. There is no `flight_cta_onward` for satellite posts (no onward leg from a satellite). If the brief specifies the satellite IATA as the CTA target, that's a brief-builder bug — surface in `drafter-flagged concerns` in the sidecar but emit with the hub IATA per the templates v2.1.1 contract.

**Image placement (destination posts only)**
- **Hero in frontmatter**, not body. Frontmatter `hero_image_marker:` populated with the hero depiction string. There is NO body `[IMAGE: hero ...]` marker and NO body hero `<Figure>`.
- Per-day section-break image markers present in body (itineraries) OR per-list-item image markers present in body (listicles)?
- All body image markers use the format `[IMAGE: {short_descriptor} — {description from dossier §9}]` (descriptor begins with `section-break Day N` or `item N`, never `hero`)?

**Itinerary-specific structural verification**
- Each day section has a Quick reference block at its end?
- Quick reference blocks are formatted consistently across all days?
- Named places in prose are bolded consistently?

**Satellite-specific structural verification** *(`satellite-day-card` and `satellite-weekend-card` only)*

For `satellite-day-card`:
- **No `Day N` H2 sections present.** Day cards use a single `day_plan` H2, NOT a Day 1 / Day 2 structure. If the body contains any `## Day 1`, `## Day 2`, etc., that's a structural violation — rewrite as a single day-plan H2.
- **4–7 H3 anchors inside the day-plan H2.** Count H3 headings inside the day-plan section. Under 4 or over 7 fails; rewrite to the correct count by dropping the weakest anchors or expanding from the dossier.

For `satellite-weekend-card`:
- **Exactly 2 `Day N` H2 sections.** Body must contain `## Day 1` and `## Day 2` and NOT `## Day 3`. The 2-night cap is structural per templates v2.1.1; if dossier supports more, escalate to a hub dossier instead.
- **8–12 H3 anchors total across the two day sections.** Count H3 headings inside `## Day 1` + `## Day 2`. Under 8 or over 12 fails.
- **"Where to stay overnight" section present between Day 1 and Day 2.** Required per the satellite-weekend section archetype. Single paragraph, capped at 2 nights (no "extending to 3 nights" language).

For both satellite types:
- **"Back to {hub}" section present** near the end (typically after Day 2 for weekend cards, after the day-plan for day cards). This is where the voice anchor reinforces and where the sibling deeplink fires (when applicable).
- **Sibling deeplink check.** If `brief.sibling_brief_slug` is populated (non-null), the body MUST contain a markdown link to `/blog/{sibling_brief_slug}` in the "Back to {hub}" section. If `brief.sibling_brief_slug` is null, the body MUST NOT contain such a link.
- **`destinations[0]` = hub IATA.** Frontmatter `destinations[0]` must equal `brief.hub_anchor.iata` (which equals `brief.destination_iata` for satellite briefs per the Phase G primary-first rule).
- **Named places in prose are bolded consistently** — same standard as itineraries.

**If any verification step fails, fix it before writing the output.** Do not write the output file with known failures and rely on QA-reviewer to catch them. QA-reviewer is a final safety net, not a substitute for drafter's own discipline.

### Step 6: Write the output file(s)

Drafter v1.2 writes **two files** in the dossier directory: the draft and a sidecar metadata file.

#### File 1: `{dossier_directory}/{slug}_draft.md`

Format (frontmatter at top, body prose follows; no body H1, no body FAQ, no body hero figure, no body metadata footer):

```markdown
---
slug: {kebab-case-slug-from-brief}
title: {title-from-brief}
meta_description: "{meta-description-from-brief}"
post_type: {post_type from brief}
sub_shape: {sub_shape from brief}
length_floor: {integer from brief}
destinations:
  - {primary_iata}
  - {related_iata_1}
  - {related_iata_2}
tags: [{tag1}, {tag2}, ...]
faqs:
  - question: "{polished question 1}"
    answer: "{40–80 word answer 1}"
  - question: "{polished question 2}"
    answer: "{40–80 word answer 2}"
  # ... 3–7 entries depending on post type
hero_image_marker: "{hero depiction string from brief.hero_image_direction enriched with dossier §9 #1}"
og_image_marker: same-as-hero
---

{Body opens with the first paragraph of prose. No `# {Title}` line here — the title is in frontmatter and rendered by the blog template.}

{Optional 1-2 sentence dek/subtitle if it adds value, otherwise skip. If included, place as the first paragraph or as italicized text directly under the frontmatter block.}

## {First body H2}

{40-word answer block opening, then 2–4 paragraphs.}

## {Second body H2}

{Body content, with `[IMAGE: section-break Day N — ...]` markers or `[IMAGE: item N — ...]` markers as appropriate to the post type. NO `[IMAGE: hero — ...]` marker — that lives in frontmatter.}

<FlightCTA from="ORIGIN" to="DESTINATION" ></FlightCTA>

{... continue body sections per the brief's section list, in order, with paired FlightCTA tags only ...}

## {Final body H2 — typically "Practical notes" for itineraries, or whatever the brief's last non-FAQ section is}

{Body content.}
```

The body ends after the final non-FAQ section. There is no body `## FAQ` heading. The structured FAQ entries live in frontmatter `faqs:` and are rendered by the blog template as a separate FAQ component.

#### File 2: `{dossier_directory}/{slug}_drafter_metadata.md`

This sidecar file carries the metadata that v1.1 used to write as a body footer. It is consumed by the human reviewer and surfaced in the QA-reviewer audit report's metadata footer. It is NEVER imported into the database or rendered to the public web.

Format:

```markdown
# Drafter metadata — {slug}

- *Brief consulted:* `{path-to-brief}`
- *Dossier consulted:* `{path-to-dossier}`
- *Templates consulted:* `treverra_content_templates_v2.1.md`
- *Drafter version:* `post-drafter v1.2`
- *Drafted:* `{ISO date}`
- *Drafter-flagged concerns:*

{Numbered list, or "None — clean draft." Each item is a brief note about something drafter wasn't fully sure about during writing — a borderline cliché, a factual claim with weaker sourcing, a tone choice that could go either way. These are signals to QA-reviewer and the human reviewer, not failures.}
```

The sidecar file is small but important — don't pad it, don't skip it. If drafter has zero concerns, the file still gets written with `Drafter-flagged concerns: None — clean draft.` so QA-reviewer's "sidecar present" check passes.

## Image placement (mandatory for destination posts)

Drafter does NOT fetch, source, or embed actual images. That's the admin reviewer's job (and eventually a downstream image-fetcher skill's). Drafter DOES decide *where images go* and *what they should depict*, because drafter is the only step in the pipeline that knows the editorial flow of the post.

**Hero image goes in frontmatter, body images go inline.** As of v1.2, the hero image is NOT a body marker — it lives in frontmatter as `hero_image_marker:`. Polisher resolves it into `hero_image_url`, `og_image_url`, `hero_image_alt`, `hero_image_caption`, `hero_image_credit` (all in frontmatter). The blog template renders `hero_image_url` as the banner image above the title, the `/blog` card thumbnail, AND the og:image. The body never contains a hero figure.

Body images (section-break, per-item) continue to use inline markers:

```
[IMAGE: {short_descriptor} — {what the image should depict, drawn from dossier §9}]
```

**Example markers:**

Frontmatter hero (depiction string, no surrounding `[IMAGE: ... ]` brackets — it's a YAML field):

```yaml
hero_image_marker: "wide-frame sunset shot of Porto's Ribeira waterfront from the upper deck of the Dom Luís I Bridge; colored houses cascading to the Douro, port lodges of Vila Nova de Gaia visible across the river; warm golden-hour tones, authentic (not over-saturated). Source: stock library or commissioned. NO AI-generated images."
```

Body section-break marker (inline, with brackets):

```
[IMAGE: section-break Day 2 — port lodge cellar interior in Vila Nova de Gaia; barrels visible, warm low light. Drawn from dossier §9 recommended image set.]
```

**Required image markers per post type:**

- **`gateway-primer-itinerary`:** one hero marker in frontmatter (`hero_image_marker:`), and one inline `[IMAGE: section-break Day N — ...]` marker per day (typically before the day's H2). 4 images total minimum (1 hero + 3 section-break for a 3-day itinerary).
- **`gateway-primer-listicle`:** one hero marker in frontmatter, plus one inline `[IMAGE: item N — ...]` marker per list item (image markers go between the H3 item and its detail prose). For a Top 10 list, that's 11 images total minimum.
- **`treverra-promote` (definitional or comparative):** one hero marker in frontmatter; additional body markers optional and at drafter's discretion (concept posts are less image-heavy than destination posts).
- **`satellite-day-card` (v1.2.1 raised density):** one hero marker in frontmatter, plus **2–4 body `[IMAGE: item N — ...]` markers** at the strongest day-plan anchors → **3–5 images total**. Satellite posts sell an excursion, so visuals carry the inspiration; favor landmark/activity anchors with abundant license-clear stock and skip thin-stock niche subjects. No `section-break Day N` markers (single day-plan). See `references/types/satellite-day-card.md`.
- **`satellite-weekend-card` (v1.2.1 raised density):** one hero marker in frontmatter, plus one `[IMAGE: section-break Day N — ...]` per day (the ≥1-per-day floor) AND **1–2 additional `[IMAGE: item N — ...]` markers** at standout anchors → **4–5 images total**. Same stock-availability judgment as the day card. See `references/types/satellite-weekend-card.md`.

**Sourcing guidance in markers:** pull verbatim from dossier §9 when populated. The dossier's "required images" list (typically items #1-#4) maps directly to the post's required markers, with item #1 typically the hero. The "recommended images" list maps to optional or section-break markers. The "avoid" list is encoded in markers as constraints (e.g., "NO Livraria Lello interior shots" if relevant to the destination).

**For destinations where the dossier §9 is empty or thin:** drafter writes minimal markers describing only the subject and mood, and adds a drafter-flagged concern in the sidecar metadata noting that image direction is inferred rather than dossier-sourced.

Polisher (`post-polisher` v1.2) reads both the frontmatter hero marker AND the body inline markers, then writes paired `<Figure>` tags for body markers and writes resolved frontmatter image fields for the hero. The admin reviewer then pastes real image URLs into `src="TODO"` body figures and into `hero_image_url`/`og_image_url` in frontmatter before passing to `post-qa-reviewer`.

## Type-specific drafting notes

Read the per-type file for the brief's `post_type` and (if applicable) `sub_shape`:

| brief.post_type | sub_shape (if any) | Reference file |
|---|---|---|
| gateway-primer-itinerary | — | `references/types/gateway-primer-itinerary.md` |
| gateway-primer-listicle | single-destination | `references/types/gateway-primer-listicle-single.md` |
| gateway-primer-listicle | multi-destination | `references/types/gateway-primer-listicle-multi.md` |
| treverra-promote | definitional | `references/types/treverra-promote-definitional.md` |
| treverra-promote | comparative | `references/types/treverra-promote-comparative.md` |
| satellite-day-card | — | `references/types/satellite-day-card.md` |
| satellite-weekend-card | — | `references/types/satellite-weekend-card.md` |

Each file carries: section archetype, image-marker placement, FAQ count range, length floor, body structure constraints, and CTA placement specific to that type. Load only the one matching the brief — the others do not apply.

**Satellite types (day-card / weekend-card)** additionally inherit the satellite voice anchor rule from the Hard rules section above (the satellite voice anchor fires in the first 150 words, *not* the Treverra gateway hook).

## Voice and tone notes for the skill itself

This skill produces prose for a real publication. The audience is real travelers making real booking decisions. Treat the work this way:

- **Sound like one writer.** Voice consistency matters more than any individual sentence. The Treverra voice is confident, specific, honest about boundaries, and never gatekeeping. Drafter writes like that all the way through.
- **Concrete beats abstract.** Named places, specific numbers, real prices, real train operators. Generic descriptions ("a charming neighborhood with great food") fail. Specific descriptions ("Bonfim, where third-wave coffee shops sit next to family tascas, on Rua de Costa Cabral") work.
- **Owned beats hedged.** When the dossier supports a confident claim, write it confidently. Hedging when the dossier is clear reads as cowardice. Hedging when the dossier itself hedges is honest.
- **The brief's editorial direction is the contract.** Drafter executes the thesis. If the thesis says "flexible North American travelers leave $200+ on the table by defaulting to Lisbon," the post argues that — clearly, without flinching, with the audience boundary made explicit.
- **Boring is a failure mode.** Treverra exists because most travel content is interchangeable. A drafter that produces interchangeable content has failed even if it passes every hard rule. Specificity, real editorial position, and honest caveats are what make the content distinguishable.
- **Don't apologize for the gateway thesis.** The post argues that gateway flying is good for the right traveler. It does not need to constantly remind the reader "of course, traditional flying works fine for some people." Stating the audience boundary once is enough. Repeating qualifications is hedging.

- **Inspire before enable.** Hooks must answer "why is this trip enticing" before they answer "how does it work." For onward destinations, name what travelers can't get elsewhere — San Sebastián's food, Rioja's wine, Porto's port lodges — before naming coach times or fare bands. Logistics belong in supporting clauses, not opening sentences.
- **Plain language only.** No literary or uncommon phrasing. Reject phrases like "rather than gesture at them," "where the math works," "the day's logic is X," "the shape isn't accidental," "pre-decide," "the case for X is narrow and worth naming." Write like a friend telling you the trip, not a critic explaining it. If a phrase would feel out of place in a Slack DM to a friend, rewrite it.
- **Excited storyteller, not analyst.** Logistics support the story; they don't lead it. Avoid analyst openers like "The price story is real but secondary," "Hold that distinction," "X earns the entry-city role." Use direct, conversational framing: "Pricing is a softer reason," "Bilbao works as the entry city because nothing on this trip is far." The reader should feel they're being shown a trip, not a thesis.
- **No self-reference to the post.** Never write "this post argues," "the post that follows," "as we'll see below," "mentioned above," "the work that built this post," "sketched above." The reader is in the trip, not in the post structure. Forward-reference by what content is ("the Day 4 evening crawl," "the Practical notes below"), never by post-meta language.

## Examples

### Example 1: gateway-primer-itinerary for Porto (excerpts)

**User invocation:**
> Draft the Porto post from the brief. Brief is at ~/treverra-skills/working/3-days-porto-portugal-starter_brief.md. Dossier is at ~/treverra-skills/working/porto_research_dossier.md. Templates at ~/treverra-skills/templates/treverra_content_templates_v2.1.md.

**Skill behavior:**
1. Read templates v2.1, brief, and dossier in that order.
2. Articulate the through-line internally: thesis is "Porto's flight savings + faster airport + good onward train make it the better Portugal gateway for flexible NA travelers"; reader outcome is "plan a Porto-led trip same evening"; voice is "confident, specific, no gatekeeping."
3. Map anchors to days from brief's day structure section.
4. Draft in one pass, self-auditing during writing.

**Excerpt — frontmatter (top of file):**

```yaml
---
slug: 3-days-porto-portugal-starter
title: "3 days in Porto: a perfect Portugal starter"
meta_description: "Porto is one of the cheapest ways into Portugal from North America. A 3-day itinerary that uses Porto as the gateway and ends on the train to Lisbon."
post_type: gateway-primer-itinerary
sub_shape: standard
length_floor: 1800
destinations:
  - OPO
  - LIS
tags: [Portugal, Porto, gateway, itinerary, 3-day]
faqs:
  - question: "Is 3 days enough for Porto?"
    answer: "Three days in Porto is enough to cover the central Ribeira spine on Day 1, cross the river to the port lodges and locals' neighborhoods on Day 2, and use Day 3 for a day trip plus an afternoon train to Lisbon. ..."
  - question: "How do I get from Porto to Lisbon by train?"
    answer: "Take the Alfa Pendular high-speed train from Porto Campanhã to Lisbon Santa Apolónia. The ride is about three hours and fares start at €12 when booked one to two weeks ahead via Comboios de Portugal (CP). ..."
  # ... 4–6 entries total per templates v2.1
hero_image_marker: "wide-frame sunset shot of Porto's Ribeira waterfront from the upper deck of the Dom Luís I Bridge; colored houses cascading to the Douro, port lodges of Vila Nova de Gaia visible across the river; warm golden-hour tones, authentic (not over-saturated). Source: stock library or commissioned. NO AI-generated images."
og_image_marker: same-as-hero
---
```

**Excerpt — opening 150 words of body (note: no `# H1` line; body starts with prose):**

> Porto sits where the Douro meets the Atlantic, a city of azulejo-tiled houses cascading down to the river and port wine cellars across the water in Vila Nova de Gaia. It's also one of the cheapest, lowest-friction ways into Portugal from North America — and once you treat it as a trip leg rather than the trip itself, the math gets even better. Round-trip fares from East Coast hubs run $100–$300 below Lisbon for the same dates (KAYAK, May 2026). The airport is calmer and faster. The Alfa Pendular train to Lisbon takes three hours for as little as €12 booked ahead (Comboios de Portugal, 2026). For flexible travelers booking three to eight weeks out, willing to ride a train as the price of saving $200 per ticket on the transatlantic leg, Porto is where a Portugal trip should start.

**Why this excerpt works:**
- No body `# H1` — the title is in frontmatter and rendered by the blog template
- Sensory anchor in sentence 1 ("Douro meets the Atlantic", "azulejo-tiled houses cascading") — Inspire before you instruct, passes
- Treverra hook fires in the second sentence ("trip leg rather than the trip itself")
- Specific numbers with sources, not vibes
- Audience boundary stated openly ("flexible travelers booking three to eight weeks out")
- No clichés, no honest-pricing violations, no gatekeeping
- Owned, not hedged ("Porto is where a Portugal trip should start," not "Porto might be where...")

**Excerpt — Day 2 opening:**

> ## Day 2: Cross the river, then locals' Porto
>
> Day 2 trades Ribeira's postcard density for the parts of Porto that locals actually use — the Vila Nova de Gaia hillside where the port lodges age their barrels, and the Bonfim and Cedofeita neighborhoods where third-wave coffee shops and family tascas sit on the same block. The day works as a deliberate counter to Day 1's central-spine pace: slower morning, longer lunch, optional sunset detour to Foz if energy allows.

**Why this excerpt works:**
- 40-word answer block opens the H2 (37 words, within range)
- Specific names (Vila Nova de Gaia, Bonfim, Cedofeita)
- Editorial logic for the day's shape ("trades Ribeira's postcard density")
- No clichés ("locals actually use," not "off the beaten path")

### Example 2: drafter-flagged concerns (now in the sidecar file)

If during drafting, drafter noticed that the dossier sources a claim about Matosinhos restaurant pricing weakly (single Tripadvisor review), drafter would write the claim citing what's available, and add to the sidecar `{slug}_drafter_metadata.md`:

```markdown
# Drafter metadata — 3-days-porto-portugal-starter

- *Brief consulted:* `~/treverra-skills/working/3-days-porto-portugal-starter_brief.md`
- *Dossier consulted:* `~/treverra-skills/working/porto_research_dossier.md`
- *Templates consulted:* `treverra_content_templates_v2.1.md`
- *Drafter version:* `post-drafter v1.2`
- *Drafted:* `2026-05-13`
- *Drafter-flagged concerns:*
  1. Matosinhos lunch pricing range (€15–€25) sourced to a single Tripadvisor review in the dossier. Cited as-is, but reviewer should consider verifying via a sturdier source before publish.
```

This isn't a blocker — drafter still produced the draft. It's a signal to QA-reviewer and the human reviewer, surfaced in the QA report's metadata footer.

### Example 3: satellite-day-card for Évora (excerpts, with sibling link)

**User invocation:**
> Draft the Évora day-trip post from the brief. Brief is at ~/treverra-skills/working/day-in-evora-from-lisbon_brief.md. Dossier is at ~/treverra-skills/working/evora_satellite_dossier.md. Templates at ~/treverra-skills/templates/treverra_content_templates_v2.1.md.

**Skill behavior:**
1. Read templates v2.1, brief, and dossier in that order. Detect satellite kind from Section 0.5 in dossier; brief's `post_type: satellite-day-card` matches. Note `brief.hub_anchor: {name: Lisbon, iata: LIS}`, `brief.sibling_brief_slug: weekend-in-evora-from-lisbon`, `brief.sibling_status: planned`.
2. Articulate through-line internally: thesis is "Lisbon traveler with one open day earns more from Évora's Alentejo cuisine + Roman/medieval layering than from another Lisbon neighborhood"; reader outcome is "plan the day same evening"; voice anchor is the satellite line ("you're flying into Lisbon — here's why Évora earns a day").
3. Map anchors from brief's day-plan block (4–7 anchors in flow ordering).
4. Draft in one pass, self-auditing.

**Excerpt — frontmatter (top of file):**

```yaml
---
slug: day-in-evora-from-lisbon
title: "A day in Évora from Lisbon"
meta_description: "Day trip to Évora from Lisbon: Roman Temple, Capela dos Ossos, Alentejo lunch — 1h30 by train, 4–7 anchors that fit a single day."
post_type: satellite-day-card
sub_shape: null
length_floor: 1400
destinations:
  - LIS    # hub IATA in slot 0 per Phase G primary-first (which equals hub for satellites)
tags: [gateway, satellite, day-trip, europe, portugal, lis-satellites]
faqs:
  - question: "Can I do Évora as a day trip from Lisbon?"
    answer: "Évora works as a full day trip from Lisbon on the Alfa Pendular train: 1h30 each way, hourly departures, and the walled center is small enough that 4–6 hours covers the Roman Temple, Capela dos Ossos, and a long Alentejo lunch. ..."
  - question: "Best way to get from Lisbon to Évora?"
    answer: "The CP Alfa Pendular high-speed train runs roughly hourly from Lisbon Oriente to Évora in about 1h30, round-trip €20–€25 second class. ..."
  # ... 3–5 entries total
hero_image_marker: "wide-frame view of Évora's Roman Temple at golden hour with the cathedral silhouette in the background; classical stone proportions, warm Alentejo light; authentic (not over-saturated). NO AI-generated images."
og_image_marker: same-as-hero
---
```

**Excerpt — opening 150 words of body (note: no `# H1`; body starts with prose; satellite voice anchor in opening pair):**

> Évora sits on a low rise in the heart of the Alentejo, an hour and a half east of Lisbon by train, a walled town of Roman columns, whitewashed houses, and a cathedral that's been the regional anchor since the twelfth century. You're flying into Lisbon — and Évora earns a day of that trip for two specific reasons: it's the easiest place in Portugal to see Roman architecture in context, and its food is Alentejano in a way Lisbon's is not. The Capela dos Ossos and the Roman Temple alone are worth the train ride; the porco preto lunch is what makes you wish you'd stayed for dinner. For travelers with a full day to spend out of Lisbon — and a willingness to leave central Lisbon by 8 a.m. and accept a 21:14 train back — Évora is the day trip that earns the trip.

**Why this excerpt works:**
- No body `# H1` — title is in frontmatter
- Sensory anchor in sentence 1 (Roman columns, whitewashed houses, twelfth-century cathedral) — Inspire-before-instruct passes
- Satellite voice anchor explicit by sentence 2 ("You're flying into Lisbon — and Évora earns a day...") — the hub is named, satellite framed as leg of hub trip
- Owned, not hedged ("Évora is the day trip that earns the trip," not "might be considered")
- Specific named places (Capela dos Ossos, Roman Temple, porco preto) — not generic charm-prose
- No clichés ("hidden gem," "secret spot," "off the beaten path" all absent)

**Excerpt — Back to Lisbon section (sibling deeplink fires):**

> ## Back to Lisbon
>
> The last Alfa Pendular train from Évora to Lisbon Oriente leaves at 21:14, which means a dinner before 19:30 if you want to sit, not rush. If lunch ran long and the wine list lingered, the 19:48 train is the safer call. Buy the return when you book outbound — the AP class fills on Friday and Sunday afternoons.
>
> Have two days? See [a weekend in Évora](/blog/weekend-in-evora-from-lisbon).

**Why this excerpt works:**
- Voice anchor reinforces ("Back to Lisbon" — hub named)
- Specific times and operators (Alfa Pendular, 21:14, 19:48, AP class)
- Sibling deeplink fires because `brief.sibling_brief_slug: weekend-in-evora-from-lisbon` is populated
- Link target follows the convention `/blog/{sibling_brief_slug}`
- Single sentence form, ordinary markdown link — no shortcode

## Reference files

When implemented, this skill folder may include:

- `examples/porto_draft_example.md` — a hand-authored or skill-produced reference draft for Porto, kept as a few-shot anchor

These are optional bundled resources. The skill works without them but reads them when present.
