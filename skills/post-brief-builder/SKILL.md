---
name: post-brief-builder
description: Build a structured editorial brief for a Treverra blog post from a destination or satellite research dossier. Use this skill whenever the user wants to generate, draft, or produce a content brief for a Treverra post — whether they say "build a brief," "make a brief for Porto," "produce an editorial brief," "scope this post," or anything similar. Also use when the user has a destination or satellite research dossier and asks what to do next, or when they reference Treverra's content engine pipeline. The skill consumes a research dossier (hub or satellite) plus a target post type and produces a YAML brief that the post-drafter skill consumes downstream. For satellite post types (`satellite-day-card`, `satellite-weekend-card`), the skill also handles the cross-brief sibling-link mechanic when both day and weekend cards are commissioned for the same satellite.
---

# Post Brief Builder

## What this skill does

This skill builds a structured editorial brief for a Treverra blog post. The brief is the contract handed from this skill to the downstream `post-drafter` skill. A good brief means the drafter can produce a finished post without inventing content; a bad brief means the drafter has to guess.

The skill consumes:
- A **research dossier** — either a **hub dossier** (matching `destination_research_dossier_template.md`) or a **satellite dossier** (same template plus Section 0.5 — Satellite metadata, from `satellite-researcher`). The skill detects the kind at read time by looking for Section 0.5.
- A **post type** — one of: `gateway-primer-itinerary`, `gateway-primer-listicle`, `treverra-promote` (hub dossiers); `satellite-day-card`, `satellite-weekend-card` (satellite dossiers)
- A **sub-shape** (required for listicles and treverra-promote; `null` for itineraries and satellite types)
- **Target keywords** (primary + secondary list, hand-provided in v1; eventually fed by `keyword-research-extractor`)
- A reference to **`treverra_content_templates_v2.1.md`** — the rules document this skill must consult for type-specific archetypes (including the Type 4 satellite spec), length floors, and QA-relevant constraints

The skill produces:
- A **YAML brief** matching the schema specified at the bottom of `treverra_content_templates_v2.1.md`. For satellite post types, the brief includes the satellite-extension fields (`hub_anchor`, `satellite_frame`, `transport_primary_mode`, `season_windows`, `sibling_brief_slug`, `sibling_status`, `dossier_signals.off_radar_score`).
- A **human-readable summary** at the top so the reviewer can scan-validate without parsing YAML
- A **`flagged_issues` block** listing tensions, contradictions, source-quality concerns, missing dossier sections, or any input mismatches the skill detected during construction
- All written to a single output markdown file in the same folder as the input dossier, named `{slug}_brief.md`

**Sibling cross-brief mechanic (satellite types only).** When a satellite dossier authorizes both a day and a weekend card (Section 0.5 `recommended_card_types: [day_trip, weekend_trip]`) and both briefs are commissioned, the brief built second cross-references the brief built first: it populates its own `sibling_brief_slug` AND back-edits the first brief's `sibling_brief_slug` field to point at the second. The dossier is NOT mutated — `sibling_card_link_target` in the dossier's Section 0.5 stays `null` (preserves the read-only-input convention all upstream skills hold). Brief-to-brief cross-reference is the only sibling-linkage source-of-truth.

## What this skill does NOT do

- It does NOT ask the user mid-run for clarification. The skill must be headless-compatible because it will eventually run from a Cowork orchestration or a backend API call. If something is missing or contradictory, surface it in `flagged_issues` and continue. The reviewer resolves it later.
- It does NOT invent content not present in the dossier. Research is upstream's job. If the dossier lacks something the post type needs (e.g., a listicle requested with only 6 anchors), flag the gap, do not fabricate items.
- It does NOT produce post content. That's the drafter's job. This skill produces the structured plan, not the prose.
- It does NOT make editorial decisions about open questions in the dossier's Section 10. Surface them in `flagged_issues` for the human reviewer.
- It does NOT proceed when the input dossier carries a skip verdict. Satellite dossiers with `recommended_card_types: []` AND `skip_verdict` populated cause a hard abort with a structured blocker (the dossier itself recommended against commissioning; brief-builder respects that). The operator must either clear the skip_verdict in the dossier (acknowledging an editorial override) or pass a different dossier.
- It does NOT mutate the input dossier. Even when populating `sibling_brief_slug` on a satellite brief, the dossier's Section 0.5 `sibling_card_link_target` is NOT written to. Sibling linkage lives in briefs only.
- It does NOT write to the production database, push to GitHub, or perform any side-effect outside writing the output file (or, for satellite sibling pairs, back-editing the prior sibling brief in the same output directory).

## Inputs the skill expects

The user invokes this skill with:

1. **Path to the dossier** — an absolute or relative path to a markdown file. Accepts either a hub dossier (matching `destination_research_dossier_template.md`) or a satellite dossier (same template plus Section 0.5 — Satellite metadata). The skill detects the kind at read time.
2. **Post type** — one of: `gateway-primer-itinerary`, `gateway-primer-listicle`, `treverra-promote` (hub dossiers); `satellite-day-card`, `satellite-weekend-card` (satellite dossiers). The post type must match the dossier kind — a satellite post type from a hub dossier, or a hub post type from a satellite dossier, aborts as a blocker.
3. **Sub-shape** (conditional):
   - For `gateway-primer-listicle`: `single-destination` or `multi-destination`
   - For `treverra-promote`: `definitional` or `comparative`
   - For `gateway-primer-itinerary`: not required (set `null`)
   - For `satellite-day-card` and `satellite-weekend-card`: not required (set `null`)
4. **Target keywords** — primary keyword (string) plus 2–4 secondary keywords (list of strings). Format: free-form, but typically passed as `primary: "3 days in porto"; secondary: ["porto itinerary", "porto stopover"]`.
5. **Path to `treverra_content_templates_v2.1.md`** — required. The skill consults this file for type-specific archetype details (including the Type 4 satellite spec) and never restates rules from memory.

If any of items 1–4 are missing when the skill is invoked, the skill must ask for them once before proceeding. The skill must NOT proceed with a guess. If the templates file path (item 5) is missing, the skill should look in the dossier's parent directory and parent-of-parent directory before asking.

If the user invokes the skill without specifying inputs (e.g., "build me a Porto brief"), ask once for the missing pieces and then proceed.

## Required reading before constructing the brief

Read these files in this order:

1. **`treverra_content_templates_v2.1.md`** — read fully. This defines what each post type needs, including the Type 4 satellite spec (voice anchor, section archetypes, sibling deeplink convention, `destinations[]` ordering).
2. **The dossier file at the user-specified path** — read fully. The dossier is the source of truth for everything except the type-specific structural rules. **Detect the dossier kind on read** by looking for a `## 0.5 Satellite metadata` section near the top; if present, the dossier is a satellite dossier and Section 0.5's fields (`hub_anchor`, `off_radar_score`, `transport_modes`, `recommended_card_types`, `season_windows`, `skip_verdict`, `sibling_card_link_target`) are loaded into memory before constructing the brief.

Do not start constructing the brief until both files have been read. Do not partially read either file and proceed from a summary.

## Construction workflow

Follow these steps in order. Do not skip steps. Do not reorder.

### Step 1: Validate the dossier against the requested post type

First check **dossier-kind / post-type compatibility**:

- If the requested post type is a satellite type (`satellite-day-card` or `satellite-weekend-card`) but the dossier has NO Section 0.5, **abort** with a blocker: "Requested satellite post type but the supplied dossier is a hub dossier (no Section 0.5). Pass a satellite dossier or change the post type."
- If the requested post type is a non-satellite type (`gateway-primer-*` or `treverra-promote`) but the dossier HAS a Section 0.5, **abort** with a blocker: "Requested hub-type post but the supplied dossier is a satellite dossier (Section 0.5 present). Pass a hub dossier or change the post type."

Then for satellite dossiers, check **skip_verdict and recommended_card_types compatibility**:

- If Section 0.5 `skip_verdict` is populated AND `recommended_card_types: []`, **abort** with a blocker: "Satellite dossier carries a skip verdict — the upstream `satellite-researcher` skill recommended against commissioning a card. Skip reason: {skip_verdict.reason}. To proceed anyway, clear `skip_verdict` and set `recommended_card_types` in the dossier first (editorial override)."
- If the requested post type's frame (`day_trip` for `satellite-day-card`, `weekend_trip` for `satellite-weekend-card`) is NOT present in `recommended_card_types`, **abort** with a blocker: "Requested post type {requested} but the dossier's `recommended_card_types` is {actual}. Either change the post type to match, or update the dossier."

Once dossier-kind, post-type, and recommended_card_types match, check the **required dossier sections** for the requested post type. Record gaps as `flagged_issues` entries (do not abort — proceed with what's present).

| Post type | Required dossier sections | Optional dossier sections |
|---|---|---|
| `gateway-primer-itinerary` | 0, 1, 2, 3, 4, 6 | 5, 7, 8, 9, 10 |
| `gateway-primer-listicle` (single) | 0, 1, 3, 4, 6 | 2, 5, 7, 8, 9, 10 |
| `gateway-primer-listicle` (multi) | 0, 1, 3, 4, 6 + visible publication date + cached-snapshot caveat | 2, 5, 7, 8, 9, 10 |
| `treverra-promote` (definitional) | 0, 1 (as concept definition), 4, 6, 7 | 2 (N/A), 3 (as concrete examples), 5, 8, 9, 10 |
| `treverra-promote` (comparative) | 0, 1, 4, 6, 7 | 2, 3 (as comparative anchors), 5, 8, 9, 10 |
| `satellite-day-card` | 0, 0.5, 1, 2, 3, 4, 6 | 5, 7, 8, 9, 10 |
| `satellite-weekend-card` | 0, 0.5, 1, 2, 3, 4, 6 | 5, 7, 8, 9, 10 |

A "substantively populated" section is one with non-trivial content beyond template placeholders. If a section exists but contains only `[Write 250-500 words here.]` style placeholders, treat it as missing. For satellite dossiers, accept the header variants "The satellite story" (Section 1) and "Transport from hub to satellite" (Section 2) as satisfying the Section 1 and Section 2 requirements respectively.

If a required section is missing, add a flagged issue with severity `blocker` and continue to the next step.

### Step 2: Generate the title and slug

Pull title patterns from the relevant section of `treverra_content_templates_v2.1.md` for the requested post type.

Construct a title that:
- Matches one of the type-specific patterns
- Incorporates the primary keyword (or a close variant) verbatim where possible
- Is concrete (names the city/concept and the trip-leg framing if applicable)
- Avoids forbidden phrases (see the cliché filter list in templates v2)

Generate the slug from the title:
- kebab-case, max 60 characters
- Strip articles (a, the, of) where it doesn't hurt readability
- For listicles, include the number when it appears in the title
- Verify uniqueness against the existing posts table is the admin reviewer's job, not this skill's — but flag the slug as `pending_uniqueness_check` in the brief output

### Step 3: Set the length floor

Pull the floor from the table in templates v2 §"Length policy: floors, not ceilings." Pass it through verbatim. There is no ceiling — do not invent one. Satellite floors: `satellite-day-card` = 1,400 words; `satellite-weekend-card` = 1,800 words.

### Step 4: Define the section structure

Pull the section archetype for the requested post type and sub-shape from templates v2. Translate it into the `sections` array in the brief output schema.

For itineraries with a multi-day plan, name the day sections (`day_1`, `day_2`, `day_3`, etc.) based on what the dossier's anchor recommendations support. If the dossier only has anchors for 2 days of substantive activity, flag this and propose the post be re-scoped or the anchors be expanded.

For listicles where the title contains a number (e.g., "Top 10"), the brief must specify exactly that many list items. If the dossier has more anchors than the requested count, flag which ones to drop (typically the weakest by source quality, the least gateway-relevant, or the most overlapping with another anchor). If the dossier has fewer, flag the gap as a `blocker` — drafter cannot invent items.

For `treverra-promote` definitional posts, the "How Treverra fits" section is fixed at 300–500 words; encode that in the brief metadata so drafter doesn't underwrite it.

**Satellite section archetypes** (per templates v2.1.1 Type 4):

- `satellite-day-card`: `sections: [hook, why_{satellite}_from_{hub}, flight_cta_to_hub, getting_there_from_{hub}, day_plan, back_to_{hub}, practical_notes]`. The `day_plan` is a single H2 holding 4–7 H3 anchors — NOT a day_1/day_2/day_3 array. If the dossier supports fewer than 4 anchors that fit the day-frame, flag as `blocker`. If it supports more than 7, flag which to drop (per the same logic as listicles).
- `satellite-weekend-card`: `sections: [hook, why_{satellite}_from_{hub}, flight_cta_to_hub, getting_there_from_{hub}, day_1, where_to_stay_overnight, day_2, back_to_{hub}, practical_notes]`. Exactly two day sections — `day_1` and `day_2`, **NO `day_3`**. The 2-night cap is structural; if the dossier surfaces enough material to genuinely earn a third day, flag as `info` ("Dossier supports a 3+ day frame — consider escalating to a hub dossier via destination-researcher instead of forcing a 3-day satellite frame"). Total anchors across both days: 8–12.

For both satellite types, the body has NO `faq` section per Phase G (FAQs live in frontmatter `faqs:`). The brief still seeds FAQs (Step 6); drafter writes them to frontmatter, not to a body section.

### Step 5: Pick the target keywords

If the user provided keywords, use them verbatim. The brief carries them through to drafter for natural integration.

If keywords were not provided (interactive mode where the user said "build me a Porto brief" without specifics), pick a reasonable primary keyword from the title pattern and the dossier's most prominent search-relevant phrasing. Add a `flagged_issue` noting that keywords were inferred, not provided, and should be confirmed by the reviewer or ideally fed from `keyword-research-extractor` once that skill exists.

### Step 6: Seed the FAQ list

Pull from the dossier's Section 6. Pick the FAQ count appropriate for the post type from templates v2:

| Post type | FAQ count (v2.1.2 expanded) |
|---|---|
| `gateway-primer-itinerary` | 4–8 |
| `gateway-primer-listicle` | 3–7 |
| `treverra-promote` definitional | 5–9 |
| `treverra-promote` comparative | 4–8 |
| `satellite-day-card` | 3–7 |
| `satellite-weekend-card` | 4–8 |

For satellite posts, prefer questions that explicitly use the satellite + hub framing ("Can I do {satellite} as a day trip from {hub}?", "Is it worth staying overnight in {satellite}?", "Best way to get from {hub} to {satellite}?"). The dossier's Section 6 already seeds these per the satellite-researcher Step 11L output.

**v2.1.2 expansion rationale (Rule B):** The high end of every FAQ count grew by +2 to absorb cultural-FAQ additions without crowding logistics FAQs. When the post features culturally-specific terms a first-time traveler wouldn't know (regional cuisine names, architecture styles, festivals, etc.), drafter chooses between an inline parenthetical translation OR a dedicated FAQ entry — see Rule B in templates v2.1.2. Seed cultural-term FAQ candidates in `faqs_seed` when the dossier features the terms prominently. Common examples for Portugal-region posts: "What is açorda alentejana?", "What is Manueline architecture?", "What is choco frito?", "What is Fado?".

### Faqs_seed phrasing — reader voice, not pipeline voice (Rule A side-effect)

The brief's `faqs_seed` strings are seeds drafter polishes into final FAQ questions. Because drafter inherits language from the brief's seeded entries, the seed phrasing matters: **write `faqs_seed` questions in reader voice, not pipeline voice.** A seed like "Why does the weekend frame work for Évora?" reads as pipeline-meta and drafter will likely carry that language into the FAQ answer. A seed like "Is Évora worth a weekend over a day trip?" reads as a real traveler question and gives drafter a clean reader-facing target.

Same logic applies to the brief's `thesis` and `voice_anchor` text in the editorial direction section. The brief itself (notes-for-drafter, day structure, summary) CAN use pipeline vocabulary — those sections are internal and don't seed body prose. But editorial-direction fields seed drafter's voice, so write them in reader-target phrasing.

**Rule A reminder:** templates v2.1.2 forbids `load-bearing`, `day frame`, `weekend frame`, `gateway thesis`, `the brief/dossier/template` (in body sense), `hinge`, `mechanic`, `editorial seed`, `hook seed`, `voice anchor` in the draft's body prose and FAQ answers. The brief CAN reference these terms in its notes-for-drafter and editorial-direction commentary, but should AVOID them in faqs_seed and in the actual thesis / voice_anchor strings — drafter inherits those into prose.

Prefer questions that are specific (logistical, comparative, or trip-shape-related) over generic ("Is X worth visiting?"). If the dossier has fewer questions than the count requires, surface it as a flagged issue. Do not fabricate questions.

The selected questions go into `faqs_seed` in the brief output. Drafter polishes the wording and writes the answers later.

### Step 6.5: Generate the editorial direction

The editorial direction is the post's argument shape. It tells drafter what the post is *doing*, not just what it's *about*. The YAML brief encodes the structure; this section encodes the position.

The brief's editorial direction has three sub-fields. Generate each one by drawing from the dossier — never invent direction the dossier doesn't support.

**Thesis (one sentence).** What does this post argue? A thesis is a position, not a description. "A 3-day Porto itinerary" is a description. "Flexible North American travelers leave $200+ on the table by defaulting to Lisbon when Porto delivers the same Portugal trip cheaper, calmer, and with a better onward connection" is a thesis.

The thesis should draw primarily from dossier Section 1 (the gateway story or the satellite story for satellite types) and Section 7 (the audited version of that story). When Section 7 contradicts or sharpens Section 1, prefer the Section 7 framing — it's the editorially honest version. For satellite types, the thesis argues why this specific satellite earns a day or weekend of the hub trip — not a generic "{satellite} is great" claim.

**Reader outcome (one sentence).** What can the reader *do* or *feel* after reading the post? The outcome is operational, not aspirational. "The reader will love Porto" is aspirational and useless; "The reader could plan a Porto-led Portugal trip the same evening, including flight booking window, anchor stops, and the onward train" is operational. For satellite types, the operational outcome is typically "the reader could decide whether to add {satellite} to their {hub} trip and plan the day/weekend the same evening."

**Voice anchor (1–2 sentences).** The dominant tone the post should carry. **For non-satellite types:** pull from dossier Section 7's tone-related guidance when present (e.g., "no gatekeeping," "honest about boundaries," "owned not hedged"). When Section 7 doesn't surface explicit tone guidance, infer from the dossier's own voice. **For satellite types:** the voice anchor is fixed by the satellite voice anchor convention from templates v2.1.1 — set to "you're flying into {hub} — here's why {satellite} earns a day/weekend" with `{hub}` from Section 0.5 `hub_anchor.name`, `{satellite}` from the dossier's destination, and `day`/`weekend` matching the brief's `satellite_frame`. Section 7 tone guidance, when present, refines but does not replace this anchor.

**This output is reviewer-overridable.** Mark the editorial direction with `direction_status: skill_drafted` in the brief. During weekly review, the human reviewer can override any of the three sub-fields and change the status to `reviewer_approved` or `reviewer_revised`. Drafter consumes whatever direction is current at the time it's invoked.

If the dossier is thin on Section 7 (audited caveats) or Section 1 has only minimal audience-boundary detail, the thesis and voice anchor may default to generic framings. Flag this as a `warning` in the flagged issues — generic editorial direction produces generic posts.

### Step 7: Write the hero image direction

Pull from the dossier's Section 9 if substantively populated. Distill the dossier's required-image item #1 (the hero candidate) into a single descriptive paragraph: subject, mood, framing, lighting cues, and explicit avoid-list cues if any.

If Section 9 is empty, generate a generic-but-honest direction based on the destination's defining visual elements as inferred from Sections 1, 3, and 4. Flag that Section 9 was empty and the direction is inferred.

### Step 8: Compose the meta_description

Maximum 160 characters. Definition-lead style. Must contain the primary keyword. For destination posts, must contain the city name. Avoid click-bait framing.

For **satellite posts**, the meta_description must contain BOTH the hub name and the satellite name, plus the frame (day or weekend). Example: "Day trip to Évora from Lisbon: Roman Temple, Capela dos Ossos, Alentejo lunch — 1h30 by train, 4–7 anchors that fit a single day."

If the natural definition-lead phrasing exceeds 160 chars, prioritize: (1) keyword inclusion, (2) city name (satellite + hub for satellite posts), (3) trip-leg framing (day/weekend for satellites; gateway/onward for hub itineraries), (4) natural readability. Cut from the back end first.

### Step 9: Assign tags

Apply the tag rules from templates v2 §"tags":

- Every post: `gateway`
- Destination posts: region tag (`europe`, `north-america`, etc.) + country tag (lowercase, hyphenated if multi-word)
- Itinerary posts: `itinerary`
- Listicle posts: `listicle`
- Treverra-promote posts: `value-prop` + concept tag
- **Satellite posts:** `satellite` + frame tag (`day-trip` or `weekend-trip`) + region tag + country tag + hub-as-tag (e.g., `lis-satellites` for satellites of Lisbon, derived from `hub_anchor.iata` lowercased + `-satellites`)

Tags should be lowercase, hyphenated, no spaces.

### Step 10: Flag internal-link candidates

Pull from the dossier's Section 8. If the section lists existing Treverra post slugs the new post should link to, encode them as `internal_link_candidates` in the brief.

If Section 8 lists *planned* posts (not yet existing), do NOT include them as internal_link_candidates. Note them in `flagged_issues` as "planned posts mentioned for future cross-linking" and move on.

If Section 8 is empty or notes "first post in this destination cluster," set `internal_link_candidates` to an empty list.

**For satellite posts**, additionally check whether a hub dossier exists in the same `output_directory` (filename pattern `{hub_slug}_research_dossier.md`). If it does, surface in `flagged_issues` as `[info]` that the hub has a coexisting hub dossier — the eventual hub post (if commissioned and published) is a strong internal-link candidate for the satellite post. Don't auto-add to `internal_link_candidates` (the hub post may not exist on the live site yet); the reviewer wires the link when both posts are live.

### Step 11: Set the multi-destination flags (when applicable)

For `gateway-primer-listicle` with sub-shape `multi-destination`:
- Set `multi_destination_caveat_required: true`
- Set `publication_date_visible: true`

For all other post types (including satellite types), both flags are `false`.

### Step 11.5: Sibling cross-brief back-edit (satellite types only)

This step runs only when the requested post type is a satellite type AND the dossier's Section 0.5 `recommended_card_types: [day_trip, weekend_trip]` (the dossier authorizes both day and weekend cards). For satellite dossiers authorizing only one frame, skip this step — set `sibling_brief_slug: null` and `sibling_status: null` in the brief output and move to Step 12.

**The mechanic** (per templates v2.1.1 §2.1 sibling-linkage rule — brief-only cross-reference):

1. **Look for an existing sibling brief on disk** in the dossier's directory. The sibling has the OTHER frame in its slug — if you're building a `satellite-day-card` brief for Évora, the sibling is `satellite-weekend-card` with a slug like `weekend-in-evora-from-lisbon_brief.md`; if you're building the weekend brief, the sibling is the day brief with a slug like `day-in-evora-from-lisbon_brief.md`. Scan the directory for files matching `*_brief.md` and parse each one's YAML frontmatter to find one with `post_type` of the opposite satellite type AND the same dossier reference (typically the same `hub_anchor.iata` and `destination_city`).

2. **If a sibling brief is found:**
   - In the brief being built (the second one), populate `sibling_brief_slug: {sibling's slug}` and `sibling_status: {sibling's current status — typically `planned` if the sibling hasn't been drafted/published yet}`.
   - **Back-edit the sibling brief**: open the sibling brief file, parse its YAML, set its `sibling_brief_slug: {this brief's slug}` and `sibling_status: planned`. Rewrite the sibling brief file. Surface the back-edit in this brief's `flagged_issues` as `[info]` so the operator knows the sibling brief was modified.

3. **If no sibling brief is found:**
   - Populate `sibling_brief_slug: null` and `sibling_status: null` in this brief.
   - Surface in `flagged_issues` as `[info]` that the dossier authorizes a sibling card type but no sibling brief exists yet — the operator may want to commission the sibling brief next to enable the deeplink.

**The dossier is NOT mutated.** Section 0.5 `sibling_card_link_target` stays `null` regardless. This preserves the dossier read-only convention; sibling linkage lives in briefs only.

**Status semantics:**
- `sibling_status: planned` — sibling brief exists but its post is not yet published. Drafter will emit the deeplink with a target slug that may not yet resolve on the live site; QA grades unresolved targets as `info` (not fail).
- `sibling_status: published` — sibling post is already live on the site. Drafter emits the deeplink; QA grades unresolved targets as `fail`.
- `sibling_status: null` — no sibling brief exists; drafter omits the deeplink sentence cleanly.

The operator (or post-import on successful publish) is responsible for flipping `sibling_status` from `planned` to `published` when the sibling post goes live. The brief-builder does not track publish state.

### Step 12: Detect tensions and contradictions

Walk through the dossier and look for internal tensions that the published post will need to handle explicitly. Common patterns:

- **Section 3 anchors that contradict Section 7 caveats.** E.g., Section 3 recommends Sandeman for port wine; Section 7 calls out Sandeman as overhyped and recommends Cockburn's instead. Flag the tension; suggest the resolution that aligns with Section 7 (since Section 7 is the editorial-honesty section).
- **Source-quality mismatches.** If a factual claim in Section 4 is sourced to a weak attribution (anonymous Tripadvisor reviews, low-authority blogs) when a stronger source likely exists, flag it for the reviewer to upgrade.
- **Audience-boundary contradictions.** If Section 1 narrowly scopes the audience (e.g., "flexible travelers booking 3–8 weeks out") and Section 3 includes a recommendation that requires last-minute booking, flag the conflict.
- **Title-count vs. anchor-count mismatches** (already covered in Step 4 but worth repeating as a tension check).
- **Time-sensitive claims that may have aged.** If the dossier dates from more than 60 days before the brief is being constructed, flag any pricing/scheduling claims for verification before publish.

**Satellite-specific tensions** (apply only to satellite post types):

- **Borderline hub-uniqueness.** If the satellite dossier's Section 0.5 `skip_verdict` is null BUT Section 11 carries a `[warning]` about borderline hub-uniqueness (the cultural draw partially duplicates the hub), surface as `warning`: "Dossier flagged borderline hub-uniqueness for {satellite} vs {hub}. The post's 'why this earns the trip' framing must lean on the specific differentiating angle, not generic 'small town charm' language. Drafter should consult dossier Section 7 for the audited differentiation."
- **All-friction transport modes.** If every entry in Section 0.5 `transport_modes` has `friction_flag: yes`, surface as `warning`: "All transport modes from {hub} to {satellite} carry friction flags. The post needs explicit framing of the logistical cost — readers should know the friction up front, not discover it mid-plan. Drafter should foreground last-transport timing and transfer complexity in the 'getting there' section."
- **Off-radar score vs. cultural draw mismatch.** If Section 0.5 `off_radar_score` is high (≥7) but Section 3 has fewer than 5 anchors, the satellite is genuinely under-covered AND under-supported. Surface as `info`: "High off-radar score with thin anchor support — the post may run honest-but-short, or the dossier may need expansion with a research_seed pointing to local-language sources."
- **Frame-anchor count mismatch.** If `satellite-day-card` brief but dossier Section 3 has >7 anchors (more than the day-frame can use), or if `satellite-weekend-card` brief but Section 3 has <8 anchors, surface as appropriate (warning if over, blocker if under).

Encode each tension in `flagged_issues` with severity (`blocker`, `warning`, or `info`) and a one-sentence recommendation for resolution.

### Step 13: Write the output file

Write to `{dossier_directory}/{slug}_brief.md`. Format:

```markdown
# Brief: {Title}

## Summary

{2-4 sentence human-readable summary: post type, target audience, the editorial angle the brief is encoding, and any major flagged issues. Written so a reviewer can scan it in 30 seconds and know whether to dig deeper.}

## Editorial direction

**Status:** skill_drafted | reviewer_approved | reviewer_revised

**Thesis:** {One sentence — what this post argues.}

**Reader outcome:** {One sentence — what the reader can do or feel after reading.}

**Voice anchor:** {1–2 sentences — the dominant tone the post should carry.}

## Flagged issues

{Numbered list. If empty, write "None — brief is clean.". Each item has severity and recommendation.}

1. **[blocker | warning | info]** {Issue description.} Recommendation: {one sentence}.

## Brief (YAML)

```yaml
{The full YAML brief matching the schema in templates v2.}
```

## Day structure (anchor-to-section mapping)

{For itinerary and satellite post types only. Map dossier anchors to specific days with brief editorial logic for each day boundary. Drafter has discretion on internal sequencing within each day, but the day-level groupings come from this section. Omit this entire section for listicle and treverra-promote post types. The shape varies by post type — see below.}

**For `gateway-primer-itinerary` (3-day or 5-day frames):**

**Day 1 — {short editorial label}.** {Anchor names and ordering logic, drawn from dossier Section 3.}

**Day 2 — {short editorial label}.** {Anchor names and ordering logic.}

**Day 3 — {short editorial label}.** {Anchor names and ordering logic.}

**For `satellite-day-card` (single day-plan, no Day N split):**

**Day plan — {short editorial label, e.g., "Roman temple, capela dos ossos, Alentejo lunch, back to Lisbon"}.** {4–7 anchor names in natural day-flow ordering: morning, mid-day meal, afternoon, evening departure prep. Single sequence, not split into Day 1/2/3.}

**For `satellite-weekend-card` (Day 1 + Day 2, NO Day 3):**

**Day 1 — {short editorial label}.** {4–6 anchors, ordered by day flow; concludes at the overnight pivot.}

**Day 2 — {short editorial label}.** {4–6 anchors, ordered by day flow; ends with the return-to-hub logistics.}

{For all post types: note any anchors that are intentionally NOT included in the day structure, with reasoning. E.g., "The Six Bridges short cruise is left as an 'if you have time' aside; Livraria Lello is handled per the dossier's calibrated-note framing — mentioned with explicit caveats, not recommended."}

## Notes for drafter

{Optional, only if there are non-YAML-shaped editorial constraints worth surfacing — e.g., "The dossier's Section 7 explicitly warns against the 'underrated' framing; drafter must avoid it. The dossier's tone-of-voice subsection warns against gatekeeping; drafter should reinforce humility in the hook." This section is freeform but should stay tight — every item should be load-bearing.}
```

## YAML schema reference

The YAML brief must match this schema (also documented at the bottom of `treverra_content_templates_v2.1.md` — that file is authoritative; this is a pointer):

```yaml
post_type: gateway-primer-itinerary
sub_shape: null
title: "..."
slug: "..."
destination_iata: OPO
destination_city: Porto
destination_country: Portugal
destination_region: europe
related_destinations:
  - LIS
target_keywords:
  primary: "..."
  secondary:
    - "..."
length_floor: 1800
voice_notes_applied: true
sections:
  - hook
  - why_porto_as_gateway
  - flight_cta_entry
  - day_1
  - day_2
  - day_3
  - onward_to_lisbon
  - flight_cta_onward
  - practical_notes
  - faq
treverra_hook_required: true
faqs_seed:
  - "..."
hero_image_direction: "..."
meta_description: "..."
tags:
  - gateway
  - itinerary
  - europe
  - portugal
internal_link_candidates: []
multi_destination_caveat_required: false
publication_date_visible: false
```

For `treverra-promote` posts, fields like `destination_iata`, `destination_city`, `destination_country`, and `destination_region` may be `null` (definitional concept posts) or carry the comparison subjects' info (comparative posts about specific destinations).

**For satellite post types**, the brief uses the schema above with these additions and differences (mirrors templates v2.1.1 "Satellite brief extension"):

```yaml
post_type: satellite-day-card  # or satellite-weekend-card
sub_shape: null
title: "A day in Évora from Lisbon"
slug: day-in-evora-from-lisbon
# Brief's destination_iata = hub IATA for satellite briefs (Phase G primary-first contract;
# for satellites, the hub IS the primary destination from the flight perspective)
destination_iata: LIS  # hub IATA, NOT satellite IATA
destination_city: Évora  # satellite name (carried through title/slug/body/tags)
destination_country: Portugal
destination_region: europe
hub_anchor:  # NEW satellite-specific — drafter uses for voice anchor
  name: Lisbon
  iata: LIS
  country: Portugal
satellite_frame: day_trip  # or weekend_trip — matches the post_type
transport_primary_mode:  # mirrored from dossier §0.5 transport_modes[0] (lowest friction)
  mode: rail
  operator: CP Comboios de Portugal
  duration: "1h30"
  cost_band: "€20–€25 round-trip"
  source: "(CP.PT, May 2026)"
season_windows:  # passed through from dossier §0.5 for drafter context
  - name: Festa de São João
    range: "June 23–24"
    effect: "Town fills with regional visitors; lodging tight; book 2–3 weeks ahead"
sibling_brief_slug: null  # populated by Step 11.5 cross-brief back-edit when sibling exists
sibling_status: null  # planned | published | null — drives QA's sibling deeplink grading
dossier_signals:  # advisory pass-through from dossier §0.5
  off_radar_score: 6
length_floor: 1400  # satellite-day-card; 1800 for satellite-weekend-card
sections:  # satellite section archetype — no "onward_to_*" section, no body "faq" section
  - hook
  - why_evora_from_lisbon
  - flight_cta_to_hub
  - getting_there_from_lisbon
  - day_plan  # single H2 for day card; replaced by day_1 + where_to_stay_overnight + day_2 for weekend card
  - back_to_lisbon  # sibling deeplink fires here when sibling_brief_slug populated
  - practical_notes
treverra_hook_required: false  # satellite voice anchor enforced instead
satellite_voice_anchor_required: true  # mandatory framing per templates v2.1.1 Type 4
faqs_seed:  # 3–5 for day card; 4–6 for weekend card
  - "Can I do Évora as a day trip from Lisbon?"
  - "Is it worth staying overnight in Évora?"
hero_image_direction: "..."
meta_description: "..."
tags:
  - gateway
  - satellite
  - day-trip  # or weekend-trip
  - europe
  - portugal
  - lis-satellites
internal_link_candidates: []
multi_destination_caveat_required: false
publication_date_visible: false
```

## Voice and tone notes for the skill itself

Read `references/voice-and-tone.md` for the canonical principles.

## Examples

### Example 1: gateway-primer-itinerary for Porto

**User invocation:**
> Build me a brief for a 3-day Porto itinerary post. Dossier is at ~/treverra-skills/working/porto_research_dossier.md. Templates are at ~/treverra-skills/templates/treverra_content_templates_v2.1.md. Primary keyword: "3 days in porto". Secondary: ["porto itinerary", "porto stopover", "portugal trip plan"].

**Skill behavior:**
1. Read the templates file fully.
2. Read the dossier file fully.
3. Validate dossier sections 0, 1, 2, 3, 4, 6 are populated. (They are.)
4. Construct title: "3 days in Porto: a perfect Portugal starter"
5. Generate slug: `3-days-porto-portugal-starter`
6. Set length floor: 1800
7. Build section list: hook, why_porto_as_gateway, flight_cta_entry, day_1, day_2, day_3, onward_to_lisbon, flight_cta_onward, practical_notes, faq
8. Pick 4–6 FAQs from dossier Section 6 — prioritize logistics-and-comparison questions like "Is 3 days enough for Porto?", "How do I get from Porto to Lisbon?", "Is Porto cheaper to fly into than Lisbon?", "Can I do a day trip to the Douro Valley from Porto?"
9. Generate editorial direction from dossier Sections 1 and 7. Thesis example: "Flexible North American travelers leave $200+ on the table by defaulting to Lisbon when Porto delivers the same Portugal trip cheaper, calmer, and with a better onward connection." Reader outcome example: "The reader can plan a Porto-led Portugal trip the same evening, including booking window, anchor stops, and the onward train to Lisbon." Voice anchor example: "Confident and specific. Owned, not hedged. Honest about the audience boundary (flexible travelers booking 3–8 weeks out). No gatekeeping — many readers will see Ribeira before Bonfim, and that's expected." Mark `direction_status: skill_drafted`.
10. Compose hero image direction from dossier Section 9 item #1 (the Ribeira-from-the-Dom-Luís-upper-deck hero).
11. Compose meta_description (under 160 chars), e.g., "Plan a 3-day Porto stopover with this Portugal-starter itinerary, including onward connections to Lisbon by Alfa Pendular train."
12. Tags: gateway, itinerary, europe, portugal
13. Internal link candidates: empty (Section 8 lists only planned posts).
14. Multi-destination flags: false.
15. Walk Sections 3 and 7 for tensions. Note that Sandeman appears in Section 3 with explicit "skip if you've seen it everywhere" framing — this is consistent with Section 7's caveat, so no conflict to flag. Note Section 7's "no longer underrated" reframe and surface it as an editorial constraint in the notes-for-drafter section.
16. Generate day structure section: Day 1 = central spine slowed down (São Bento azulejos early, Clérigos with night-pass framing, Bolhão, Ribeira at sunset). Day 2 = cross the river then locals' Porto (Vila Nova de Gaia port lodge — explicitly skip Sandeman per Section 3, then Bonfim/Cedofeita, optional Foz). Day 3 = Douro Valley day trip + Matosinhos lunch on a non-departure day. Note Six Bridges cruise as "if you have time" aside; Livraria Lello per calibrated-note framing.
17. Write to `~/treverra-skills/working/3-days-porto-portugal-starter_brief.md`.

### Example 2: gateway-primer-listicle multi-destination

**User invocation:**
> Build a brief for a Top 7 European gateways under $400 listicle post.

**Skill behavior:**
1. Detect that no dossier path was provided. Ask the user for the dossier path before proceeding.
2. Detect that this is a multi-destination listicle. Set `multi_destination_caveat_required: true` and `publication_date_visible: true` once the dossier is provided.
3. Validate the dossier covers all 7 destinations Section 3 anchor-style.
4. If only 5 destinations are covered, flag as blocker: "Title says Top 7 but dossier covers 5 destinations. Either expand the dossier to cover 2 more, or rescope the title to Top 5."
5. Proceed with whatever the dossier supports, surfacing the gap.

### Example 3: satellite-day-card for Évora (first brief in a future sibling pair)

**User invocation:**
> Build a brief for a satellite-day-card on Évora. Dossier at ~/treverra-skills/working/evora_satellite_dossier.md. Templates at ~/treverra-skills/templates/treverra_content_templates_v2.1.md. Primary keyword: "day trip evora from lisbon". Secondary: ["evora day trip", "lisbon to evora", "evora in a day"].

**Skill behavior:**
1. Read templates v2.1.1 fully (Type 4 satellite spec picked up).
2. Read the Évora satellite dossier fully. Detect Section 0.5 → satellite dossier. Parse Section 0.5: `hub_anchor: {name: Lisbon, iata: LIS}`, `recommended_card_types: [day_trip, weekend_trip]`, `skip_verdict: null`.
3. Validate: post_type `satellite-day-card` matches dossier kind ✓; `day_trip` is in `recommended_card_types` ✓; no skip verdict ✓. Required sections 0, 0.5, 1, 2, 3, 4, 6 all populated. Section 1 reads "The satellite story" — accepted under variant. Section 2 reads "Transport from hub to satellite" — accepted under variant.
4. Title: "A day in Évora from Lisbon". Slug: `day-in-evora-from-lisbon`.
5. Length floor: 1,400 (satellite-day-card).
6. Sections: `[hook, why_evora_from_lisbon, flight_cta_to_hub, getting_there_from_lisbon, day_plan, back_to_lisbon, practical_notes]`. Dossier Section 3 has 10 anchors; day frame uses 4–7. Brief notes 4 dropped anchors (the weekend frame would pick up the remaining 5–6).
7. FAQs: 3–5 from Section 6 (`satellite-day-card` floor). Seeded: "Can I do Évora as a day trip from Lisbon?", "Best way to get from Lisbon to Évora?", "Is one day enough for Évora?".
8. Editorial direction: thesis from Section 1 (why Évora earns a day from Lisbon — Roman Temple + Capela dos Ossos + Alentejo cuisine, distinct from Lisbon's profile); reader outcome (operational: reader can plan an Évora day trip the same evening); voice anchor fixed: "you're flying into Lisbon — here's why Évora earns a day."
9. Hero image direction from dossier §9 #1.
10. meta_description: "Day trip to Évora from Lisbon: Roman Temple, Capela dos Ossos, Alentejo lunch — 1h30 by train, 4–7 anchors that fit a single day." (under 160 chars).
11. Tags: `[gateway, satellite, day-trip, europe, portugal, lis-satellites]`.
12. Internal-link candidates: empty; flag `[info]` that a Lisbon hub dossier coexists at `lisbon_research_dossier.md` (eventual Lisbon post is a strong cross-link candidate when both are live).
13. Multi-destination flags: false.
14. Step 11.5 sibling check: scan dossier directory for `weekend-in-evora-from-lisbon_brief.md` — not found. Set `sibling_brief_slug: null`, `sibling_status: null`. Surface `[info]`: "Dossier authorizes both day and weekend cards (`recommended_card_types: [day_trip, weekend_trip]`) but no sibling weekend brief exists yet — commission the weekend brief next to enable the deeplink."
15. Tensions: borderline hub-uniqueness check passes (Section 11 has no warning). All transport modes have `friction_flag: no`. No tensions raised.
16. Compose YAML with hub_anchor, satellite_frame, transport_primary_mode, season_windows, sibling_brief_slug=null, dossier_signals.off_radar_score=6, etc.
17. Day structure section: single "Day plan" block with 4–7 anchors in day-flow ordering, plus a "Anchors not in this frame" note pointing to the 5–6 anchors the weekend brief will pick up.
18. Write to `~/treverra-skills/working/day-in-evora-from-lisbon_brief.md`.

### Example 4: satellite-weekend-card for Évora (sibling cross-brief back-edit fires)

**User invocation (assumes Example 3 has already run):**
> Build a brief for a satellite-weekend-card on Évora. Dossier at ~/treverra-skills/working/evora_satellite_dossier.md. Templates at ~/treverra-skills/templates/treverra_content_templates_v2.1.md. Primary keyword: "weekend in evora from lisbon". Secondary: ["evora weekend", "lisbon to evora 2 days", "alentejo wine weekend"].

**Skill behavior:**
1. Read templates and dossier. Same dossier as Example 3; detect satellite kind; validate weekend_trip in recommended_card_types.
2. Steps 2–10 as in Example 3 but for the weekend frame: title "A weekend in Évora from Lisbon", slug `weekend-in-evora-from-lisbon`, length_floor 1800, sections include `day_1 + where_to_stay_overnight + day_2` (no day_3), FAQ count 4–6, voice anchor "you're flying into Lisbon — here's why Évora earns a weekend."
3. **Step 11.5 sibling check fires.** Scan dossier directory; find `day-in-evora-from-lisbon_brief.md` (Example 3's output).
   - In THIS brief: set `sibling_brief_slug: day-in-evora-from-lisbon`, `sibling_status: planned`.
   - **Back-edit** the day brief: open `day-in-evora-from-lisbon_brief.md`, parse YAML, set `sibling_brief_slug: weekend-in-evora-from-lisbon`, `sibling_status: planned`, rewrite the file.
   - Surface in this brief's `flagged_issues` as `[info]`: "Sibling cross-brief back-edit fired: updated `day-in-evora-from-lisbon_brief.md` to point at this brief (`weekend-in-evora-from-lisbon`). Both briefs now carry sibling references with `sibling_status: planned`. The deeplinks will be operational once both posts are published."
4. Day structure section: Day 1 (4–6 anchors) + "Where to stay overnight" (1 paragraph, 2-night cap noted) + Day 2 (4–6 anchors). 8–12 total anchors.
5. Write to `~/treverra-skills/working/weekend-in-evora-from-lisbon_brief.md`.

The operator now has two sibling-linked briefs; commissioning both to drafter produces two posts that deeplink each other.

### Example 5: skip-verdict satellite dossier (hard abort)

**User invocation:**
> Build a brief for a satellite-day-card on Cascais. Dossier at ~/treverra-skills/working/cascais_satellite_dossier.md.

**Skill behavior:**
1. Read templates and dossier. Detect satellite kind. Parse Section 0.5: `skip_verdict: {criterion: "1 and 3", reason: "...", disposition: "skip"}`, `recommended_card_types: []`.
2. **Step 1 dossier-kind / skip-verdict validation aborts** with blocker: "Satellite dossier carries a skip verdict — the upstream `satellite-researcher` skill recommended against commissioning a card. Skip reason: Coastal/seafood/beach experience duplicates Lisbon coast offering; cultural distinctness insufficient for excursion framing; logistically more of a Lisbon-extension than a satellite. To proceed anyway, clear `skip_verdict` and set `recommended_card_types` in the dossier first (editorial override)."
3. No brief written. Operator sees the abort message and either accepts the upstream recommendation or clears the dossier's skip verdict to proceed.

## Reference files

When implemented, this skill folder may include:

- `examples/porto_brief_example.md` — a hand-authored reference brief for Porto (built once during initial validation, kept as a few-shot anchor)

These are optional bundled resources. The skill works without them but reads them when present.
