---
name: destination-researcher
description: Produce a structured destination research dossier for a Treverra blog destination by performing tier-aware web research across 11 dossier sections, surfacing editorial caveats, and flagging treverra-promote-eligible angles. Use this skill whenever the user wants to research a destination for the Treverra content engine — whether they say "research Porto," "produce a dossier for Tallinn," "build a research dossier," "scope research for {destination}," or anything similar. Also use when the user references Treverra's content engine pipeline and asks what to do before invoking editorial-planner. The skill consumes a destination identifier (name, IATA, country, region) plus the templates and produces a single markdown dossier file matching `destination_research_dossier_template.md` that downstream skills (editorial-planner, post-brief-builder) consume.
---

# Destination Researcher

> **Execution / model (M1, 2026-06-06).** Run this skill on **Sonnet** (in Cowork: invoke it inside a single Sonnet subagent). A trial on Valencia confirmed Sonnet runs the full workflow — including the high-judgment §7 counter-framing — at quality parity with larger models, for ~80% lower cost. No per-section model escalation is needed on current evidence; if a future run shows §7 quality slipping, escalate only §7 to a larger model. Note: Sonnet tends to over-research / over-write — accepted for now (the extra material can fuel downstream editorial directions), but watch dossier length during the next full pipeline run.

## What this skill does

This skill produces a destination research dossier — the structured input contract that `editorial-planner` and `post-brief-builder` consume. A dossier is a markdown file with 11 numbered sections (10 content + 1 flagged_issues) covering everything downstream skills need to plan, scope, and draft Treverra blog posts about a destination.

The skill performs tier-aware web research across the dossier sections, applying per-section query templates, source-quality classification, and conflict reconciliation. It surfaces editorial caveats actively (Section 7 counter-research is a first-class operation, not a synthesis byproduct), flags weak-source patterns, identifies treverra-promote-eligible angles encountered during research, and writes the output to a single markdown file.

The skill consumes:
- A **destination identifier** (name, IATA when known, country, region)
- **`destination_research_dossier_template.md`** — the output structure contract
- **`treverra_content_templates_v2.1.md`** — the rules document (cliché filter, honest-pricing language, voice constraints)
- **`references/research-patterns.md`** — the skill's own operational reference (per-section canonical queries, four-tier source taxonomy, IATA inference rule)
- **`reference/evergreen-facts.md`** (M3) — cached cross-destination facts (USD→EUR/GBP, ETIAS status/fee, Schengen roster + 90/180 rule); §4 reads these instead of searching. Refreshed monthly; honor its >40-day staleness guard.
- **`search_cache`** (Supabase `treverra-dev`, M2) — normalized flight fares the `kiwi-cache-enricher` maintains; §1 reads pricing context from here instead of scraping aggregator pages.
- **(Optional) a `research_seed`** — freeform markdown with starter URLs, known-good sources, or competitor posts the skill should read first

The skill produces:
- A single markdown dossier file at `{output_directory}/{destination_slug}_research_dossier.md`, populated with the 10 content sections per the template, plus Section 11 `Flagged issues` capturing the skill's quality observations and any treverra-promote-eligible angles surfaced

## What this skill does NOT do

- It does NOT ask the user mid-run for clarification. Per the locked headless-compatibility rule, the skill must run without a human in the session. Missing inputs that are hard-required cause an abort with a one-line report; missing inputs that are soft-required fall back to defaults; optional inputs proceed without.
- It does NOT produce concept dossiers (the sub-shape coda case for `treverra-promote` definitional posts). Concept-dossier production is hand-authored in v1; skill-produced concept dossiers are a v2 candidate.
- It does NOT validate facts beyond source-tier classification and the conflict-reconciliation rule. Source-quality concerns surface in `flagged_issues`; the reviewer or `post-qa-reviewer` runs deeper validation downstream.
- It does NOT spend additional search budget expanding treverra-promote-eligible angles to the dossier-support bar. Angles surface in `flagged_issues`; the operator decides whether to commission an expansion run.
- It does NOT modify the dossier template, the rules document, or any input file. Read-only on all inputs.
- It does NOT write to the production database, push to GitHub, or perform any side-effect outside writing the output dossier file.
- It does NOT overwrite an existing output file. If the target path exists, the skill aborts so a hand-authored dossier (or a previous run's output) cannot be silently destroyed.

## Inputs the skill expects

The user invokes this skill with:

1. **destination** (string, hard-required) — the destination name. Multi-word destinations may be passed as `"Buenos Aires"` or `Buenos Aires` (the skill accepts either).
2. **iata** (string, soft-required with inference fallback) — the destination's primary commercial airport IATA code. If missing, the skill attempts inference per the rule in `research-patterns.md` §4. If inference is unambiguous, the skill proceeds with the inferred IATA and surfaces it as `[info]` in flagged_issues. If inference is ambiguous (multi-airport metros, contested cases), the skill aborts with the message specified in §4.7 abort condition 4.
3. **country** (string, hard-required) — the destination's country.
4. **region** (enum, hard-required) — one of `europe | north-america | south-america | asia | oceania | africa | middle-east | central-america | caribbean | central-asia`.
5. **templates_path** (path, hard-required) — path to `treverra_content_templates_v2.1.md`. Fallback: look in dossier_template's parent directory and parent-of-parent before treating as absent.
6. **dossier_template_path** (path, hard-required) — path to `destination_research_dossier_template.md`. Same fallback pattern.
7. **output_directory** (path, soft-required) — where to write the dossier. Default: templates_path's parent directory.
8. **destination_slug** (string, soft-required) — used for the output filename. Default: slugified destination name (e.g., "Porto" → "porto"; "Buenos Aires" → "buenos-aires").
9. **research_seed** (path, optional) — freeform markdown with starter URLs, known-good sources, or competitor posts. Skill works without it.

If hard-required inputs (1, 3, 4, 5, 6) are missing, the skill aborts with a one-line report. If `iata` is missing, the IATA inference rule fires before any section research begins; an unambiguous inference proceeds, an ambiguous inference aborts. If soft-required inputs (7, 8) are missing, defaults apply silently. If `research_seed` is absent, the skill proceeds and may flag the absence in `flagged_issues` if initial searches return predominantly Tier-3/Tier-4 sources.

The destination tells the skill *what* to research. The IATA anchors the dossier's identity to a specific commercial gateway. The country and region disambiguate same-named destinations and feed Section 0 metadata. The templates tell the skill *what's allowed* (cliché filter, honest-pricing language). The dossier template tells the skill *what shape* the output takes. The research-patterns reference tells the skill *how* to research. The seed (when supplied) tells the skill *where to start*.

## Required reading before research begins

Read these files in this order. Do not skip steps. Do not reorder. Do not partially read and proceed from a summary.

1. **`treverra_content_templates_v2.1.md`** — read fully. Pay especially close attention to the cliché filter (lines 120–128), the honest-pricing compliance section (lines 103–116), and the voice constraints. The skill's research output must not seed forbidden phrasings into the dossier.
2. **`destination_research_dossier_template.md`** — read fully. The dossier template defines the output structure: 11 sections, the sub-shape coda (which the skill does not produce in v1 but reads to understand the contract).
3. **`references/research-patterns.md`** from the skill folder — read fully. This is the skill's own operational reference, carrying per-section canonical query starter sets, the four-tier source taxonomy, per-section tier targets, the Section 7 four-question structure, the Instagram `site:` query patterns, the IATA inference rule, source-conflict reconciliation, and treverra-promote-eligible angle detection criteria.
4. **`research_seed`** (if supplied) — read fully. The seed is operator-controlled context: starter URLs, known-good sources, competitor posts the operator wants the skill to consult before constructing its own queries.

The order matters. Templates v2 carries the rules; the dossier template carries the output structure; research-patterns carries the tactics. Loading research-patterns before templates v2 risks the skill firing queries that surface and reproduce forbidden phrasings.

## Construction workflow

Follow these steps in order. Do not skip steps. Do not reorder.

### Step 1: Validate inputs and resolve IATA

Walk through the input set:

- **Hard-required check.** If destination, country, region, templates_path, or dossier_template_path is missing, abort with: `"Required input missing: {field}. Re-invoke with {field} specified."`
- **Templates and dossier-template existence.** If either path is supplied but resolves to a missing or unreadable file, abort with: `"{file} at {path} is missing or unreadable. Re-invoke with a valid path."`
- **Skill internal artifact check.** If `references/research-patterns.md` is missing from the skill folder, abort with: `"Skill internal artifact `references/research-patterns.md` not found. The skill may be improperly installed; verify the skill folder contains the references/ directory."`
- **Output file existence check.** Compute the output path: `{output_directory}/{destination_slug}_research_dossier.md`. If the file already exists at that path, abort with: `"Output file {path} already exists. Re-invoke with destination_slug specified, or remove the existing file."`
- **IATA resolution.** If iata was supplied, accept it. If iata was not supplied, run the IATA inference rule per `research-patterns.md` §4 (1–2 searches). Single dominant gateway → proceed and queue an `[info]` flag. Multi-airport or contested → abort with the inference-ambiguous message specified there.

If no abort condition fired, proceed.

### Step 2: Set the search budget and initialize the section work plan

Per `research-patterns.md` and the locked §4.2 budget structure:

- Per-section soft targets (low–high) and hard ceilings:

| Section | Soft target | Hard ceiling |
|---|---|---|
| 1. Gateway story | 4–8 | 12 |
| 2. Onward connections | 3–6 | 10 |
| 3. Anchor recommendations | 6–12 | 18 |
| 4. Factual anchors | 3–6 | 10 |
| 5. Practical notes | 2–4 | 6 |
| 6. FAQ-worthy questions | 1–3 | 5 |
| 7. Honest caveats | 4–8 | 12 |
| 8. Internal linking | 0–2 | n/a |
| 9. Image direction | 0–2 | n/a |
| 10. Open questions | 0–2 | n/a |

- Aggregate hard ceiling: 73 searches across all sections combined. If the skill hits 73 before required sections (1, 3, 4, 6) are complete, abort per §4.7 condition 5.
- IATA-missing runs: add ~2 searches to the aggregate (the inference rule fires before section work).

Initialize an internal counter for searches spent per section and aggregate. The counter is the skill's own bookkeeping during execution; per-run metadata footer is deferred to v2 per §4.10.

### Step 3: Research Section 1 (Gateway story)

Required section. Aim for 250–500 words of dossier content per the template.

Apply the canonical query starter set from `research-patterns.md` §3, Section 1 sub-section. After the canonical set is exhausted (each query fired at least once unless deemed clearly redundant from prior results), shift to freeform queries based on what surfaced.

**What to capture into Section 1:**
- The framing in one sentence (gateway-vs-alternative thesis).
- Why this destination, not the obvious alternative (specific pricing, airport accessibility, or onward-connection arguments — concrete, not generic).
- The trip shape this gateway enables (typical flexible-traveler trip: fly into X, days in X, onward leg).
- Who this is for (audience boundary — flexible travelers, booking 3+ weeks out, willing to take a train, etc.).
- Pricing context (recent low / typical / peak ranges, with explicit dating per `research-patterns.md` §9).

**Pricing source — read the flight cache first (M2, 2026-06-06).** Pull §1 fare context from the normalized `search_cache` in Supabase `treverra-dev` (a compact SQL summary of the `results` price field — min / median / high), NOT from scraping aggregator pages. Read the destination's cached fares AND the gateway-vs-alternative's cached fares (the alternative is almost always already cached). Cached numbers also match what the live Treverra site shows.
- **If the destination is not yet cached** (common for fresh destinations — VLC/BRU were absent in the M2 spike): warm the cache by enriching its corridor first, or fall back to WebSearch result *summaries*.
- **Never `web_fetch` a raw aggregator page** (KAYAK / Skyscanner / Momondo / etc.). The raw payload is ~17–32K tokens and the fare figures are already in the search summaries / cache. Hard rule.
- **trip_type note:** the cache currently stores one-way fares — cite honestly as "from $X one-way (recent low)" unless a round-trip variant is available.

Apply the honest-pricing compliance from `research-patterns.md` §5: never write "available now," "live price," "current price." Always frame as "from $X (recent low)," "around $X based on recent searches," or "the cache showed fares from $X (date)."

**Stop rule:** pricing context with at least 2 source-anchored data points (cache rows or search summaries) AND a specific gateway-vs-alternative comparison.

### Step 4: Research Section 2 (Onward connections)

Required section for itinerary post types; recommended for the dossier overall. Aim for 200–400 words across all onward connections.

Apply the canonical query set from `research-patterns.md` §3, Section 2. Cover 2–4 most-relevant onward destinations, ranked by how often a flexible traveler would actually take that leg.

**Per onward destination, capture:**
- Mode (train, bus, regional flight, ferry).
- Operator/route name.
- Time (typical journey duration).
- Cost (typical fare range, with operator-source citation).
- Frequency (departures per day, peak vs. off-peak).
- Booking notes (advance required, walk-up acceptable, specific platforms).
- Honest caveats (slow days, strikes, seasonal disruptions, anything that meaningfully affects reliability).

Cover both rail (the workhorse for European destinations) and air (low-cost regional / international). For destinations where the train story is awkward (e.g., the Porto-to-Madrid case), be honest about it.

**Stop rule:** 2–4 onward destinations covered with operator + time + cost + frequency, plus rail-disruption / known-issues sweep.

### Step 5: Research Section 3 (Anchor recommendations)

Required section. Aim for 600–900 words across all items, with 8–12 items total distributed across categories per the template (3–4 sights, 2–3 food/drink, 1–2 neighborhoods, 1–2 activities, 1–2 day trips).

Apply the canonical query set from `research-patterns.md` §3, Section 3, including the Instagram `site:` patterns for trend-signal discovery. Once Tier-3 local writers are identified for the destination, bias subsequent queries toward them via `site:{local-writer-domain}` patterns.

**Per anchor, capture:**
- Name (precise, including disambiguating context where needed).
- Type (sight, food, neighborhood, activity, day trip).
- What it is, in one sentence.
- Why it earns the spot (specific rationale — not "must-see," which is a forbidden cliché per `research-patterns.md` §6).
- Practical info (rough cost, time required, hours if relevant, how to get there).
- Source(s) with parenthetical inline citation `(Source name, year)`.

**Apply traveler-vs-tourist framing where the destination supports it.** When Tier-3 local writers identify that a famous anchor is theatrical-not-substantive (the Sandeman case), an alternative is often available (Cockburn's, Graham's, Taylor's). Capture the calibrated note: "{famous anchor} is the most Instagrammed because of {reason}; {local writers} prefer {alternative} for {specific quality}."

**Apply the cliché filter at write time.** Never seed "hidden gem," "must-see," "off the beaten path," "bucket list," "instagrammable," "world-class," "breathtaking" into anchor descriptions. Queries can use these terms (the trend-signal pattern); the dossier output transmutes them into specific named recommendations.

**Stop rule:** 8–12 anchors distributed across categories, each with at least one source.

### Step 6: Research Section 4 (Factual anchors)

Required section. Aim for 200–400 words.

**Read `reference/evergreen-facts.md` first (M3, 2026-06-06).** For US→EUR/GBP FX conversion, ETIAS status/fee, and Schengen membership + the 90/180 rule, pull from that cached file instead of searching — it's refreshed monthly and keeps these consistent across dossiers (it settles the recurring ETIAS €7-vs-€20 flag: it's €20). Honor the file's >40-day staleness guard: if stale or missing, re-verify via search and flag in §11. Everything else below still needs live research.

Apply the canonical query set from `research-patterns.md` §3, Section 4 (skip the FX / ETIAS / Schengen queries — those come from `evergreen-facts.md`). Cover at minimum:
- Population (year, source).
- Currency + rough conversion to USD (year, source).
- Primary language(s).
- Time zone.
- Best months to visit (with source).
- Airport-to-city transit (mode, time, cost — with source).
- Visa context for US/EU travelers (with source — official government page where possible).
- Other factual claims the post may rely on (UNESCO listings, "Xth largest," industry statistics — anchor with sources for downstream citation).

Per `research-patterns.md` §10, factual anchors on time-sensitive content (visa rules, transit fares) require sources within the 2-year freshness window. Stale sources surface as `warning` in flagged_issues.

Apply source-conflict reconciliation per `research-patterns.md` §7: tier-priority with freshness override. When conflicts survive (e.g., 2021 census vs. 2024 estimate), note both inline rather than picking one. Flag the reconciliation in `Section 11` as `info`.

**Stop rule:** all required fields filled with at least one Tier-1 or Tier-2 source per claim.

### Step 7: Research Section 5 (Practical notes)

Recommended section. Aim for 200–400 words.

Apply the canonical query set from `research-patterns.md` §3, Section 5. Cover useful practical patterns: money/tipping, getting around, safety/scams (specific not paranoid), language, seasonal patterns, and gateway-specific buffer logistics (e.g., "leave a buffer day before your onward leg if train-connecting").

Tier-2/Tier-3 dominant per the per-section tier table. First-hand traveler ground-truth (Tier-3) carries weight here in ways it doesn't in Section 4.

**Stop rule:** practical categories covered (money, getting around, safety, language, seasonal patterns, gateway-specific notes).

### Step 8: Research Section 6 (FAQ-worthy questions)

Required section. Aim for 8–12 candidate questions.

This section is mostly synthesis from earlier sections. Apply the canonical queries from `research-patterns.md` §3, Section 6 to surface what real planners are typing. Pull from Google's "People Also Ask" boxes, Reddit `r/travel` threads, Tripadvisor forum question titles.

**Quality bar:** each question is one a real planner would ask. Generic ("Is X worth visiting?") is less useful than specific ("Is 3 days enough for X?", "How do I get from X to Y by train?"). Mix general framing with logistics.

**Stop rule:** 8–12 candidate questions, mixing general framing with specific logistics.

### Step 9: Research Section 7 (Honest caveats and counter-framing)

Recommended section, but the highest-judgment section in the skill. Aim for 200–400 words across the four sub-questions plus tone coda.

This is the section the skill is doing the hardest work on. Counter-research is intrinsically harder than confirmatory research: each sub-question requires actively searching for views that contradict or sharpen what Sections 1–6 established.

**The four sub-questions are locked as output sub-headers:**

1. Where is the framing weakest?
2. What do tourists commonly get wrong?
3. What's overhyped that the post should avoid endorsing?
4. What's underhyped?

Plus a required tone coda.

Apply the canonical query starter set per sub-question from `research-patterns.md` §3, Section 7. Each sub-question fires its own canonical queries before going freeform. The Reddit and Instagram `site:` queries are particularly valuable here — they surface contrarian views and locally-flagged trend-signals that broader editorial coverage smooths over.

**For each sub-question, capture:**
- Specific named claims with sources (not generic "some say it's overrated").
- Counter-evidence to the strongest version of the dossier's gateway story (Section 1).
- Calibrated alternatives where overhyped recommendations have replacements.

**Tone coda (required):** Synthesize what tone risk the post needs to navigate. The Porto fixture's tone coda calls out gatekeeping risk on traveler-vs-tourist framings. When research surfaces no specific tone risk, write one honest sentence to that effect: "No specific tone risk surfaced during research; default Treverra house voice applies." The tone coda is required for consistency, but consistency is a structural slot — not a quality bar that demands invented content.

**Section 7 thinness numerical triggers (per §4.5):**
- Warning if Section 7 has fewer than 3 distinct claims with sources across all four sub-questions combined, OR 2+ of the four sub-questions are empty/tone-coda-only.
- Blocker if all 4 sub-questions are empty across the section.

If the warning trigger fires, queue this flag for Section 11: `**[warning]** Section 7 is thin — {N} claims across {M} of 4 sub-questions populated. This dossier likely will not support treverra-promote cards. Editorial-planner will surface this in card commissioning; consider expanding before commissioning treverra-promote work.`

**Stop rule:** all 4 sub-questions populated with substantive content + tone coda. If counter-research finds little (destination has thin contrary editorial), Section 7 ships short and honest rather than padded; the thinness trigger fires and the flag surfaces the limitation.

### Step 10: Research Section 8 (Internal linking candidates)

Optional section. No external research; internal Treverra knowledge synthesis only.

Surface (a) parallel destinations the dossier mentions that could be sibling posts, (b) concept-level posts the gateway story implies (e.g., gateway flying definitional, ETIAS explainer), (c) deep-dive opportunities the dossier surfaces (e.g., a famous program or restaurant worth its own post).

**If no current candidates exist** (first dossier in destination cluster, the Porto case), note this explicitly: "no current candidates — first post in this destination cluster" and queue this flag for Section 11: `**[info]** Section 8 contains only planned posts; this is the first dossier in the {region} cluster. Internal linking will populate as additional dossiers ship.`

### Step 11: Research Section 9 (Image direction)

Optional section. Aim for 4–8 image direction notes.

Apply the canonical queries from `research-patterns.md` §3, Section 9. Cross-reference Section 3 anchors — every named anchor should have at least one image direction note covering subject, mood, framing, lighting cues.

**Structure §9 in the shape downstream polisher consumes.** Post-polisher matches markers to §9 entries by keyword (place names, neighborhoods, landmarks, subject). The matching depends on §9 having a parseable shape, not free-form prose. Emit §9 with these three explicit subsections:

```markdown
## 9. Image direction notes (optional)

### Required images

1. **The {anchor-name} shot.** {Subject + framing + mood, 2–3 sentences. Include named landmarks, neighborhoods, specific times of day, suggested vantage point. Optionally include traveler-angle note (e.g., "shoot from the lower deck on the way over, not from the upper deck where everyone else stands").}

2. **The {anchor-name} shot.** {As above.}

...

### Recommended images

3. **The {anchor-name} shot.** {As above; these are secondary anchors, used for section-break or item images.}

...

### Avoid

- {Generic European city stock shots}
- {Tour group photos}
- {Identifiable individuals without a clear license}
- {AI-generated images} ← always include this per locked pipeline-handoff decision #14
- {Cliché shots specific to this destination — e.g., "Livraria Lello interior" for Porto, "Eiffel Tower with macarons" for Paris}

### Captioning notes (optional)

{One paragraph describing house-style captioning preferences for this destination if it has any specific concerns. Examples: "Brief, descriptive, with location specificity. Captions should add context, not restate what's visible." Polisher reads this if present and applies. If absent, polisher uses default house style from templates v2.}
```

**Sizing guidance:**
- **Required images**: 1–3 entries. The hero anchor (entry #1) is always Required. Section-break or per-item anchors that have strong Tier-1/Tier-2 source agreement are Required.
- **Recommended images**: 2–5 entries. Anchors with weaker source agreement or single-source mentions.
- **Avoid**: 3–6 entries. Always include "AI-generated images." Always include destination-specific cliché shots flagged in the research.

**Why this matters.** Polisher's caption generation lifts editorial framing directly from §9 entries when keywords match. A §9 written as free prose ("Porto's defining images include the Ribeira waterfront, the São Bento azulejos, ...") produces vague caption generation. A §9 written as a numbered list of named anchors with explicit framing produces captions with named places, traveler angles, and the right tone.

Per the locked pipeline-handoff decision #14 (no AI images for travel content), explicitly include "avoid AI-generated images" in the Avoid subsection. Other common avoid clichés: generic European city stock shots, tour group photos, identifiable individuals without license.

### Step 12: Compile Section 10 (Open questions for editorial review)

Optional section. Aim for 0–4 open questions.

Walk through the dossier as constructed. Surface any editorial calls the skill encountered during research that don't have a single right answer:
- Pricing-window honesty calls (e.g., "Should we cite the upper end of a fare range to avoid disappointment?").
- Time-sensitive content handling (e.g., "ETIAS launches in Q4 2026 — write evergreen with light hedging, or update on a known cadence?").
- Audience-boundary calls (e.g., "Should the post lean into the flexible-bookers boundary or generalize the gateway claim?").
- Editorial-honesty reframes that cut against category expectations (e.g., the "no longer underrated" Porto case).

These are genuine open questions where the dossier's findings have implications the writer or editor should resolve before the post is finalized. Surface them for the human reviewer.

### Step 13: Detect treverra-promote-eligible angles

Walk through the dossier as constructed. For each angle the skill encountered during Sections 1–12 research, apply the four-criterion test from `research-patterns.md` §8:

1. Named providers or operators?
2. Concrete numbers (savings, percentages, eligibility windows)?
3. At least 2 sources reachable in the skill's research?
4. Gateway-related framing (cheap-entry / flexible-routing / cached-pricing thesis space)?

If all four hold, queue the angle for the `### Treverra-promote-eligible angles surfaced` subsection of Section 11. Format per `research-patterns.md` §8:

```
N. **[info]** Angle: {angle name}.
Substance in dossier: {one line on what's currently in the dossier — section reference, paragraph length}.
Sources cited: {list with years}.
Dossier support level: {single-paragraph mention | multi-paragraph treatment | data-point-only}.
To unlock as treverra-promote card: {one line on what expansion would unlock the angle}.
```

**Do not spend additional search budget expanding angles to the dossier-support bar.** The operator decides whether to commission an expansion run after seeing the dossier.

### Step 14: Compile Section 11 (Flagged issues)

Walk through everything queued during Steps 1–13. Apply the `Section 11` format from the dossier template:

```markdown
## 11. Flagged issues (from destination-researcher)

1. **[severity]** {Issue description, with section reference.}
2. ...

### Treverra-promote-eligible angles surfaced

{per §8 format if any angles were detected; omit subsection if none}
```

**Severity assignment:**
- `blocker` — required-section content is missing or template-placeholder-only. Should be rare under this workflow; if any required section (1, 3, 4, 6) ended Step 13 without substantive content, blocker fires.
- `warning` — quality concerns affecting downstream pipeline behavior: thin Section 7, tier mismatches on required-section claims, single-source claims on high-stakes facts, sources older than 2 years on time-sensitive content.
- `info` — observations the reviewer should know about that don't block or warn: conflict reconciliations surfaced inline, Section 8 first-in-cluster, IATA inferred from research, research_seed not supplied on a destination with thin English-language coverage.

**Specific flag-and-continue conditions to evaluate** (per §4.7):
1. Section 7 thinness (per Step 9 triggers).
2. Required-section thinness in Sections 1, 3, 4, or 6 despite full search budget spent.
3. Tier mismatches on required-section claims.
4. Single-source claims on high-stakes facts.
5. Stale sources on time-sensitive content.
6. Conflict reconciliation surfaced (`info`).
7. research_seed not supplied AND initial searches returned predominantly Tier-3/Tier-4 sources.
8. Section 8 first-in-cluster.

If no flags fire, write `None — research output is clean.` in Section 11.

### Step 15: Compose Section 0 (Metadata)

Populate from inputs and research artifacts:

- **Destination name:** from input.
- **IATA code:** from input or from inference (Step 1).
- **Country:** from input.
- **Region:** from input.
- **Dossier author:** `destination-researcher v1` (skill identity).
- **Dossier date:** today's date in ISO format (YYYY-MM-DD).
- **Sources reviewed:** deduplicated list of every source cited across Sections 1–10, grouped by tier where useful. The list serves as the dossier's source manifest for downstream consumers.

### Step 16: Write the output dossier file

Atomic write per §4.7 partial-output policy. The skill assembles the complete dossier in memory and writes once to `{output_directory}/{destination_slug}_research_dossier.md`.

Output structure (matches the dossier template):

```markdown
# Destination Research Dossier — {Destination name}

[brief preamble noting this was skill-produced if useful, optional]

## 0. Metadata
{populated per Step 15}

## 1. Gateway story (required for destination dossiers)
{populated per Step 3, 250–500 words}

## 2. Onward connections (required for itineraries; optional for listicles and treverra-promote)
{populated per Step 4, 200–400 words}

## 3. Anchor recommendations (required for itineraries and single-destination listicles)
{populated per Step 5, 600–900 words}

## 4. Factual anchors (required for all destination dossiers)
{populated per Step 6, 200–400 words}

## 5. Practical notes (recommended; feeds the "Practical notes" section)
{populated per Step 7, 200–400 words}

## 6. FAQ-worthy questions (required)
{populated per Step 8, 8–12 questions}

## 7. Honest caveats and counter-framing (recommended)
{populated per Step 9, with 4 sub-question sub-headers + tone coda}

## 8. Internal linking candidates (optional)
{populated per Step 10}

## 9. Image direction notes (optional)

### Required images
{1–3 entries, numbered. Each: **The {anchor-name} shot.** {subject + framing + mood + traveler angle}. The hero anchor is always entry #1.}

### Recommended images
{2–5 entries, numbered continuing from Required. Each as above.}

### Avoid
{3–6 bullets. Always include "AI-generated images." Always include destination-specific cliché shots flagged in research.}

### Captioning notes (optional)
{One paragraph of house-style captioning preferences for this destination, if any. Polisher reads this and applies. Absent → polisher uses templates v2 default house style.}

## 10. Open questions for editorial review
{populated per Step 12}

## 11. Flagged issues (from destination-researcher)
{populated per Step 14}
```

If the write fails (filesystem error, permissions), abort with: `"Failed to write dossier to {path}: {error}. Verify output_directory exists and is writable."`

If the write succeeds, the skill's run is complete. The operator next invokes `editorial-planner` against the dossier to produce idea cards.

## Voice and tone notes for the skill itself

Read `references/voice-and-tone.md` for the canonical principles. Apply them across every research section pass.

## Examples

### Example 1: Porto destination (the canonical fixture)

**User invocation:**
> Research the Porto destination dossier. destination=Porto, iata=OPO, country=Portugal, region=europe, templates_path=/path/to/treverra_content_templates_v2.1.md, dossier_template_path=/path/to/destination_research_dossier_template.md, output_directory=/path/to/working.

**Skill behavior:**
1. Validate inputs. All hard-required present; IATA supplied (OPO), no inference needed. Output path `/path/to/working/porto_research_dossier.md` does not exist. Proceed.
2. Read templates v2, dossier template, research-patterns.md fully.
3. Section 1 research: KAYAK, Skyscanner, Momondo aggregator data on Porto vs. Lisbon fares from US Tier-1 hubs. OPO airport size and connectivity claims via FlightsFrom. Confirm $150–$300 typical Porto-vs-Lisbon spread.
4. Section 2 research: CP.PT for Alfa Pendular fares and schedules. Seat 61 for international rail context. Rome2Rio for Porto-Madrid alternatives. TAP Air Portugal official for free-stopover program — surfaces as treverra-promote-eligible angle (named operator, concrete eligibility, multiple sources, gateway-relevant). Queue for Section 11 angles subsection.
5. Section 3 research: Time Out Porto, Lonely Planet, Tier-3 local writers (Taste Porto, Oh My Porto, Portoalities, Stories By Soumya) for anchor candidates. Instagram `site:` queries for trend signals (`@portosecretspots`, `@visitporto`). Capture 8–12 anchors distributed across categories. Sandeman calibrated note triggers from local-writer consensus.
6. Section 4 research: INE Portugal via InvestPorto for population. ECB / exchange-rates.org for currency. Metro do Porto for airport transit. US State Department / EU EEAS for visa context including ETIAS schedule.
7. Section 5 research: Portugalist, Devour Tours for tipping/etiquette. Travel-safe-abroad and UK government advisory for safety patterns.
8. Section 6 synthesis: 8–12 candidate FAQ questions mixing general and logistical.
9. Section 7 research: four sub-question canonical queries fire. Sub-question 1 surfaces Iberia-extension caveat (no direct train to Madrid). Sub-question 2 surfaces Eiffel/Seyrig myth correction, Rowling/Lello correction. Sub-question 3 surfaces Sandeman theatrical critique, all-day Douro cruise underwhelming. Sub-question 4 surfaces Matosinhos lunch, Bonfim/Cedofeita, Clérigos Night Pass, TAP free stopover. Tone coda surfaces gatekeeping risk on traveler-vs-tourist framing.
10. Section 8 synthesis: planned-not-existing posts only (first dossier in Portugal cluster). Queue `[info]` flag for Section 11.
11. Section 9 synthesis: 4–8 image direction notes covering Ribeira-from-Dom-Luís hero, São Bento azulejos, Matosinhos grilled fish, Vila Nova de Gaia from across river. Avoid list including AI-generated images.
12. Section 10 synthesis: 4 open questions on "no longer underrated" reframe, ETIAS prominence, audience-boundary calls, Eiffel/Seyrig correction.
13. Treverra-promote-eligible angles detection: TAP free stopover (already detected in Step 4); gateway pricing arbitrage pattern (Porto-vs-Lisbon spread as concept-level claim, but data-point-only support — surface in angles subsection).
14. Compile Section 11: 0 blockers; 1 warning if Section 7 ambition was hit (likely not, given the four-sub-question structure produced ample claims); 2–3 info flags (IATA was supplied so no inference flag; Section 8 first-in-cluster; possibly conflict reconciliations from Step 6). Treverra-promote-eligible angles subsection lists TAP free stopover and gateway pricing arbitrage.
15. Compile Section 0: metadata with sources reviewed list deduplicated across all sections.
16. Write `/path/to/working/porto_research_dossier.md`.

### Example 2: Tallinn destination, IATA inferred

**User invocation:**
> Research the Tallinn destination. destination=Tallinn, country=Estonia, region=europe, templates_path=/path/to/templates, dossier_template_path=/path/to/dossier-template, output_directory=/path/to/working.

**Skill behavior:**
1. Validate inputs. IATA missing. Run inference rule: query "Tallinn airport IATA code," "airports near Tallinn." FlightsFrom confirms TLL is the only commercial airport. Single dominant gateway → infer TLL. Queue `[info]` flag for Section 11: "IATA inferred as TLL — Lennart Meri Tallinn Airport, Tallinn's only commercial airport per FlightsFrom (May 2026)."
2. Read inputs.
3. Sections 1–6 research follows the canonical query patterns.
4. Section 7 research surfaces less material than Porto — Tallinn has thinner contrary editorial in English-language sources. Sub-questions 2, 3, 4 each get 1–2 substantive claims; sub-question 1 is sparser. Tone coda: "No specific tone risk surfaced during research; default Treverra house voice applies."
5. Section 7 thinness trigger evaluates: 4 claims across 4 sub-questions populated, but 2 sub-questions are at the floor (1 claim each). Trigger borderline — 4 claims meets the ≥3 threshold, but reviewer should know. Queue `[warning]` flag.
6. Compile Section 11: 1 warning (Section 7 thinness), 2 info (IATA inferred, Section 8 first-in-cluster). No treverra-promote-eligible angles surfaced (Tallinn dossier didn't surface programs meeting the four-criterion test).
7. Write `/path/to/working/tallinn_research_dossier.md`.

### Example 3: Multi-airport metro abort

**User invocation:**
> Research the London destination. destination=London, country=United Kingdom, region=europe, templates_path=/path/to/templates, dossier_template_path=/path/to/dossier-template.

**Skill behavior:**
1. Validate inputs. IATA missing. Run inference rule: query "London airport IATA code," "airports near London." FlightsFrom returns LHR, LGW, STN, LCY, SEN — five commercial airports, all with substantial international connectivity.
2. Inference is ambiguous. Abort with: `"IATA missing and inference ambiguous for London. Multiple commercial airports serve this metro: LHR, LGW, STN, LCY, SEN. Specify which IATA to anchor the dossier on and re-invoke."`
3. No dossier file written.

The operator re-invokes with `iata=LHR` (or the IATA they want this dossier anchored to) and the skill proceeds normally.

## Reference files

Bundled with the skill in `references/`:

- **`research-patterns.md`** — operational reference doc: per-section canonical query starter sets, four-tier source taxonomy, per-section tier targets, Section 7 four-question structure with canonical queries per sub-question, Instagram `site:` patterns, IATA inference rule, source-conflict reconciliation, treverra-promote-eligible angle detection criteria. Loaded in Step 1 of every run.

Future bundled resources may include:

- `examples/porto_research_dossier_example.md` — calibration-test reference output, kept as a few-shot anchor for future skill revisions.
