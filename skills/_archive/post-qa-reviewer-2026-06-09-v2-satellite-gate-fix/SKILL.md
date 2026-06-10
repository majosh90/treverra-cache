---
name: post-qa-reviewer
description: Audit a Treverra blog post draft against the brief, the dossier, the hard rules in templates v2.1, and (when present) the drafter sidecar metadata file. Use this skill whenever the user wants to QA, review, audit, validate, or check a Treverra post draft — whether they say "QA the Porto post," "audit this draft," "review the post against the brief," "run the QA gate," or anything similar. Also use when the user has a draft from `post-drafter` OR a polished draft from `post-polisher` and asks what to do next. Consumes draft (with YAML frontmatter), brief, dossier, sidecar metadata, and templates v2.1; produces a structured audit report classifying each finding as pass, fail, warning, or info. Supports all post types including satellites (`satellite-day-card`, `satellite-weekend-card`) per templates v2.1.1, applying satellite-specific checks (voice anchor, sibling deeplink, anchor counts, 2-day cap, stricter cliché filter, FlightCTA-to-hub). Flags issues only — never proposes rewrites.
---

# Post QA Reviewer (v1.2)

## What this skill does

This skill is the final automated gate before admin review. It audits a draft produced by `post-drafter` v1.2 (or its polished form from `post-polisher` v1.2) against four sources of truth: the brief that commissioned the post (the contract), the dossier that sourced its facts (the source-of-record), `treverra_content_templates_v2.1.md` (the rules document), and the drafter sidecar metadata file (`{slug}_drafter_metadata.md`, when present — drafter-flagged concerns surface in the report's metadata footer). It produces a structured audit report classifying each check as `pass`, `fail`, `warning`, or `info`.

Drafter writes; reviewer audits. The two are kept epistemically separate on purpose: a QA skill that also writes or rewrites starts to defend its own work. This skill flags only.

**v1.2 changes from v1.1.** The audit is adapted to the new draft shape from drafter v1.2: YAML frontmatter at the top of the file (containing title, slug, meta_description, post_type, sub_shape, length_floor, destinations, tags, faqs, hero_image_marker/hero_image_url), no body H1, no body `## FAQ` section, no body hero figure, no body drafter-metadata footer. Title comes from frontmatter (check 6.1). FAQ count and shape come from frontmatter (checks 5.7, 6.5). Hero image direction matches against frontmatter (check 6.11). A new check 6.12 enforces that `destinations[0]` matches the brief's primary IATA (Issue 6 Path B contract). A new awareness of the sidecar metadata file surfaces drafter-flagged concerns in the report.

**Satellite support (templates v2.1.1).** Two new post types are audited — `satellite-day-card` and `satellite-weekend-card`. The Treverra gateway hook check (4.2, 4.3) is **conditioned on non-satellite post types** and skipped for satellites; a parallel **satellite voice anchor check** (4.2-sat, 4.3-sat) enforces that the hub is named in the first 150 words and the satellite is framed as a leg of the hub trip. The cliché filter (4.5) adds satellite-only forbidden phrases. The FlightCTA placement check (4.9) adds a satellite rule that `to=` must equal the hub IATA, not the satellite IATA. The image handling check (4.10) accepts the smaller §9 footprint for satellites. New checks: **4.13** (satellite anchor count: 4–7 for day, 8–12 for weekend), **4.14** (satellite Day-N structural cap: zero `Day N` H2s for day cards, exactly 2 for weekend cards with no `Day 3`), **4.15** (sibling deeplink resolution per `brief.sibling_status`). Check 6.12 (destinations primary-first) holds for satellites — for satellite briefs, `brief.destination_iata` equals the hub IATA, so the primary-first rule applies unchanged.

The skill consumes:
- A **draft** (markdown file produced by `post-drafter` v1.2, named `{slug}_draft.md` or similar; OR a polished form from `post-polisher` v1.2 named `{slug}_draft_polished.md`)
- The **brief** that commissioned the draft (markdown file produced by `post-brief-builder`)
- The **dossier** the brief was built from (markdown file matching the destination research dossier template)
- The **drafter sidecar metadata file** at `{dossier_directory}/{slug}_drafter_metadata.md` (optional, but expected for drafts from drafter v1.2)
- **`treverra_content_templates_v2.1.md`** — the rules document (templates v2.1)

The skill produces:
- A **markdown audit report** at `{dossier_directory}/{slug}_qa_report.md` with: top-level verdict, programmatic check results table, judgment findings list, brief-fidelity check results, metadata footer including drafter-flagged concerns from the sidecar

## What this skill does NOT do

- It does NOT propose rewrites. When a check fails, the skill describes the failure with evidence — sentence excerpts, word counts, line numbers — but does not suggest replacement text. Suggesting rewrites would shift the skill's incentive from honest auditing toward producing fixes that look reasonable, and would make it a co-drafter. The admin reviewer rewrites.
- It does NOT modify the draft, the brief, or the dossier. Read-only on all three inputs.
- It does NOT make the publish decision. The verdict (`pass | pass-with-warnings | fail`) is a recommendation. The admin reviewer decides whether to publish, send back for revision, or override a warning.
- It does NOT audit drafts written outside the pipeline. The brief and dossier are required inputs. A hand-authored post that didn't go through `post-brief-builder` and a dossier cannot be audited by this skill — back-fill a brief and dossier first, or accept that the post bypasses the QA gate.
- It does NOT ask the user mid-run for clarification. Headless-compatible: missing or contradictory inputs are surfaced in the report's metadata footer; the audit proceeds with what's available.
- It does NOT write to the production database, push to GitHub, or perform any side-effect outside writing the report file.

## Inputs the skill expects

The user invokes this skill with:

1. **Path to the draft** — markdown file produced by `post-drafter` v1.2, typically `{slug}_draft.md`; or polished form `{slug}_draft_polished.md` from `post-polisher` v1.2.
2. **Path to the brief** — markdown file produced by `post-brief-builder`, named `{slug}_brief.md`. Required.
3. **Path to the dossier** — the same dossier the brief was built from. Required.
4. **Path to `treverra_content_templates_v2.1.md`** — required. (`treverra_content_templates_v2.1.md` may be used as a fallback if v2.1 is not found; v2.1 is canonical post-Phase G.)
5. **Path to the drafter sidecar metadata** at `{dossier_directory}/{slug}_drafter_metadata.md` — optional but expected. If the sidecar is missing, the audit proceeds and the report's metadata footer notes `Sidecar metadata: not found`.

If any of items 1–4 are missing when the skill is invoked, ask once for the missing pieces and proceed. Item 5 (sidecar) is auto-located by convention (`{slug}_drafter_metadata.md` in the dossier directory) — if not found, the audit proceeds.

The brief tells QA-reviewer what was contracted. The dossier tells QA-reviewer what is true. The templates tell QA-reviewer what is allowed. The draft is what's being audited. The sidecar tells QA-reviewer what drafter wasn't fully sure about — these notes are surfaced to the human reviewer, not graded.

## Required reading before auditing

Read these files in this order:

1. **`treverra_content_templates_v2.1.md`** — read fully. The hard-rule lists, type-specific section archetypes, length floors, frontmatter contract, and YAML brief schema are all checked against this file. Never restated from memory.
2. **The brief** at the user-specified path — read fully. The brief's editorial direction (thesis, reader outcome, voice anchor), section list, FAQ count, length floor, tags, primary destination IATA, and `internal_link_candidates` are the contract the draft is audited against. The brief's `direction_status` field tells QA-reviewer whether the editorial direction was reviewer-approved (audit strictly) or only skill-drafted (audit with a `warning` rather than `fail` on thesis-adherence misses).
3. **The dossier** at the user-specified path — read fully. The dossier is the source-of-record for factual claims. Used during the source-traceability check.
4. **The draft** at the user-specified path — read fully. **Parse the YAML frontmatter at the top using a YAML parser (the gate script does this with the `parse_frontmatter` helper).** Extract: title, slug, meta_description, post_type, sub_shape, length_floor, destinations array, tags, faqs array, plus either hero_image_marker (draft mode) or hero_image_url/hero_image_alt/hero_image_caption/hero_image_credit (polished/publish-ready mode). The frontmatter is the structured truth; the body is the prose. Both are audited.
5. **The drafter sidecar** at `{dossier_directory}/{slug}_drafter_metadata.md`, if present. Extract the "Drafter-flagged concerns" list verbatim — this list is surfaced in the audit report's metadata footer for the human reviewer.

Do not start the audit until items 1–4 have been read fully (item 5 is best-effort). Do not partially read and proceed from a summary.

## The audit has two gates: programmatic and judgment

The audit splits into two epistemically distinct phases.

**Programmatic gate (Step 4).** Deterministic checks that can be run by counting things, matching exact strings, or testing regex patterns. These return pass/fail with no interpretation. A failure here means a hard-rule violation — the rule was clear, the count was clear, the draft missed it. Programmatic failures are graded `fail`.

**Judgment gate (Step 5).** Checks that require reading the draft like a human reviewer would. Filler density, voice consistency, factual sourcing strength, "Inspire before you instruct," whether the draft advances the brief's thesis. These return graded findings (`fail | warning | info`) with one-sentence justification per finding.

The structure mirrors `post-drafter`'s Step 5 verification gate but separates the two epistemically — programmatic results are determined by the script, judgment results are determined by reading. Each gate produces its own section of the audit report.

## Step 1: Validate that all four inputs are present and well-formed

Input validation has two tiers. Hard requirements abort the audit; soft requirements proceed with degraded fidelity.

**Hard requirements — audit aborts if missing or malformed.**

- **Draft file** at the provided path. Must be a markdown file. As of v1.2, the draft must begin with a YAML frontmatter block (`---\n...\n---\n`) that contains at least `slug` and `title`. The body must contain at least one `## H2`. The body must NOT contain a `# H1` (the title is in frontmatter — a body H1 is a drafter v1.2 contract violation, but the audit still runs and the issue is flagged in check 6.1 as a fail).
- **Brief file** at the provided path. Must be parseable as a brief-builder output (must contain a fenced YAML block with the brief's structured fields, and must contain an `## Editorial direction` section).
- **Dossier file** at the provided path. Must be structured as the destination research dossier template (must contain sections numbered 0–9, optionally 10, in the expected order).

If any hard requirement is missing or fails the structure check, the skill does NOT run the audit. Instead, it writes a one-line audit report at `{dossier_directory}/{slug}_qa_report.md` (or, if dossier path is missing, at the draft's parent directory) containing:

```markdown
# QA Report: {Title or slug from draft, if extractable}

## Verdict

**cannot audit — missing required input**

Required inputs missing or malformed: {list of failures, e.g., "brief file not found at {path}", "dossier missing Section 3"}.

This skill enforces strict brief-and-dossier fidelity per project decisions. The audit cannot run without both files present and well-formed. Provide the missing inputs and re-invoke.

## Audit metadata

- *Audit attempted:* `{ISO date}`
- *Failure mode:* {input_validation_failure}
```

The skill then stops. It does NOT degrade to a partial audit. The reasoning is that strict brief-fidelity (per project decisions) cannot be strict if the brief is optional — running without the brief produces an audit that masquerades as authoritative while skipping the contract checks. Better to refuse cleanly than to produce a misleading partial report.

This is intentionally stricter than the headless-compatible pattern used elsewhere in the pipeline. Headless compatibility means "do not ask the user mid-run" — it does NOT mean "always produce some output regardless of input quality." A clean refusal is still headless-compatible because it's deterministic and doesn't pause for user input.

**Soft requirements — audit proceeds with a `meta_issue` flag.**

- **`treverra_content_templates_v2.1.md`** at the provided path. If missing or unreadable, the skill falls back to `treverra_content_templates_v2.1.md` if it exists, otherwise to the rules encoded in `post-brief-builder/SKILL.md` and `post-drafter/SKILL.md` (which mirror the templates rule surface). Surface the templates-missing condition as a `meta_issue` in the report's metadata footer. The audit proceeds.
- **Drafter sidecar metadata** at `{dossier_directory}/{slug}_drafter_metadata.md`. If missing, surface `Sidecar metadata: not found` as a `meta_issue`. Common reasons it's missing: the draft was hand-authored or came from a pre-v1.2 drafter. The audit proceeds.

Templates v2.1 is the canonical rules document but the rule surface is also reproduced in the calibrated skills, so a fallback exists. The sidecar is supplementary signal for the human reviewer, not a grading input. Brief and dossier have no equivalent fallback — they're per-post artifacts and cannot be substituted.

## Step 2: Extract the brief's contract and the draft's frontmatter

### 2a: Brief contract

Parse the brief's YAML block. Extract these values, which the strict brief-fidelity gate will check against the draft:

- `post_type`, `sub_shape`
- `title`, `slug`
- `length_floor`
- `sections` (the section list, in order)
- `faqs_seed` (count and content of the FAQ seed list)
- `tags` (the tag list)
- `destination_iata` (the **primary** IATA — used by new check 6.12)
- `related_destinations` (array of IATAs, may be empty)
- `internal_link_candidates` (slugs of existing posts the draft should link to)
- `multi_destination_caveat_required` (true/false)
- `publication_date_visible` (true/false)
- `target_keywords.primary` (the primary keyword)
- `meta_description` (the brief's proposed meta description)
- `hero_image_direction`

Also extract these editorial-direction fields:

- `thesis`, `reader_outcome`, `voice_anchor`
- `direction_status` (`skill_drafted` | `reviewer_approved` | `reviewer_revised`)

If the brief uses `direction_status: skill_drafted`, the judgment gate audits thesis-adherence as `warning`-grade rather than `fail`-grade. Skill-drafted direction was generated without human review and may not be the post's actual editorial position. If the brief is `reviewer_approved` or `reviewer_revised`, thesis-adherence misses are graded `fail`.

**Satellite-specific brief fields** (present only when `post_type` is a satellite type):

- `hub_anchor` (object with `name`, `iata`, `country`) — used by check 4.2-sat to confirm hub name appears in the post's opening
- `satellite_frame` (`day_trip` | `weekend_trip`) — used by checks 4.13, 4.14 for anchor-count and Day-N cap
- `transport_primary_mode` (object) — passed through for context, not directly graded
- `season_windows` (array) — passed through for context, not directly graded
- `sibling_brief_slug` (string or null) — used by check 4.15 to verify the deeplink presence
- `sibling_status` (`planned` | `published` | null) — drives check 4.15 grading (planned → unresolved-link is `info`; published → unresolved-link is `fail`)
- `dossier_signals.off_radar_score` (integer) — passed through, not directly graded

For non-satellite briefs, these fields are absent and the satellite-specific checks (4.2-sat, 4.3-sat, 4.13, 4.14, 4.15) are marked `n/a`.

### 2b: Draft frontmatter

Parse the draft's YAML frontmatter (the block bounded by `---` at the top of the file) using a YAML parser. The gate script's `parse_frontmatter(text)` helper handles this. Extract:

- `slug`, `title`, `meta_description`
- `post_type`, `sub_shape`, `length_floor`
- `destinations` (array of IATAs — `destinations[0]` is the primary per the Issue 6 Path B contract)
- `tags`
- `faqs` (array of `{question, answer}` objects)
- Hero fields, present mode depending on pipeline stage:
  - Draft mode: `hero_image_marker`, `og_image_marker`
  - Polished / publish-ready mode: `hero_image_url`, `og_image_url`, `hero_image_alt`, `hero_image_caption`, `hero_image_credit`

The frontmatter is the structured truth; the body is the prose. Both are audited. Brief-fidelity checks (Step 6) compare frontmatter values to brief values.

## Step 3: Identify exempt structural elements

Before running the programmatic gate, identify and mark structural elements that are exempt from certain checks. The drafter SKILL.md notes these as known exemptions; QA-reviewer must apply them or it will produce false-positive failures.

**Frontmatter block exempt from body checks.** The YAML frontmatter block at the top of the file (between the opening and closing `---` delimiters) is metadata, not body content. Strip it before running word counts, hook detection, cliché filter, honest-pricing checks, per-H2 answer-block checks, and section-list checks. The gate's `parse_frontmatter(text)` helper splits the input into `(frontmatter_dict, body)` for downstream use.

**Polisher report HTML comment exempt from all checks.** If the draft has been processed by `post-polisher`, the body begins with an HTML comment block containing `POLISHER REPORT`. This is metadata, not body content. Strip it entirely before any programmatic check. The gate's `strip_polisher_report()` helper handles this.

**Quick reference blocks exempt from word counts.** Itinerary day sections include a `**Quick reference**` block at the end with bullet-point logistics. These bullets are NOT prose and do NOT count toward the day section's word count or the post's length floor calculation. Identify Quick reference blocks by the bolded `Quick reference` header followed by a bulleted list. Strip them before running word counts.

**Image markers and Figure tags exempt from word counts and prose checks.** `[IMAGE: ...]` body markers (drafter output) and `<Figure></Figure>` tags (polisher output) are not prose. Strip both before running word counts, cliché filter, or honest-pricing checks. The gate's `strip_images()` helper handles both.

**Body H1 — defensive strip.** Drafter v1.2 must NOT emit a body `# H1` (the title is in frontmatter). If a stray body H1 is present (drafter v1.2 contract violation), check 6.1 flags it as a fail, but downstream checks (4.2 hook in first 150 words, etc.) still need to behave sensibly. The gate strips the body H1 line defensively before running prose checks; check 6.1 still receives the unstripped body to detect the violation.

**Body `## FAQ` section — defensive strip.** Drafter v1.2 must NOT emit a body `## FAQ` section (FAQs are in frontmatter). If a stray body FAQ section is present (drafter v1.2 contract violation), the gate strips it defensively before running per-H2 answer-block checks; check 6.5 still detects the duplication.

**Drafter metadata footer — vestigial.** Drafter v1.2 writes metadata to a sidecar file, not as a body footer. If a stray `*Drafter metadata*` footer is present (legacy from pre-v1.2 drafts or hand-authored content), strip it defensively. The gate's `strip_drafter_metadata()` helper remains as a no-op safety net.

**Optional dek/subtitle.** If a post body has a 1–2 sentence italicized line directly under the frontmatter (a dek), it counts toward the length floor and is part of the post body, but it does NOT count as the first H2's answer block.

## Step 4: Run the programmatic gate

**Execute the script — do not Read the script source.** The script (`scripts/qa_programmatic_gate_v2.py`) is the source of truth for the programmatic gate. Invoke with **both** the draft and the real brief (Step 2's brief path):

    python3 scripts/qa_programmatic_gate_v2.py --draft <draft_path> --brief <brief_path>

The `--brief` is required for a real post — the gate parses it for the brief-derived checks (4.1 length floor, 4.7 forbidden phrases, 4.9 FlightCTA count, 4.11 multi-destination, 6.12 destinations primary-first). If `--brief` is omitted the gate falls back to a bundled Porto self-test fixture and prints a warning — never QA a real post that way. (Add `--stage polished` to QA a pre-URL-paste draft where TODOs are still expected.)

It prints a JSON array of check-result dicts. Each dict has `check`, `verdict`, and `evidence` fields. The script handles all stripping (image markers, Figure tags, polisher report, FAQ section, vestigial H1, Quick reference blocks) before running the checks — no manual pre-processing needed.

The 16 checks the script runs:

| # | Check | Verdicts | Notes |
|---|---|---|---|
| 4.1 | Length floor | pass / fail | Compares body word count to brief.length_floor |
| 4.2 | Treverra hook in first 150 words (non-satellite) | pass / fail / n/a | n/a for satellite types |
| 4.2-sat | Satellite voice anchor in first 150 words | pass / fail / n/a | n/a for non-satellite |
| 4.3 | Treverra hook reinforcement | pass / warning / n/a | |
| 4.3-sat | Satellite voice anchor reinforcement | pass / warning / n/a | |
| 4.4 | Per-H2 word minimums | pass / fail | 25-word absolute floor |
| 4.5 | Cliché filter | pass / fail | Stricter list for satellite types |
| 4.6 | Honest pricing language | pass / fail | |
| 4.7 | Brief-forbidden phrases | pass / fail | |
| 4.8 | Source attribution | pass / warning | |
| 4.9 | FlightCTA placement | pass / fail | Satellite: `to={hub_iata}` enforced |
| 4.10 | Image handling | pass / fail / warning | Dual-mode (draft / polished / stuck / empty) |
| 4.11 | Multi-dest tagging | pass / warning / n/a | |
| 4.12 | Frontmatter readiness | pass / fail | All required keys present |
| 4.13 | Satellite anchor count (4–7 day / 8–12 weekend) | pass / fail / n/a | |
| 4.14 | Satellite Day-N H2 cap (0 day / 2 weekend) | pass / fail / n/a | |
| 4.15 | Satellite sibling deeplink | pass / warning / n/a | Grading depends on sibling_status |
| 4.16 | Pipeline vocabulary forbidden | pass / fail / warning | |

For each check the script returns, record the verdict in the audit report (Step 8) and quote evidence from the JSON output. For full rule semantics see the script's docstrings.

**For satellite posts** (`frontmatter.post_type` starts with `satellite-`), additionally read `references/satellite-checks.md` for satellite-specific rule context that helps phrase audit findings.

## Step 5: Run the judgment gate

Programmatic checks have run. The script's output is in hand. Now read the draft as a human reviewer would, with the brief and dossier as reference, and produce graded findings.

The judgment gate has 7 check categories. Each produces zero or more findings. Each finding carries a severity (`fail | warning | info`) and a one-sentence justification.

### 5.1 Inspire before you instruct (structured rubric)

Per the drafter SKILL.md decisions log #13, this is the load-bearing voice rule. Structured rubric:

- **Sensory anchors in opening paragraph.** Does the first paragraph contain at least one sensory or atmospheric anchor — color, light, sound, smell, geography, scale, named landmark? Examples that count: "azulejo-tiled houses cascading down to the river", "where the Douro meets the Atlantic". Examples that don't count: "Porto is one of the cheapest gateways", "fares run $100–$300 below Lisbon".
- **Named places in opening paragraph.** Does the first paragraph name at least one specific place (city, neighborhood, landmark, river, district) beyond the destination itself?
- **Ordering: desire before tactics.** Is at least one desirability anchor (sensory or named-place) introduced BEFORE the first tactical detail (fare, transit time, airport, train, distance)?

Grading:
- **Fail** if zero of the three pass — opening leads with tactics and contains no sensory or place-anchored language.
- **Warning** if one of the three passes — opening is mostly tactical with token atmospheric content.
- **Pass** if two or three pass.

This is the highest-priority judgment finding. A `fail` here is the most serious quality issue QA-reviewer can report, even though it's graded by a structured rubric rather than holistic feel.

### 5.2 Thesis adherence

Read the brief's `thesis` and `reader_outcome`. Read the post.

- Does the post argue the thesis, or only describe the destination?
- Does the post enable the reader outcome — could the reader actually do what the brief said they should be able to do after reading?

Grading:
- **Fail** if the post is descriptive-only (no clear position), OR if the post argues a thesis but it's a different thesis than the brief's.
- **Warning** if the post argues the brief's thesis but weakly (hedged, buried, or only present in 1–2 sentences).
- **Pass** if the post argues the brief's thesis clearly across multiple sections.

If `direction_status: skill_drafted`, downgrade `fail` findings to `warning` (the brief's editorial direction may not have been reviewed and may not represent the actual intent).

### 5.3 Voice consistency

Read the brief's `voice_anchor`. Read the post.

- Does the post sound like it was written in the voice the brief specified?
- Are there sections where the voice slips (e.g., a confident voice anchor but a hedged section, an "owned not hedged" anchor but a section that hedges)?

Grading:
- **Fail** if the dominant voice contradicts the anchor (e.g., the anchor calls for confidence but the post hedges throughout).
- **Warning** if the voice is mostly consistent but slips in one or two sections.
- **Info** if voice is consistent.

### 5.4 Filler density

Per templates v2.1 (formalized in v2 changes #5), filler-density check is formalized. Read each H2 section.

- Are there sentences that begin with transitional phrases used in succession (`As we discussed`, `It's worth noting`, `On the other hand`)?
- Are there three or more consecutive sentences with no specific named entity, number, or concrete detail?
- Does the post repeat the same point across multiple sections?
- Does the post contain vague universalist sentences (`Travel is a wonderful way to broaden your horizons`)?

Grading:
- **Warning** for each section flagged with filler patterns. List the section name and the pattern.
- **Info** if filler is rare and isolated (1–2 sentences across the whole post).

### 5.5 Source traceability

For each non-trivial factual claim in the post (prices, hours, distances, statistical claims, attributions), check whether the dossier supports it.

- Does the cited source match the dossier's source for that claim?
- Are there factual claims in the post that don't appear in the dossier at all?
- Are there factual claims with weak dossier sourcing (single Tripadvisor review, anonymous blog post) that the post presents without hedging?

Grading:
- **Fail** if any factual claim in the post is not traceable to the dossier (drafter inventing facts).
- **Warning** if a claim is dossier-traceable but cited differently in the post than in the dossier (different source, different date, different number).
- **Warning** if a claim has weak dossier sourcing and the post presents it without appropriate hedging.
- **Info** if all factual claims trace cleanly.

### 5.6 Tone failures

Read the post for these tone patterns templates v2.1 explicitly forbids:

- Gatekeeping language (`Most tourists don't know this, but...` in a way that sounds superior).
- Hedged claims that should be owned (`Porto could be considered...` instead of `Porto is...`).
- Overpromising (`guaranteed savings`, `you'll definitely save`).
- Apologetic disclaimers about the gateway thesis (the post should not constantly remind the reader that traditional flying is fine).

Grading:
- **Warning** for each tone failure found, with sentence excerpt.
- **Fail** if 4+ tone failures across the post (suggests systemic voice problem).

### 5.7 FAQ quality

Read the post's FAQ entries from frontmatter `faqs:` (not from body — body has no FAQ section as of v1.2) against templates v2.1 FAQ rules and the brief's `faqs_seed`.

- Is the FAQ count within the type-specific range (v2.1.2 expanded ranges: itinerary 4–8, listicle 3–7, treverra-promote definitional 5–9, treverra-promote comparative 4–8, satellite-day-card 3–7, satellite-weekend-card 4–8)? **Note:** under strict brief-fidelity, the brief's `faqs_seed` count is the binding number — count mismatch is a `fail` per check 6.5. The expanded high-end accommodates Rule B cultural-FAQ additions.
- Does each FAQ `answer:` fall in the 40–80 word range?
- Are FAQ answers specific (logistics, comparisons, trip-shape questions, cultural-term explanations) rather than generic ("Is X worth visiting?")?

Grading:
- **Warning** for each FAQ answer outside the 40–80 word range.
- **Warning** if any FAQ is generic-feeling.
- **Info** if FAQ entries are solid.

### 5.8 Cultural-term handling (Rule B — templates v2.1.2, judgment, all post types)

Walk the body prose. For each culturally-specific term a first-time traveler to the destination wouldn't know — regional cuisine names, architecture style names, festival names, religious/spiritual practices, regional crafts, music genres, traditional dress, regional landscape types — confirm the post does one of:

1. **Inline parenthetical translation/explanation on first use** (preferred for short definitions): `açorda alentejana (a coriander-and-egg bread soup)`, `Manueline (a late-Gothic Portuguese style of the early 1500s)`
2. **Dedicated FAQ entry in frontmatter** (preferred when the term anchors multiple sections or warrants 40–80 words): `"What is choco frito?"`, `"What is porco preto?"`

**Detection heuristic** (judgment, not deterministic — there's no fixed list of "exotic to a first-time traveler" terms; what counts depends on the destination and likely baseline):

- Non-English words appearing in body prose
- English words used with destination-specific meaning a US/UK reader wouldn't catch
- Common categories to watch: regional cuisine (`açorda`, `petisco`, `taberna`, `tasca`, `ginjinha`); architecture (`Manueline`, `azulejo`, `pombalino`); festivals (`Festa de São João`, `vindima`); music/dance (`Fado`, `flamenco`); religious (`santuário`, `romaria`); wine/drink (`moscatel`, `vinho verde`); geography (`serra`, `ria`, `montado`)

Grading:
- **Fail** if a culturally-specific term appears in body prose **without** inline parenthetical AND **without** dedicated FAQ entry. List the term and the first occurrence with line context.
- **Warning** if a culturally-specific term has only a partial / vague treatment (e.g., the term is mentioned but the parenthetical doesn't actually explain what it is).
- **Info** if all culturally-specific terms are properly handled.

Evidence: per-term entry — term, first-occurrence excerpt, treatment found (`inline-parenthetical` / `dedicated-faq` / `none`), verdict.

## Step 6: Run the strict brief-fidelity gate

Strict brief-fidelity per the project's QA decisions. Each check is a hard contract check — if the draft deviates from the brief, it's a fail unless explicitly noted otherwise.

### 6.1 Title

- **Fail** if frontmatter `title` ≠ brief `title`.
- **Fail** if the body contains a `# H1` line. Drafter v1.2 must NOT emit a body H1; the title is rendered from frontmatter only. A body H1 would render the title twice on the published page.

### 6.2 Slug

- The draft file is named `{slug}_draft.md` per drafter convention. Extract slug from filename.
- **Fail** if filename slug ≠ brief `slug` OR frontmatter `slug` ≠ brief `slug`.

### 6.3 Section list

- Extract H2 sections from the draft body. As of v1.2 there is no body FAQ section to exclude (FAQs are in frontmatter).
- Compare to brief's `sections` list (excluding `flight_cta_*` and `faq` entries — flight CTA presence is checked in 4.9, FAQ presence is checked in 6.5).
- **Fail** if any brief section is missing from the draft.
- **Fail** if the draft adds an H2 not in the brief.
- **Warning** if draft section order differs from brief section order.
- Evidence: side-by-side comparison.

### 6.4 Length floor

- Already checked programmatically in 4.1. Cross-reference: brief's `length_floor` matches the floor used in 4.1, AND frontmatter `length_floor` matches brief's `length_floor`. **Fail** if the floors differ across any of those three (means the script used a wrong floor, OR drafter wrote the wrong floor into frontmatter).

### 6.5 FAQ count

- Count entries in frontmatter `faqs:` (the body has no FAQ section in v1.2).
- Compare to length of brief's `faqs_seed` list.
- **Fail** if counts differ. Strict fidelity: if the brief specifies 4 FAQs, the frontmatter must have 4. Polishing wording is fine; changing count is not.
- **Fail** if the body contains a `## FAQ` heading. Drafter v1.2 must NOT emit a body FAQ section; the blog template renders `posts.faqs` from frontmatter. A body FAQ section would render the FAQ twice on the published page.

### 6.6 Tags

- Drafter does not write tags into the post body — tags are metadata managed by the admin UI. This check is **not applicable** at the draft-file level. Move tag verification to the admin review step.
- Report as `not applicable — tags managed at admin UI level`.

### 6.7 internal_link_candidates

- For each slug in brief's `internal_link_candidates`, search the draft for a Markdown link with that slug (`/blog/{slug}`).
- **Warning** if any candidate is missing — internal-link candidates are advisory, not contractual. Drafter has discretion on whether each link makes editorial sense.
- (Decision rationale: marking these as `fail` would be too strict, since the brief produces them as candidates, not requirements.)

### 6.8 multi_destination_caveat_required

- Already checked programmatically in 4.11.

### 6.9 publication_date_visible

- Already checked programmatically in 4.11.

### 6.10 Primary keyword presence

- Search the draft for the brief's `target_keywords.primary` (case-insensitive, exact phrase).
- **Fail** if zero matches in title + first 200 words of body.
- **Warning** if zero matches in remainder of body.

### 6.11 Hero image matches brief's hero_image_direction

This check is dual-mode the same way 4.10 is. In v1.2 the hero lives in frontmatter — `hero_image_marker:` (draft mode) or the resolved `hero_image_alt` + `hero_image_caption` (polished/publish-ready mode).

**Draft mode** (when frontmatter has `hero_image_marker:`):
- Read frontmatter `hero_image_marker` value.
- Compare to the brief's `hero_image_direction`.
- **Warning** if the descriptions diverge substantively (different subject, different mood, different framing). Drafter has some discretion here, so this is a warning rather than a fail.
- **Fail** if `hero_image_marker` is missing or empty (cross-reference to 4.10).

**Polished mode** (when frontmatter has `hero_image_url:`):
- Concatenate frontmatter `hero_image_alt` and `hero_image_caption`.
- Compare to the brief's `hero_image_direction`.
- **Warning** if the alt+caption diverges substantively from the brief's direction. Polisher derives both from the original marker depiction, so the same divergence semantics apply.
- **Fail** if `hero_image_url` is missing or any of `hero_image_alt`/`hero_image_caption` is missing (cross-reference to 4.10).

**Stuck or empty mode:** This check inherits the 4.10 verdict — no separate finding.

### 6.12 Destinations array primary-first contract (NEW in v1.2)

This check enforces the Issue 6 Path B contract from the Phase G SKILL handoff: drafter must emit the primary IATA as the first entry in the frontmatter `destinations:` array, with related IATAs after. The blog template's destination badge query orders by `created_at` ascending and takes the first row, so insertion order = display order = primary first.

- Read frontmatter `destinations` array.
- Read brief `destination_iata` (the primary).
- **Fail** if `frontmatter.destinations[0]` ≠ brief `destination_iata` (case-insensitive, trimmed).
- **Warning** if any of brief's `related_destinations` are missing from `frontmatter.destinations[1..]` (drafter has some discretion to drop related destinations that aren't load-bearing — warning, not fail).
- **Warning** if `frontmatter.destinations` contains an IATA not in `{brief.destination_iata} ∪ brief.related_destinations` (drafter added a destination not commissioned by the brief).
- For multi-destination listicles where the brief has no single primary (the brief's `destination_iata` may be null in this case): **fail if** `frontmatter.destinations` is empty; **info** for ordering otherwise.

**Satellite handling.** For satellite post types, the brief's `destination_iata` equals the **hub IATA** (per templates v2.1.1 — the hub IS the primary destination from the flight perspective for satellite posts). The check applies unchanged: `frontmatter.destinations[0]` must equal `brief.destination_iata`, which for satellites means the hub IATA. The satellite's own IATA (when one exists; many satellites have no commercial airport) appears in `destinations[1]` per `brief.related_destinations`. No satellite-specific exception to this check — the rule reuses the existing primary-first contract, with the redefinition of "primary" happening at the brief level rather than the contract level.

- Evidence: brief primary, frontmatter destinations array, primary-position match verdict.

## Step 7: Compose the verdict

Top-level verdict logic:

- **`fail`** if any programmatic check failed OR any judgment check is graded `fail` OR any brief-fidelity check failed.
- **`pass-with-warnings`** if no `fail`s but ≥1 `warning` finding.
- **`pass`** if zero `fail` findings and zero `warning` findings.

`info` findings do NOT affect the verdict. They are informational signals to the reviewer and never block publish on their own. Check 4.8 (source attribution heuristic) is the canonical example — it always produces `info`-grade output.

The verdict is a recommendation to the admin reviewer, not a blocking decision. Even a `fail` verdict can be overridden by the admin reviewer if they decide the failure is acceptable (e.g., a 21-word answer block in a section where 21 words is genuinely the right length).

## Verdict

**{pass | pass-with-warnings | fail}**

{1–3 sentence summary of the most important findings. If `fail`, name the failures. If `pass-with-warnings`, name the warnings worth attention. If `pass`, brief confirmation.}

## Programmatic gate

| Check | Result | Evidence |
|---|---|---|
| 4.1 Length floor | {pass\|fail} | {evidence} |
| 4.2 Treverra gateway hook in first 150 words | {pass\|fail\|n/a} | {evidence; n/a for satellite types} |
| 4.2-sat Satellite voice anchor in first 150 words | {pass\|fail\|n/a} | {evidence; n/a for non-satellite types} |
| 4.3 Treverra gateway hook reinforcement | {pass\|fail\|n/a} | {evidence; n/a for satellite types} |
| 4.3-sat Satellite voice anchor reinforcement in body | {pass\|fail\|n/a} | {evidence; n/a for non-satellite types} |
| 4.4 Per-H2 answer blocks | {pass\|warning\|fail} | {evidence} |
| 4.5 Cliché filter (incl. satellite-only phrases when applicable) | {pass\|warning\|fail} | {evidence} |
| 4.6 Honest pricing language | {pass\|warning\|fail} | {evidence} |
| 4.7 Brief's notes-for-drafter forbidden phrases | {pass\|fail} | {evidence} |
| 4.8 Source attribution format | info | {N flagged sentences as candidates — never produces fail/warning} |
| 4.9 FlightCTA placement (incl. hub-IATA check for satellites) | {pass\|fail} | {evidence} |
| 4.10 Image handling | {pass\|warning\|fail} | {evidence: mode, marker/figure counts, findings} |
| 4.11 Multi-destination listicle constraints | {pass\|fail\|n/a} | {evidence} |
| 4.12 Frontmatter readiness | {pass\|warning\|fail\|skipped} | {evidence: frontmatter present/absent, findings} |
| 4.13 Satellite anchor count | {pass\|fail\|n/a} | {evidence: H3 count vs. 4–7 (day) or 8–12 (weekend); n/a for non-satellite} |
| 4.14 Satellite Day-N structural cap | {pass\|fail\|n/a} | {evidence: count of `Day N` H2s vs. expected; n/a for non-satellite} |
| 4.15 Sibling deeplink resolution | {pass\|warning\|info\|fail\|n/a} | {evidence: deeplink presence, sibling_status, location} |
| 4.16 Pipeline vocabulary forbidden (Rule A) | {pass\|warning\|fail} | {evidence: per-phrase count, sentence excerpts} |

### Per-H2 answer block detail

| H2 | Opener word count | Verdict |
|---|---|---|
| {section name} | {N} | {pass\|warning\|fail} |
| ... | ... | ... |

## Judgment gate

### 5.1 Inspire before you instruct
**{pass | warning | fail}** — {one-sentence justification with rubric breakdown: sensory anchors {pass/fail}, named places {pass/fail}, ordering {pass/fail}}

### 5.2 Thesis adherence
**{pass | warning | fail}** — {one-sentence justification, citing specific sections that do or don't advance the brief's thesis}

{Continue for 5.3–5.7. Each section: severity, one-sentence justification, evidence excerpt where applicable.}

### Detailed findings

{Numbered list of every finding from 5.1–5.7 with severity, justification, evidence.}

1. **[fail | warning | info] [check #]** {Finding description.} Evidence: "{excerpt from draft}"
2. ...

## Strict brief-fidelity gate

| Check | Result | Evidence |
|---|---|---|
| 6.1 Title (frontmatter + no body H1) | {pass\|fail} | {evidence} |
| 6.2 Slug | {pass\|fail} | {evidence} |
| 6.3 Section list | {pass\|warning\|fail} | {evidence} |
| 6.4 Length floor cross-reference | {pass\|fail} | {evidence} |
| 6.5 FAQ count (frontmatter + no body FAQ) | {pass\|fail} | {evidence} |
| 6.6 Tags | n/a | tags managed at admin UI level |
| 6.7 internal_link_candidates | {pass\|warning} | {evidence} |
| 6.8 multi_destination_caveat | {see 4.11} | — |
| 6.9 publication_date_visible | {see 4.11} | — |
| 6.10 Primary keyword presence | {pass\|warning\|fail} | {evidence} |
| 6.11 Hero image (frontmatter marker or URL slots) | {pass\|warning\|fail} | {evidence: source mode, brief direction, found content} |
| 6.12 Destinations primary-first | {pass\|warning\|fail} | {evidence: brief primary, frontmatter destinations[0]} |

## Counts summary

- **Fails:** {N}
- **Warnings:** {N}
- **Info findings:** {N}
- **Not applicable:** {N}

## Audit metadata

- *Draft audited:* `{path-to-draft}`
- *Brief consulted:* `{path-to-brief}`
- *Dossier consulted:* `{path-to-dossier}`
- *Templates consulted:* `treverra_content_templates_v2.1.md`
- *Sidecar metadata:* `{path-to-sidecar}` (or `not found`)
- *Drafter version:* `{from sidecar, e.g., "post-drafter v1.2"}` (or `unknown — sidecar not found`)
- *Drafter-flagged concerns (from sidecar):*
  {Verbatim list from sidecar's "Drafter-flagged concerns" section, or "None — clean draft" if sidecar reports no concerns, or "Unavailable — sidecar not found" if missing.}
- *Editorial direction status:* `{skill_drafted | reviewer_approved | reviewer_revised}` — {if skill_drafted: "thesis-adherence findings downgraded to warning per skill rules"}
- *Audited:* `{ISO date}`
- *Meta issues:* {numbered list of input-validation issues from Step 1, or "None — all inputs well-formed".}
```

## Step 8: Write the audit report

Read `references/qa_report_template.md` for the report skeleton. Fill in:
- Findings tables for each gate, drawing evidence from Step 4 JSON output and Step 5/6 judgments
- A verdict line per Step 7
- Counts at the bottom (used by post-publish-flow gate — must include `Fails: N` and `Warnings: N` lines)

Column structure and heading hierarchy are fixed; downstream parsers depend on the exact format. Do not vary them.

## Voice and tone notes for the skill itself

- **Be precise, not rhetorical.** A QA report is read by an admin reviewer who is making a publish/revise decision. Every finding should be specific enough to act on.
- **Quote evidence.** When a check fails, quote the offending text. The admin reviewer should be able to find the failure in the draft without searching.
- **Don't suggest rewrites.** Even when the failure is obvious and the fix would be a single sentence, don't write it. The admin reviewer rewrites.
- **Be honest about heuristic limits.** Some programmatic checks are heuristic (factual-claim detection in 4.8, weak-source detection in 5.5). When a finding is heuristic, say so — the admin reviewer can dismiss false positives if the heuristic flagged something that isn't actually a problem.
- **Don't pad findings.** If a section has zero issues, the report should say so in one line. A QA report that lists trivial findings to look thorough is worse than one that's brief and honest.
- **Maintain the producer-auditor separation.** Drafter and QA-reviewer are separate skills for a reason. Don't soften failures because the draft is "mostly good." Don't grade harshly because the draft missed one thing.

## Reference files

When implemented, this skill folder may include:

- `references/forbidden-phrases.json` — extracted lists of cliché filter phrases, honest pricing forbidden phrases, hook vocabulary, for the programmatic script to load deterministically rather than re-parsing templates v2.1 each run
- `examples/porto_qa_report_example.md` — the calibration audit report for the Porto draft v2, kept as a reference for what good output looks like

These are optional bundled resources. The skill works without them but reads them when present.
