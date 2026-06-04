---
name: editorial-planner
description: Enumerate post idea cards from a destination or satellite research dossier (3–12 cards from hub dossiers; 1–3 from satellite dossiers gated by `recommended_card_types`), each carrying editorial direction (thesis, reader outcome, voice anchor, hook seed) and metadata for downstream brief-building. Use this skill whenever the user wants to plan, scope, or enumerate posts from a dossier — whether they say "plan posts for the Porto dossier," "what posts can this dossier support," "produce idea cards," "scope the editorial fan-out," or anything similar. Also use when the user has a destination or satellite dossier and asks "what should I write next" or references Treverra's content engine pipeline. The skill consumes a dossier (hub or satellite, plus optionally keyword-research-extractor output) and produces a single markdown file of idea cards that the reviewer approves before commissioning to post-brief-builder.
---

# Editorial Planner

## What this skill does

This skill enumerates the post ideas a research dossier can support. A single hub dossier can feed 5–8+ distinct posts — a 3-day itinerary, a 5-day itinerary, a top-N listicle, a comparative post against a peer destination, a definitional `treverra-promote` post that uses the destination as a concrete example, and so on. A satellite dossier feeds 1–3 posts (typically 1 or 2 — a day card, a weekend card, or both). Without this enumeration step, the dossier-to-post relationship is implicit: brief-builder gets invoked once per dossier and the latent posts are silently discarded. This skill makes the fan-out visible and reviewable.

**Two dossier kinds.** The skill consumes either a **hub research dossier** (from `destination-researcher`) or a **satellite research dossier** (from `satellite-researcher`). It detects the dossier kind by the presence of a **Section 0.5 — Satellite metadata** block at the top of the dossier and branches accordingly:

- **Hub dossiers** fan out to 3–12 cards across the post-type catalog (itinerary, listicle, treverra-promote shapes).
- **Satellite dossiers** fan out to 1–3 cards (satellite-day-card and/or satellite-weekend-card), gated by the dossier's Section 0.5 `recommended_card_types` field — `[day_trip]`, `[weekend_trip]`, or `[day_trip, weekend_trip]`. When `recommended_card_types: []` (skip verdict in the dossier), the skill emits zero cards and a planner-level info flag explaining why. `treverra-promote` cards are not produced from satellite dossiers — satellite posts don't carry gateway thesis and don't fit the treverra-promote shapes.

The skill produces **idea cards** — structured proposals for discrete posts. Each card carries:

- The editorial direction the post will execute (thesis, reader outcome, voice anchor, gateway hook seed)
- The dossier sections the post leans on
- A proposed title, slug, post type, sub-shape, target keywords, and length floor pointer
- A `commercial_relevance_notes` field for the planner's qualitative read of search interest, plus an `opportunity_estimate` populated only when `keyword-research-extractor` data is supplied
- Dependencies on other cards or other dossiers
- A `direction_status` field (default `skill_drafted`) that flips to `reviewer_approved` when the reviewer commissions the card to brief-builder
- A `flagged_issues` block surfacing concerns the planner noticed

The reviewer approves cards manually (in v1) before brief-builder consumes them.

The skill consumes:
- A **destination research dossier** (markdown file matching `destination_research_dossier_template.md`)
- **`treverra_content_templates_v2.1.md`** — the canonical rules document; the planner consults it for post-type catalog, length floors, sub-shape rules, and the brief schema fields cards must align with
- **(Optional) keyword-research-extractor CSV output** — when supplied, populates the `opportunity_estimate` field on each card; when absent, only `commercial_relevance_notes` is populated

The skill produces:
- A single markdown file at `{dossier_directory}/{dossier_slug}_cards.md` containing a human-readable summary, a planner-level `flagged_issues` block, and one card per post idea (each card containing a YAML block followed by a short prose rationale)

## What this skill does NOT do

- It does NOT ask the user mid-run for clarification. The skill must be headless-compatible — Phase 2 Cowork orchestration runs without a user in the session. Missing inputs that are hard-required cause an abort with a one-line report; missing inputs that are soft-required surface in `flagged_issues` and the skill proceeds.
- It does NOT rate cards as "high-quality" or rank them as "must-build." Producer-auditor separation: the planner enumerates and surfaces concerns; the reviewer judges which cards survive. A planner that filters its own output is rationalizing.
- It does NOT recommend a publishing sequence. The `dependencies` field on each card carries partial-order signal; the reviewer sequences with full context the planner doesn't have (existing post inventory, content calendar, seasonal timing).
- It does NOT invent post angles the dossier doesn't support. If the dossier is thin in a section that would unlock additional cards, the planner stops at what's supported and flags the gap.
- It does NOT produce a brief. That's brief-builder's job. Cards are pointers to briefs that don't exist yet; brief-builder consumes a single approved card and produces the brief.
- It does NOT write to the production database, push to GitHub, or perform any side-effect outside writing the output file.

## Inputs the skill expects

The user invokes this skill with:

1. **Path to the dossier** — absolute or relative path to a markdown file. Accepts either a hub dossier (matching `destination_research_dossier_template.md`) or a satellite dossier (same template plus Section 0.5 — Satellite metadata). The skill detects the kind at read time. **Hard-required.** If absent, abort with a one-line report.
2. **Path to `treverra_content_templates_v2.1.md`** — required. The skill consults this file for post-type catalog, length floors, sub-shape rules, and brief schema fields. If not provided, look in the dossier's parent directory and parent-of-parent directory before treating as absent. If still absent, abort with a one-line report.
3. **(Optional) Path to keyword-research-extractor CSV output** — when supplied, used to populate `opportunity_estimate` on each card. Format: a CSV with columns the planner can map to candidate keywords (typical: `keyword`, `monthly_searches`, `competition`). When absent, the field is left null and only `commercial_relevance_notes` is populated.

If the dossier path or templates path is missing, the skill aborts with a one-line report. The user re-invokes with the missing input. **No interactive prompts mid-run.**

The dossier tells the planner what's true. The templates tell the planner what's allowed. The keyword data (when present) tells the planner what's searched.

## Required reading before producing cards

Read these files in this order:

1. **`treverra_content_templates_v2.1.md`** — read fully. Pay especially close attention to:
   - The four post types and their length floors (the catalog of card shapes the planner can propose: `gateway-primer-itinerary`, `gateway-primer-listicle`, `treverra-promote`, plus satellite types `satellite-day-card` and `satellite-weekend-card`)
   - Sub-shape rules: `gateway-primer-listicle` (single-destination | multi-destination); `treverra-promote` (definitional | comparative); satellite types take no sub_shape
   - The Treverra gateway hook requirements (apply to non-satellite cards; every gateway-card's `gateway_thesis_seed` must satisfy them) AND the satellite voice anchor requirements (apply to satellite cards; satellite cards use the voice anchor "you're flying into {hub} — here's why {satellite} earns a day/weekend" in place of the gateway hook)
   - The brief schema, including the satellite brief extension (cards must populate fields brief-builder will need; no translation step)
2. **The dossier** at the user-specified path — read fully. The dossier is the source of every post angle the planner proposes. **Detect the dossier kind on read** by looking for a `## 0.5 Satellite metadata` section near the top of the dossier; if present, the dossier is a satellite dossier and the planner parses Section 0.5 (`hub_anchor`, `off_radar_score`, `transport_modes`, `recommended_card_types`, `season_windows`, `skip_verdict`) into memory before walking the rest of the dossier.
3. **(If supplied) The keyword CSV** — read fully. Map keyword rows to candidate target keywords on cards.

Do not start producing cards until templates v2 and the dossier have been read fully. Do not partially read either and proceed from a summary.

**Independence from existing briefs.** If briefs from earlier `post-brief-builder` runs already exist for this dossier (e.g., `{slug}_brief.md` files in the dossier's directory), the planner does NOT read them and does NOT conform to their editorial direction. The planner produces cards from the dossier independently every run. This is intentional: a planner that conforms to existing briefs would silently propagate any limitations of those earlier runs and would foreclose the possibility of the planner finding a stronger angle than the manual scope-out reached. If the planner's output diverges from an existing brief on the same dossier, that's a signal for the reviewer to reconcile, not a defect for the planner to suppress. The reviewer either accepts the planner's reading (updating the brief), accepts the existing brief (overriding the card with `direction_status: reviewer_revised`), or treats the divergence as evidence to revisit the dossier itself.

## Construction workflow

Follow these steps in order. Do not skip steps. Do not reorder.

### Step 1: Validate the dossier, detect its kind, and assess density

Walk the dossier. First detect the **dossier kind** by checking for a `## 0.5 Satellite metadata` section near the top:

- **No Section 0.5 → hub dossier.** Apply the standard hub validation: confirm sections 0, 1, 3, 4, and 6 are substantively populated. Section 1 header may read "Gateway story" (the standard hub framing).
- **Section 0.5 present → satellite dossier.** Apply satellite validation: confirm sections 0, 0.5, 1, 3, 4, and 6 are substantively populated. Section 1 header may read "The satellite story" (the satellite framing) instead of "Gateway story" — accept both. Section 2 header may read "Transport from hub to satellite" instead of "Onward connections" — accept both. Parse Section 0.5 fields into memory (`hub_anchor`, `off_radar_score`, `transport_modes`, `recommended_card_types`, `season_windows`, `skip_verdict`).

A "substantively populated" section is one with non-trivial content beyond template placeholders. Section with only `[Write 250-500 words here.]` style placeholders is treated as missing.

If required sections are missing or placeholder-only for the detected kind, abort with a one-line report: "Dossier missing required section(s): [list]. Cannot enumerate cards without these." This is a hard-required input gate, not a soft flag.

**Skip-verdict short-circuit (satellite dossiers only).** If a satellite dossier's Section 0.5 has `recommended_card_types: []` AND `skip_verdict` populated, the planner does NOT enumerate cards. Skip Step 2 and Step 3, write the output file per Step 7 with **zero cards**, a planner-level `[info]` flag noting "Satellite dossier carried a skip verdict — no cards commissioned. Skip reason: {skip_verdict.reason}.", and an empty "Cards" section. The `<3 cards` firm-warning floor from Step 3 does NOT fire on skip-verdict satellite dossiers; the floor is a hub-dossier check and is suppressed for satellite types regardless.

If sections are present but thin (e.g., Section 3 has only 4 anchors when typical is 8–12 for hub dossiers, or fewer than the satellite-frame target for satellite dossiers), note the density for use in Step 2 and surface it in the planner-level `flagged_issues`.

### Step 2: Enumerate candidate cards across post types

**Branch on dossier kind first.**

- **Hub dossier** → enumerate across the hub post-type catalog below (itinerary, listicle, treverra-promote shapes). The planner draws from these patterns; not every hub dossier produces cards in every category, and that's expected.
- **Satellite dossier** → skip the hub catalog entirely. Enumerate from the **Satellite cards** patterns below, gated by Section 0.5 `recommended_card_types`. Satellite dossiers do NOT produce itinerary, listicle, or treverra-promote cards.

#### Hub-dossier card patterns

**`gateway-primer-itinerary` cards** — typically 1–3 per dossier:
- 3-day itinerary (the canonical shape)
- 5-day itinerary (when the dossier supports a longer trip with day trips and onward day-buffer logistics)
- Other day counts only when the dossier explicitly supports them (e.g., a "weekend in {city}" 2-day shape if Section 1 frames it that way)

**`gateway-primer-listicle` (single-destination) cards** — typically 1–2 per dossier:
- "Top N things to do in {city} on a {N}-day stopover" — N proposed based on Section 3 anchor density (5, 7, 10, or 12 read most natural; pick the closest match to the anchor count)
- "{N} reasons to fly into {city} instead of {expensive_alternative}" — only when Section 1 establishes a specific expensive alternative and Section 7 audits the framing
- "Best day trips from {city}" — only when Section 3 has 2+ day-trip-type anchors

**`gateway-primer-listicle` (multi-destination) cards** — typically 0–1 per dossier:
- A multi-destination listicle is genuinely multi-dossier work. From a single dossier, the planner can propose this card only as a stub flagged with `dossier_dependency: requires_additional_destination_dossiers` — the reviewer commissions only after the supporting dossiers exist.

**`treverra-promote` (definitional) cards** — typically 0–1 per dossier:
- "What is {concept}? A traveler's guide" using the dossier's destination as a worked example
- Default expectation per locked decision #8: the strongest treverra-promote posts come from their own concept dossier. The planner proposes a definitional card from a destination dossier only when the dossier surfaces a clear conceptual angle (e.g., dossier Section 1 makes a strong gateway-flying argument with specific savings numbers). Card ships with `dossier_dependency: requires_concept_dossier_or_repurpose_acknowledgment` in `flagged_issues`.

**`treverra-promote` (comparative) cards** — typically 0–2 per dossier:
- "{Destination} vs. {peer destination}: which is the better gateway for {region}?" — proposes the comparison; ships with `dossier_dependency: requires_{peer}_dossier`.
- "Cached vs. live flight prices: what 'from $X' actually means" or similar concept-level comparisons — only when the dossier surfaces a clear angle. Same concept-dossier flag as definitional.

#### Satellite-dossier card patterns

Satellite cards are gated by Section 0.5 `recommended_card_types`. The planner proposes exactly the cards the dossier authorizes — no fewer (don't omit an authorized card), no more (don't propose a satellite type the dossier didn't authorize).

**`satellite-day-card`** — proposed when `recommended_card_types` contains `day_trip`:
- One canonical day-frame card per dossier (4–7 anchors, single H2 day plan, FlightCTA to the hub IATA). Voice anchor: "you're flying into {hub} — here's why {satellite} earns a day."
- Themed variants (e.g., a wine-focused day-frame as a second card) are allowed ONLY when Section 3 has 8+ anchors that cleanly split into two distinct themes. Otherwise the single canonical day card is the right output. The planner does NOT pad a satellite dossier with multiple day cards on the same satellite.

**`satellite-weekend-card`** — proposed when `recommended_card_types` contains `weekend_trip`:
- One canonical 2-day-frame card per dossier (8–12 anchors across Day 1 + Day 2, capped at 2 nights — never 3, since 3+ nights is hub-dossier territory; FlightCTA to the hub IATA). Voice anchor: "you're flying into {hub} — here's why {satellite} earns a weekend."

**Sibling-eligible pairing.** When `recommended_card_types: [day_trip, weekend_trip]`, the planner proposes BOTH cards — a day card AND a weekend card — and sets `sibling_card_id` on each card pointing to the other's `card_id`. `post-brief-builder` reads `sibling_card_id` at commission time to populate `sibling_brief_slug` on each brief (the cross-brief back-edit mechanic per templates v2.1.1). When `recommended_card_types` is a single-element list, `sibling_card_id: null` on the produced card.

**No treverra-promote cards from satellite dossiers.** The satellite voice anchor cuts against the gateway / treverra-promote shapes — satellites don't carry gateway thesis. If a satellite dossier surfaces a treverra-promote-eligible angle (e.g., a specific TAP routing pattern noted in Section 11), it surfaces in the "Angles surfaced but not commission-ready" appendix per Step 7, not as a satellite card.

**Dossier-support bar for treverra-promote cards** (hub dossiers only). A treverra-promote card ships only when the dossier substantively supports the **concrete-example layer** of the post — at minimum 1–2 sections of dossier material that map onto what the post will cover in its "How it works" or "How Treverra fits" sections. A treverra-promote card cannot ship from a single-paragraph mention. One-paragraph mentions are topic seeds, not card-supporting layers; shipping a card from one would force drafter to invent the bulk of the post's concrete-example content, violating the no-invention rule.

When a treverra-promote angle is real but under-supported (the dossier mentions it credibly, but the concrete-example layer is missing), do NOT ship it as a card. Instead, surface it in the cards file's "Angles surfaced but not commission-ready" appendix (see Step 7) with a one-line note on the angle and what dossier expansion would unlock the card. This keeps the angle visible to the reviewer for future research-cycle planning without misrepresenting the planner's output.

This standard applies only to treverra-promote cards. Itinerary and listicle cards have their own thinness checks (anchor count, factual-anchor density) that don't translate cleanly to concept-style content.

The planner does NOT pad to hit a card count target. If the dossier supports 4 strong cards and 2 borderline cards, the planner proposes 6 and surfaces the borderline cards' weakness in their individual `flagged_issues`. If the dossier supports only 3 cards substantively, the planner proposes 3 and surfaces the density observation in the planner-level `flagged_issues`.

### Step 3: Apply card-count thresholds

Count the proposed cards. The thresholds branch on dossier kind.

**Hub-dossier thresholds:**

- **< 3 cards:** firm warning. Planner-level flag: "Dossier produced only {N} cards; this is below the soft floor of 3. The dossier may be too thin to be productive — consider expanding Sections 1, 3, or 7 before commissioning briefs."
- **= 3 cards:** soft warning. Planner-level flag: "Dossier produced 3 cards (at the soft floor). Consider whether the destination has more angles than the dossier surfaced before commissioning."
- **4–12 cards:** no flag. Normal range.
- **≥ 13 cards:** firm warning with split recommendation. Planner-level flag: "Dossier produced {N} cards, above the soft ceiling of 12. The destination may be over-promising what one dossier can support — consider splitting (e.g., {city}-the-city vs. {wider region}-the-region) into separate dossiers."

**Satellite-dossier thresholds:**

- **0 cards (skip verdict):** no count-based flag. The Step 1 skip-verdict short-circuit already wrote a planner-level `[info]` flag explaining the skip; do not add a duplicate warning here.
- **1 card:** no flag. Single-card output is normal for `recommended_card_types: [day_trip]` or `[weekend_trip]`.
- **2 cards (sibling pair):** no flag. Expected for `recommended_card_types: [day_trip, weekend_trip]`. The planner verifies `sibling_card_id` is populated on both cards before proceeding.
- **3 cards:** soft warning ONLY if the third card is a themed variant (e.g., a wine-focused day variant added to the canonical day card + weekend card). Planner-level flag: "Satellite dossier produced 3 cards including a themed day variant. Confirm the variant earns its own card (Section 3 supports two distinct day themes) before commissioning."
- **≥ 4 cards:** firm warning. Planner-level flag: "Satellite dossier produced {N} cards — above the satellite norm of 1–2 (occasionally 3). The planner may have over-enumerated; review whether the variants collapse to the canonical day/weekend pair."

The hub-dossier `<3 cards` firm-warning floor does NOT fire on satellite dossiers (a 1-card satellite output is correct, not deficient). The thresholds gate flagging, not output. The cards still produce. The reviewer decides whether to commission, defer, or revise the dossier.

### Step 4: Populate each card

For each card identified in Step 2, populate the schema. The card YAML block lives inside the markdown output (Step 7); this step focuses on field-by-field derivation.

**`card_id`** — kebab-case, unique within the dossier output. Format: `{dossier_slug}-card-{NN}` where NN is a zero-padded sequence (01, 02, …). Stable across runs of the same dossier where possible.

**`proposed_title`** — match the title patterns in templates v2 for the chosen post type. Pull the destination/concept name from the dossier; choose the pattern that best matches the angle the card embodies. Listicle titles include the proposed N.

**`proposed_slug`** — kebab-case, max 60 characters, derived from the title. Strip articles (a, the, of) where it doesn't hurt readability. Listicle slugs include the number.

**`post_type`** — `gateway-primer-itinerary | gateway-primer-listicle | treverra-promote | satellite-day-card | satellite-weekend-card`. Satellite types are produced only from satellite dossiers.

**`sub_shape`** — required for listicles (`single-destination | multi-destination`) and treverra-promote (`definitional | comparative`); `null` for itineraries and satellite types.

**`thesis`** — one sentence. The post's argument. Pull primarily from dossier Section 1 (gateway story), sharpened by Section 7 (audited caveats). When Section 7 contradicts Section 1, prefer the Section 7 framing — it's the editorially honest version. The thesis is a position, not a description: "Flexible North American travelers leave $200+ on the table by defaulting to Lisbon" is a thesis; "A 3-day Porto itinerary" is a description. **Two cards on the same destination must have substantively distinct theses** — if the planner can't articulate distinct theses, the cards probably collapse to one.

**Thesis distinctness rule for adjacent cards.** When two cards on the same dossier have adjacent theses (e.g., a 3-day itinerary and a 5-day itinerary; a reasons-listicle and a comparative treverra-promote both arguing Porto-over-Lisbon), the planner writes the theses to **maximize their distinctness, not minimize it**. Each card should claim the strongest version of its own argument — concrete, specific, anchored in different dossier material if possible. Hedged or overlapping theses produce posts that read like the same post written twice. If even the maximally-distinct versions are still substantively the same, the planner collapses the two cards into one and surfaces the distinctness considered-and-rejected in the surviving card's `commercial_relevance_notes`.

**`reader_outcome`** — one sentence. What the reader can do or feel after reading. Operational, not aspirational. "The reader can plan a Porto-led Portugal trip the same evening" is operational; "The reader will love Porto" is aspirational and useless.

**`voice_anchor`** — short phrase. The dominant tone the post should carry. **For non-satellite cards:** pull from dossier Section 7's tone-related guidance when present (e.g., "no gatekeeping," "owned not hedged," "honest about boundaries"). When Section 7 doesn't surface explicit tone guidance, infer from the dossier's voice. **For satellite cards:** the voice anchor is fixed by the satellite voice anchor convention — set to "you're flying into {hub} — here's why {satellite} earns a day/weekend" with `{hub}` from Section 0.5 `hub_anchor.name`, `{satellite}` from the dossier's destination, and `day`/`weekend` matching the card's frame. Section 7 tone guidance, when present, refines but does not replace this anchor.

**`gateway_thesis_seed`** — one sentence. The hook angle the post will fire in its first 150 words. Distinct from `thesis` — the thesis is the post's argument; the seed is the specific opening hook line. **For non-satellite cards:** the gateway-framing line, pulled from dossier Section 1. Two itinerary cards on the same destination must have distinct seeds (e.g., 3-day Porto opens "cheapest way into Portugal from North America"; 5-day Porto opens "the gateway value extends beyond Portugal once you see what flies out of OPO"). **For satellite cards:** the satellite voice anchor *is* the hook seed — the field carries the same "you're flying into {hub} — here's why {satellite} earns a day/weekend" line, optionally sharpened with one or two words of the satellite's specific draw from Section 1 (e.g., "you're flying into Lisbon — here's why Évora earns a day for the Roman Temple and Alentejo cuisine"). The field name retains `gateway_thesis_seed` for downstream contract compatibility; brief-builder reads it as the hook seed regardless of post type.

**`dossier_sections_leaned_on`** — list of section numbers from the dossier the post will draw on most heavily. For a 3-day itinerary, typically [0, 1, 2, 3, 4, 6]. For a comparative treverra-promote, typically [0, 1, 4, 6, 7]. **For satellite cards:** typically [0, 0.5, 1, 2, 3, 4, 6] — Section 0.5 carries hub_anchor, transport_modes, recommended_card_types, and season_windows that the drafter consumes. Match the required-sections table in `post-brief-builder/SKILL.md` Step 1.

**`target_keywords_proposed`** — list of 1–3 candidate keywords. Drawn from the dossier's most prominent search-relevant phrasing and the title pattern. Mark as proposed; the reviewer (or `keyword-research-extractor` once it exists) refines. When keyword CSV input was supplied to the planner, pull candidate keywords from the CSV's highest-relevance rows for this card's topic.

**`length_floor_proposed`** — pointer to the floor in templates v2. `gateway-primer-itinerary`: 1800. `gateway-primer-listicle (single)`: 1400. `gateway-primer-listicle (multi)`: 1800. `treverra-promote (definitional)`: 1200. `treverra-promote (comparative)`: 1800. `satellite-day-card`: 1400. `satellite-weekend-card`: 1800. Never invented; never overridden.

**`opportunity_estimate`** — populated ONLY when keyword CSV was supplied. Schema: `{level: high | medium | low, justification: "..."}`. Justification cites specific CSV rows or aggregations (e.g., "primary keyword 'porto itinerary' shows 8,100 monthly searches with low competition per Keyword Planner export"). When CSV not supplied: `null`.

**`commercial_relevance_notes`** — always populated. Freeform 1–2 sentences capturing the planner's qualitative read of search interest, comparable demand, or strategic value to Treverra's content cluster. Honest about what it is: a vibes-based read, not a quantitative score. Example: "The 3-day-{city} pattern is a high-traffic search archetype across Treverra's target destinations; specific volume unknown without keyword data." Do not pretend this field is signal.

**`dependencies`** — list of strings. Captures other cards or other dossiers this card requires. Examples: `[card-04]` (card 04 is a prerequisite); `[requires_lisbon_dossier]` (card depends on a peer dossier that may not exist); `[requires_concept_dossier_or_repurpose_acknowledgment]` (treverra-promote-from-destination flag); `[]` (no dependencies). Keep this field a clean list of strings; richer reasoning goes in `flagged_issues`.

**`dossier_dependency`** — when applicable, the specific dependency type as a string. Used by the reviewer to filter cards needing additional dossier work before commission. Values: `requires_additional_destination_dossiers` (multi-destination listicle), `requires_{peer}_dossier` (comparative against a specific peer), `requires_concept_dossier_or_repurpose_acknowledgment` (treverra-promote from a destination dossier), or `null`.

**`sibling_card_id`** — satellite types only; `null` for all other post types. Set when the planner produces both a `satellite-day-card` and a `satellite-weekend-card` from the same dossier (Section 0.5 `recommended_card_types: [day_trip, weekend_trip]`). Each card's `sibling_card_id` points to the other card's `card_id`. `post-brief-builder` reads this field at commission time and uses it to populate `sibling_brief_slug` on each brief via the cross-brief back-edit pattern (templates v2.1.1). When a satellite dossier authorizes only `[day_trip]` OR only `[weekend_trip]`, the single produced card has `sibling_card_id: null`. The dossier's Section 0.5 `sibling_card_link_target` field is NOT mutated by the planner — that field stays `null`, preserving the dossier read-only convention.

**`direction_status`** — `skill_drafted` (default for newly-produced cards). Flipped to `reviewer_approved` or `reviewer_revised` by the reviewer at commission time; brief-builder reads the field on consumption and copies direction verbatim if `reviewer_approved`.

**`flagged_issues`** — list of card-specific concerns. Each entry: `{severity: blocker | warning | info, description: "...", recommendation: "..."}`. Common patterns:
- Title-N vs. anchor-count tension on listicles
- Dossier section thinness affecting this card specifically
- Source-quality concerns the reviewer should weigh before commissioning
- Theme overlap with another card in the same output (the planner doesn't filter, but it surfaces overlap so the reviewer can decide)
- Concept-dossier or peer-dossier dependencies

If a card has no card-specific issues, set `flagged_issues: []`. Do not write filler issues.

### Step 5: Walk for cross-card tensions

After all cards are populated individually, walk the set as a whole and surface cross-card concerns at the planner level (not on individual cards).

**Test for "cross-card":** an issue is cross-card only if (a) it involves the relationship between two or more cards, OR (b) it involves a pattern visible across the set that no single card surfaces alone, OR (c) it represents a strategic-level recommendation to the reviewer that doesn't belong on any one card. Issues affecting only one card — even if they're "important" or "structural" — go in that card's `flagged_issues`, not in the planner-level block.

**Common cross-card patterns:**

- **Theme overlap (cross-card).** Two cards proposing substantively similar posts (e.g., a 3-day itinerary and a "Top 7 things on a 3-day stopover" listicle covering largely the same anchors). Surface the overlap as a planner-level info flag with a 1-sentence note on the editorial difference between them. Do not delete one; the reviewer decides.
- **Dependency clusters (cross-card).** When 3+ cards all share the same dossier_dependency (e.g., three different cards all flagged `requires_lisbon_dossier`), surface this so the reviewer knows that commissioning a Lisbon dossier unlocks a cluster of work.
- **Section-load imbalance (cross-card).** When most cards lean heavily on one or two dossier sections (e.g., 5 of 6 cards all use Section 3 as primary), surface the imbalance — the dossier may have under-utilized capacity in Sections 5, 7, or 8 that could support additional angles the planner missed.
- **Strategic concept-dossier opportunity (cross-card).** When 2+ treverra-promote cards all carry `requires_concept_dossier_or_repurpose_acknowledgment`, surface the opportunity to commission a dedicated concept dossier instead — this is a strategic recommendation that no single card can carry.
- **Satellite day↔weekend distinctness (cross-card, satellite dossiers only).** When the planner produces both a `satellite-day-card` and a `satellite-weekend-card` from the same satellite dossier, the two cards must claim **distinct readers**, not the same reader getting the same trip in two lengths. The day card serves the time-constrained reader doing the satellite as an interlude in a hub-anchored trip; the weekend card serves the reader for whom the satellite is the centerpiece of an overnight pivot. If both cards' theses, reader_outcomes, and gateway_thesis_seeds end up substantively interchangeable, surface as a planner-level warning and recommend the reviewer either collapse to a single card OR sharpen the distinctness before commissioning. Sibling pairing is valuable only when the cards offer genuinely different reader paths.

**Common patterns that are NOT cross-card** (do not put these in the planner-level block):

- A card-specific blocker on a single card (e.g., "Card 06 requires Lisbon dossier"). Goes in that card's `flagged_issues`.
- A card-specific dossier-thinness warning (e.g., "Card 08 is supported by only one paragraph"). Goes in that card's `flagged_issues`.
- An observation about a section that affects multiple cards but doesn't require action (e.g., "Cards 01, 02, 04, 06, and 07 all depend on Section 7's reframe"). This is content of the summary, not a flag — surface it in the human-readable summary instead.

Encode each cross-card concern as a planner-level flagged issue.

### Step 6: Compose the human-readable summary

A 2–4 sentence summary at the top of the output. Covers: how many cards were produced, the post-type distribution (e.g., "2 itineraries, 1 single-destination listicle, 1 comparative treverra-promote"), any salient density or threshold flags, and a one-sentence note on the editorial range the cards collectively cover. Written so the reviewer can scan it in 30 seconds and know whether to dig deeper.

### Step 7: Write the output file

Write to `{dossier_directory}/{dossier_slug}_cards.md`. The dossier_slug is derived from the dossier filename (typically `{destination}_research_dossier.md` → `{destination}`). If the slug derivation is ambiguous, use the destination_iata + `-cards` (e.g., `OPO-cards.md`).

Output format:

```markdown
# Editorial planner cards: {destination/concept name}

## Summary

{2–4 sentence summary per Step 6.}

## Planner-level flagged issues

{Numbered list. If empty, write "None — planner output is clean.". Each item has severity and recommendation.}

1. **[blocker | warning | info]** {Issue description.} Recommendation: {one sentence}.

## Cards

### Card 01: {proposed_title}

```yaml
card_id: {dossier_slug}-card-01
proposed_title: "..."
proposed_slug: ...
post_type: ...
sub_shape: ...
thesis: "..."
reader_outcome: "..."
voice_anchor: "..."
gateway_thesis_seed: "..."
dossier_sections_leaned_on: [0, 1, 2, 3, 4, 6]
target_keywords_proposed:
  - "..."
length_floor_proposed: 1800
opportunity_estimate: null  # or {level, justification} when keyword data supplied
commercial_relevance_notes: "..."
dependencies: []
dossier_dependency: null
sibling_card_id: null  # satellite types only; set to the sibling card's card_id when both day + weekend cards produced
direction_status: skill_drafted
flagged_issues: []
```

**Rationale (2–4 sentences).** Brief prose summary of why this card is worth commissioning, what makes its angle distinct from other cards in the set, and the dossier sections that most strongly support it. Written for the reviewer's quick scan.

### Card 02: {proposed_title}

{Same structure as Card 01.}

{... continue for all cards.}

## Angles surfaced but not commission-ready

{Optional section. Include only when the planner identified treverra-promote angles the dossier mentions credibly but does not substantively support per the Step 2 dossier-support bar. Omit the section entirely when there are none. Format: a numbered list of angles, each with a one-line angle description, the post type and sub-shape it would be, and a one-line note on what dossier expansion would unlock the angle.}

1. **{Angle name}** — {post_type} ({sub_shape}). Angle: {one sentence on what the post would argue}. Unlock requires: {one sentence on what dossier expansion would make this angle commission-ready, e.g., "a structured TAP stopover mini-dossier covering the program's routing rules, eligible markets, and step-by-step booking flow"}.
```

The YAML block per card is the authoritative structure brief-builder extracts at commission time. The prose rationale is for human review. The "Angles surfaced but not commission-ready" appendix is for reviewer-side research planning — angles in this section are NOT input to brief-builder until they get promoted to full cards in a future planner run after dossier expansion.

## Voice and tone notes for the skill itself

Read `references/voice-and-tone.md` for the canonical principles.

## Examples

### Example 1: Porto destination dossier (the canonical fixture)

**User invocation:**
> Plan posts for the Porto dossier. Dossier is at ~/treverra-skills/working/porto_research_dossier.md. Templates at ~/treverra-skills/templates/treverra_content_templates_v2.1.md.

**Skill behavior:**
1. Read templates v2 fully.
2. Read the Porto dossier fully. Note: 11 anchors in Section 3, strong Section 1 with specific gateway numbers, strong Section 7 with anti-gatekeeping framing and the "no longer underrated" reframe, Section 8 has only planned-not-existing posts, Section 6 has 12 candidate FAQs. Calibration-run output produced **7 commission-ready cards plus 1 angle in the not-commission-ready appendix**:
   - Card 01: 3-day Porto itinerary — `gateway-primer-itinerary`. Thesis: Porto delivers the same Portugal trip cheaper and faster than Lisbon, provided readers accept Porto as a trip leg, not the trip itself.
   - Card 02: 5-day Porto itinerary — `gateway-primer-itinerary`. Distinct thesis: the gateway value extends beyond Portugal once OPO's outbound network is on the table; the longer trip lets that argument breathe.
   - Card 03: Top 10 things to do in Porto on a 3-day stopover — `gateway-primer-listicle`, single-destination. N=10 drops the Six Bridges cruise per Step 4 anchor-count tension.
   - Card 04: 5 reasons to fly into Porto instead of Lisbon — `gateway-primer-listicle`, single-destination. Reasons-format pulls Section 1's structural arguments into a listicle shape.
   - Card 05: European gateways under $400 from US Tier-1 hubs — `gateway-primer-listicle`, multi-destination, stub flagged with `requires_additional_destination_dossiers`.
   - Card 06: Porto vs. Lisbon: better gateway for Portugal trips? — `treverra-promote`, comparative, `requires_lisbon_dossier`. Thesis reframes around "better gateway for the trip you're building," not "which city is better" (Section 7 warning).
   - Card 07: What is gateway flying? — `treverra-promote`, definitional, `requires_concept_dossier_or_repurpose_acknowledgment`.
   - "Angles surfaced but not commission-ready" appendix: TAP free-stopover program (definitional) — angle real but supported by only one paragraph in dossier Section 2; unlock requires a structured TAP stopover mini-dossier.
3. Apply Step 3 thresholds: 7 cards, normal range, no count flag.
4. Populate each card's schema. Two cards on Porto (01 + 02) get maximally distinct theses per the Step 4 distinctness rule — Card 01 stays inside the Portugal-trip frame; Card 02 owns the broader-than-Portugal frame.
5. Walk for cross-card tensions: theme overlap between Card 01 (3-day itinerary) and Card 03 (Top 10 listicle on a 3-day stopover); concept-dossier opportunity flagged because both Cards 06 and 07 carry concept-dossier dependencies; suggested peer dossiers for the multi-destination cluster.
6. Write to `~/treverra-skills/working/porto_cards.md`.

Note: the existing manually-scoped brief at `~/treverra-skills/working/3-days-porto-portugal-starter_brief.md` is NOT consulted during this run. Per the independence-from-existing-briefs rule in Required Reading, the planner produces from the dossier independently. If Card 01's thesis differs from the existing brief's thesis, the reviewer reconciles.

### Example 2: thin dossier triggering the soft-floor flag

**User invocation:**
> Plan posts for the Tallinn dossier. Dossier at ~/treverra-skills/working/tallinn_research_dossier.md.

**Skill behavior:**
1. Templates v2 + Tallinn dossier read.
2. Note Section 3 has only 6 anchors and Section 7 is sparse. Section 1 has a clear Baltic-capitals gateway story; Section 4 is well-populated.
3. Enumerate. Cards proposed: 3-day Tallinn itinerary, Top 5 things on a stopover, Baltic-capitals multi-destination listicle stub (flagged, requires Riga + Vilnius dossiers).
4. Apply Step 3: 3 cards, exactly at the soft floor. Trigger soft warning.
5. Planner-level flagged issues:
   - **[warning]** Dossier produced 3 cards (at the soft floor). Section 3 has 6 anchors (typical is 8–12) and Section 7 is sparse. Recommendation: consider expanding Sections 3 and 7 before commissioning briefs, or accept the 3-card output as v1 coverage.
   - **[info]** Multi-destination listicle stub (Card 03) requires Riga and Vilnius dossiers before commissioning.
6. Write `~/treverra-skills/working/tallinn_cards.md`.

### Example 3: keyword data supplied

**User invocation:**
> Plan posts for the Porto dossier. Dossier at ~/treverra-skills/working/porto_research_dossier.md. Templates at ~/treverra-skills/templates/treverra_content_templates_v2.1.md. Keyword data at ~/treverra-skills/working/porto_keywords.csv.

**Skill behavior:**
1. Read templates, dossier, and keyword CSV fully.
2. Enumerate cards as in Example 1.
3. For each card, additionally populate `opportunity_estimate` from CSV rows. Card 01 (3-day Porto itinerary): "primary keyword '3 days in porto' shows 4,400 monthly searches with low competition; secondary 'porto itinerary' shows 8,100 monthly searches with low competition. Aggregated topic shows strong demand at moderate difficulty." → `level: high, justification: "..."`.
4. `commercial_relevance_notes` still populated alongside, with the qualitative framing (e.g., "The 3-day-{city} pattern is a high-traffic search archetype across Treverra's target destinations.").
5. Both fields appear in the card YAML.

### Example 4: Évora satellite dossier (day + weekend sibling pair)

**User invocation:**
> Plan posts for the Évora satellite dossier. Dossier at ~/treverra-skills/working/evora_satellite_dossier.md. Templates at ~/treverra-skills/templates/treverra_content_templates_v2.1.md.

**Skill behavior:**
1. Read templates v2 fully (templates v2.1.1 in practice; the four post types and the satellite extension picked up).
2. Read the Évora satellite dossier fully. Detect Section 0.5 — Satellite metadata present → satellite dossier. Parse Section 0.5: `hub_anchor: {name: Lisbon, iata: LIS}`, `off_radar_score: 6`, `recommended_card_types: [day_trip, weekend_trip]`, `skip_verdict: null`. Section 1 ("The satellite story") and Section 2 ("Transport from hub to satellite") accepted under satellite header variants. Section 3 has 10 anchors — clean for splitting into day frame (4–7) and weekend frame (8–12).
3. Enumerate satellite cards. `recommended_card_types: [day_trip, weekend_trip]` authorizes both — produce one `satellite-day-card` (Évora in a day from Lisbon) and one `satellite-weekend-card` (a weekend in Évora from Lisbon).
4. Apply Step 3 satellite thresholds: 2 cards (sibling pair). No flag. Verify `sibling_card_id` populated on both before proceeding.
5. Populate each card:
   - Card 01: `post_type: satellite-day-card`, `sub_shape: null`, `voice_anchor: "you're flying into Lisbon — here's why Évora earns a day"`, `gateway_thesis_seed: "you're flying into Lisbon — here's why Évora earns a day for the Roman Temple and Alentejo cuisine"`, `dossier_sections_leaned_on: [0, 0.5, 1, 2, 3, 4, 6]`, `length_floor_proposed: 1400`, `sibling_card_id: evora_satellite-card-02`. Thesis: a Lisbon traveler with one open day earns more from Évora's Alentejo cuisine and Roman/medieval layering than from another Lisbon neighborhood.
   - Card 02: `post_type: satellite-weekend-card`, `sub_shape: null`, `voice_anchor: "you're flying into Lisbon — here's why Évora earns a weekend"`, `dossier_sections_leaned_on: [0, 0.5, 1, 2, 3, 4, 6]`, `length_floor_proposed: 1800`, `sibling_card_id: evora_satellite-card-01`. Thesis distinct from Card 01: a Lisbon traveler with a weekend opens up the Alentejo wine country pivot (Reguengos de Monsaraz, Évora-area quintas) that the day frame can't reach.
6. Walk for cross-card tensions: apply the satellite day↔weekend distinctness check (Step 5). The two cards claim distinct readers (time-constrained interlude vs. overnight pivot to wine country) — distinctness passes. No planner-level flag.
7. Write `~/treverra-skills/working/evora_satellite_cards.md` with both cards, the sibling pairing visible in their YAML, and a summary noting "2 satellite cards (day + weekend sibling pair) for Évora orbiting Lisbon (LIS)."

### Example 5: Cascais satellite dossier with skip verdict

**User invocation:**
> Plan posts for the Cascais satellite dossier. Dossier at ~/treverra-skills/working/cascais_satellite_dossier.md.

**Skill behavior:**
1. Read templates v2 fully.
2. Read the Cascais satellite dossier fully. Detect Section 0.5 present → satellite dossier. Parse Section 0.5: `hub_anchor: {name: Lisbon, iata: LIS}`, `off_radar_score: 3`, `recommended_card_types: []`, `skip_verdict: {criterion: "1 and 3", reason: "Coastal/seafood/beach experience duplicates Lisbon coast offering; cultural distinctness insufficient for excursion framing; logistically more of a Lisbon-extension than a satellite.", disposition: "skip"}`.
3. **Skip-verdict short-circuit fires** (Step 1 rule). The planner emits zero cards. Skip Steps 2 and 3 entirely.
4. Write `~/treverra-skills/working/cascais_satellite_cards.md` with:
   - Summary: "0 cards produced. Satellite dossier for Cascais carried a skip verdict per its Section 0.5; the dossier documents Cascais's overlap with Lisbon's coastal offering and recommends against commissioning a card."
   - Planner-level flagged issues: `**[info]** Satellite dossier carried a skip verdict — no cards commissioned. Skip reason: Coastal/seafood/beach experience duplicates Lisbon coast offering; cultural distinctness insufficient for excursion framing; logistically more of a Lisbon-extension than a satellite.`
   - Empty "Cards" section: "None — see skip verdict above."
5. The hub-dossier `<3 cards` firm-warning floor does NOT fire (suppressed for satellite types). The reviewer sees a clean, intentional zero-output state, not a warning that looks like a defect.

## Reference files

When implemented, this skill folder may include:

- `examples/porto_cards_example.md` — a hand-authored or skill-produced reference set for Porto, kept as a few-shot anchor

These are optional bundled resources. The skill works without them but reads them when present.
