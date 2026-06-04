---
name: satellite-researcher
description: Produce a satellite research dossier for a Treverra blog destination that orbits a major international airport hub within a 2-hour journey. Use this skill whenever the user wants to research small cities or towns near a hub for day-trip or weekend-trip posts — whether they say "research satellites of Lisbon," "satellite dossier for Évora," "satellites within 2 hours of Madrid," "scope satellites of {hub}," or anything similar. Also use when the user references Treverra's content engine pipeline and asks about excursion-from-hub posts. Runs in two modes: list mode (caller provides specific satellites and the hub) and hub mode (caller provides only a hub; emits a triage list first, then deep-researches operator-selected keepers on a second invocation). Produces dossiers matching `destination_research_dossier_template.md` with satellite-specific extension fields (Section 0.5), plus a triage file in hub mode. Consumed downstream by `editorial-planner`.
---

# Satellite Researcher

## What this skill does

This skill produces research dossiers on small cities and towns that orbit a major international airport hub within a 2-hour journey. It exists alongside `destination-researcher`, which handles hub destinations and gateway-thesis cities. Satellite dossiers fan out into day-trip and/or weekend-trip idea cards downstream — they give the Treverra content engine a path for destinations that don't earn a hub thesis on their own but still offer a worthwhile excursion for a traveler already flying into a nearby hub.

The skill runs in two modes:

- **List mode** — the caller supplies one or more named satellites and the hub they orbit. The skill produces a full satellite dossier per satellite.
- **Hub mode** — the caller supplies only a hub. The skill runs a Phase 1 triage pass (one-line cards on up to `max_satellites` candidates) and writes a triage file. The operator reviews, selects keepers, and re-invokes the skill in list mode with those keepers for Phase 2 deep research. Hub mode does NOT pause mid-run; it terminates after Phase 1 and the second invocation runs as list mode. This preserves the headless-compatibility rule the rest of the pipeline holds.

The skill performs tier-aware web research using the same four-tier source taxonomy and `site:` query patterns as `destination-researcher`, with satellite-specific operational rules layered on top: the off-the-radar scoring rubric, the hub-uniqueness cultural-draw comparison, the day-vs-weekend decision tree, the logistical-friction transport-mode rubric, the seasonality event-window capture, and the skip-verdict criteria.

The skill consumes:
- A **hub identifier** (hub name, hub IATA, country, region) — required in both modes
- A **satellite list** (list mode only) — one or more satellite names tied to the hub
- A **`max_satellites` cap** (hub mode only, default 12) — bound on Phase 1 search size
- **`destination_research_dossier_template.md`** — the base output structure contract (reused unchanged from destination-researcher)
- **`treverra_content_templates_v2.1.md`** — the rules document (cliché filter, honest-pricing language, voice constraints)
- **`references/research-patterns.md`** — this skill's own operational reference (off-radar score signals, hub-uniqueness rubric, day-vs-weekend rules, transport-mode patterns, skip-verdict criteria)
- **`references/satellite_extension_template.md`** — the satellite-specific extension fields appended to the base dossier (hub_anchor, off_radar_score, transport_modes, recommended_card_types, season_windows, sibling_card_link_target, skip_verdict)
- **(Optional) a `research_seed`** — freeform markdown with starter URLs, known-good local sources, or competitor coverage the skill should read first

The skill produces:
- **In list mode** — one markdown dossier file per satellite at `{output_directory}/{satellite_slug}_satellite_dossier.md`. Each dossier matches the base destination-researcher template (Sections 0–11) with the satellite extension fields populated in a new **Section 0.5 — Satellite metadata** between Section 0 and Section 1.
- **In hub mode** — a single triage file at `{output_directory}/{hub_slug}_satellite_triage.md` containing one-line cards on up to `max_satellites` candidates. No per-satellite dossiers are written in hub mode.

## What this skill does NOT do

- It does NOT ask the user mid-run for clarification, even in hub mode. Phase 1 emits the triage file and terminates; the operator re-invokes for Phase 2.
- It does NOT modify the base dossier template, the rules document, the extension template, or any input file. Read-only on all inputs.
- It does NOT produce hub dossiers. Hub research is `destination-researcher`'s job. Satellite-researcher refuses if the supplied hub matches a destination that already has a hub dossier and the operator appears to be trying to re-research the hub itself (the skill checks by name + IATA against `output_directory`; if a file named `{hub_slug}_research_dossier.md` exists, it surfaces this in flagged_issues but proceeds — the operator may legitimately want satellite work around an already-researched hub).
- It does NOT auto-skip on a low off-radar score. The score is advisory, surfaced in the dossier and triage card. The operator decides whether to commission a card despite the heavy coverage (a specific angle no one's written about may still earn a post). The skip verdict is independent — it fires when the cultural draw is thin, duplicates the hub, or logistics are prohibitive, regardless of off-radar score.
- It does NOT spend additional search budget expanding the cultural-draw rationale beyond the dossier-support bar. If the draw is borderline-unique relative to the hub, the skill notes the borderline status in Section 7 and surfaces it in flagged_issues; it does not invent stronger uniqueness.
- It does NOT write to the production database, push to GitHub, or perform any side-effect outside writing the output dossier or triage file.
- It does NOT overwrite an existing output file. If the target path exists, the skill aborts so a hand-authored or prior-run output cannot be silently destroyed.
- It does NOT enumerate idea cards — that's `editorial-planner`'s job. The skill emits the `recommended_card_types` field to advise the planner; the planner decides what to commission.

## Inputs the skill expects

The user invokes this skill with:

1. **mode** (enum, hard-required) — one of `list` or `hub`. Determines the workflow branch.
2. **hub** (string, hard-required) — the hub destination name (e.g., "Lisbon"). The hub the satellites orbit.
3. **hub_iata** (string, soft-required with inference fallback) — the hub's primary commercial airport IATA. If missing, the skill runs the IATA inference rule per `references/research-patterns.md` §1 (same logic as destination-researcher). Ambiguous inference (multi-airport metros) aborts.
4. **country** (string, hard-required) — the hub's country. Most satellites will be in the same country, but cross-border satellites are allowed (e.g., satellites of Geneva crossing into France).
5. **region** (enum, hard-required) — one of `europe | north-america | south-america | asia | oceania | africa | middle-east | central-america | caribbean | central-asia`.
6. **satellites** (list of strings, hard-required in list mode, must be absent in hub mode) — one or more satellite names. Multi-word names accepted as strings.
7. **max_satellites** (integer, soft-required in hub mode, must be absent in list mode) — cap on Phase 1 triage candidate count. Default 12. Hard ceiling 20 to prevent runaway Phase 1 search budgets.
8. **templates_path** (path, hard-required) — path to `treverra_content_templates_v2.1.md`.
9. **dossier_template_path** (path, hard-required) — path to `destination_research_dossier_template.md`.
10. **output_directory** (path, soft-required) — where to write the dossier(s) or triage file. Default: templates_path's parent directory.
11. **satellite_slug** (string, soft-required, list mode only when satellites has length 1) — used for the single output filename. Default: slugified satellite name. Ignored if satellites has length >1; each satellite slugs its own name.
12. **hub_slug** (string, soft-required, hub mode only) — used for the triage filename. Default: slugified hub name.
13. **research_seed** (path, optional) — freeform markdown with starter URLs, known-good local sources, or competitor coverage the skill should consult first.

**Mode validation:** if `mode=list` but `satellites` is missing or empty, abort. If `mode=hub` but `satellites` is supplied, abort with: `"hub mode does not accept a satellites list. Use list mode to research specific satellites."`

**Hard-required check:** if `mode`, `hub`, `country`, `region`, `templates_path`, or `dossier_template_path` is missing, abort with the standard missing-input message.

## Required reading before research begins

Read these files in this order. Do not skip. Do not reorder.

1. **`treverra_content_templates_v2.1.md`** — the rules document. Pay particular attention to the cliché filter and voice constraints. Satellite posts are especially vulnerable to "hidden gem" framing — the skill must not seed that phrasing into research output.
2. **`destination_research_dossier_template.md`** — the base output structure (Sections 0–11). The satellite dossier uses this template unchanged for Sections 0 and 1–11; the satellite extensions live in a new Section 0.5.
3. **`references/research-patterns.md`** (this skill's own) — operational reference for off-radar scoring signals, hub-uniqueness rubric, day-vs-weekend rules, transport-mode evaluation, skip-verdict criteria, seasonality capture, and the satellite-specific tier-target overrides.
4. **`references/satellite_extension_template.md`** (this skill's own) — the structured field set populated into Section 0.5.
5. **`research_seed`** if supplied — operator-controlled starter context.

## Construction workflow

The workflow branches on mode at Step 2.

### Step 1: Validate inputs and resolve hub IATA

- Hard-required check per Inputs §1.
- Mode validation (list-mode satellites present; hub-mode satellites absent).
- Templates and dossier-template existence checks.
- Skill internal artifact checks: `references/research-patterns.md` and `references/satellite_extension_template.md` must both exist.
- Output path collision checks:
  - List mode: for each satellite, compute `{output_directory}/{satellite_slug}_satellite_dossier.md`. If any exist, abort listing the colliding paths.
  - Hub mode: compute `{output_directory}/{hub_slug}_satellite_triage.md`. If it exists, abort.
- Hub IATA resolution: if `hub_iata` supplied, accept. Otherwise run the IATA inference rule per `references/research-patterns.md` §1. Single dominant gateway → proceed with an `[info]` flag for any dossiers produced. Multi-airport or contested → abort.
- Hub dossier coexistence check (informational only): if `{output_directory}/{hub_slug}_research_dossier.md` exists, queue an `[info]` flag noting that a hub dossier coexists. Proceed normally.

### Step 2: Branch on mode

- If `mode=hub` → execute Steps 3H–6H, then terminate.
- If `mode=list` → skip to Step 3L.

---

### Hub-mode Phase 1: Triage

#### Step 3H: Discover candidate satellites

Apply the candidate-discovery query set from `references/research-patterns.md` §2:

- `day trips from {hub}`
- `weekend trips from {hub}`
- `towns near {hub}`
- `villages near {hub}`
- `{hub} excursions 2 hours`
- `best day trips from {hub} train`
- `where to go near {hub} not touristy`
- `site:reddit.com "day trip from {hub}"`
- `site:reddit.com "weekend from {hub}"`

Collect candidate names. Deduplicate (e.g., "Sintra" surfacing multiple times collapses to one entry). Verify each candidate is within a 2-hour journey by at least one mode (rail, bus, drive); drop candidates that fail this check with a one-line note in flagged_issues. Cap the survivor list at `max_satellites` (default 12, hard ceiling 20). If fewer than `max_satellites` survivors exist after dedup and verification, proceed with what's available — do not pad.

**Search budget for Step 3H:** 6–10 searches.

#### Step 4H: Score each candidate (triage depth)

For each surviving candidate, gather just enough to populate a triage card. Per candidate:

- **Distance/time** from the hub (primary mode + duration). Use Rome2Rio or operator official data.
- **Quick off-radar score** (1–10) from a fast version of the four-signal rubric in `references/research-patterns.md` §3. At triage depth, this is a coarse approximation; the dossier in Phase 2 will refine it.
- **One-line cultural draw** — what specifically the satellite offers (cuisine, period architecture, festival, craft, landscape) in 10–15 words. If nothing specific surfaces, write "no specific draw surfaced in triage."
- **Day / weekend / both hint** — coarse call based on apparent sight density. Refined in Phase 2.
- **Verdict** — `research` or `skip`. Skip recommended if: cultural draw is thin/generic, draw duplicates the hub obviously, OR logistics are prohibitive (4+ hour total round-trip, expensive private transport only). Include a one-line skip reason.

**Search budget for Step 4H:** 3–5 searches per candidate (signals + distance + one verification query). For 12 candidates, ~40–60 searches total. Hard aggregate ceiling for Step 4H: 90 searches.

#### Step 5H: Compose the triage file

Write `{output_directory}/{hub_slug}_satellite_triage.md` per the triage template:

```markdown
# Satellite triage — {hub} ({hub_iata})

**Date:** {YYYY-MM-DD}
**Skill:** satellite-researcher v1, hub mode
**Candidates surfaced:** {N}
**Search budget consumed:** {N searches}

---

| # | Satellite | Time from hub | Mode | Off-radar (1–10) | Cultural draw (one line) | Day/Wknd/Both | Verdict | Skip reason (if applicable) |
|---|---|---|---|---|---|---|---|---|
| 1 | {name} | {duration} | {mode} | {score} | {draw} | {hint} | research/skip | {reason} |
| ... | | | | | | | | |

## Notes
{any candidate that was dropped for failing the 2-hour check, with one-line reason}

## Next step
To proceed, re-invoke satellite-researcher in list mode with the satellites you want deeply researched:

`mode=list hub={hub} hub_iata={hub_iata} country={country} region={region} satellites=[...keepers...] templates_path=... dossier_template_path=...`
```

#### Step 6H: Terminate hub mode

Hub mode ends here. No per-satellite dossiers are written. The operator reviews the triage and re-invokes in list mode.

---

### List-mode workflow

#### Step 3L: Set the satellite-research plan

For each satellite in the input list, the skill will produce one dossier. Initialize per-satellite search counters. Aggregate search budget across all satellites: 50–90 searches per satellite soft target, 110 hard ceiling per satellite. If multiple satellites are requested in a single invocation, the skill processes them sequentially.

#### Step 4L: Per satellite, run the dossier workflow

Repeat Steps 5L–18L for each satellite.

#### Step 5L: Score off-the-radar (full depth)

Apply the four-signal rubric per `references/research-patterns.md` §3:

- Editorial article count in last 24 months (lower → higher score)
- Major guidebook presence (Lonely Planet, Rick Steves, NYT 36 Hours, Frommer's; less coverage → higher score)
- Instagram hashtag density for top sights (lower → higher score)
- TripAdvisor top-3-sight review velocity (lower → higher score)

Score each signal 1–10. Composite score = equal-weight average, rounded to nearest integer. Capture the per-signal breakdown for the dossier's `off_radar_score.signals_breakdown` field.

**Search budget for Step 5L:** 4–8 searches per satellite.

#### Step 6L: Evaluate cultural draw uniqueness vs hub

Apply the hub-uniqueness rubric per `references/research-patterns.md` §4. For each candidate cultural draw at the satellite, check whether it's available at the hub itself (cuisine, museum/period, festival type, craft tradition, landscape category). Capture for each draw:

- The draw (one sentence).
- Whether it duplicates the hub (yes / partial / no).
- If partial or yes, what specifically differs (the angle that still earns the trip, or the admission that the draw doesn't).

**Search budget for Step 6L:** 3–6 searches per satellite.

#### Step 7L: Decide day / weekend / both / skip

Apply the day-vs-weekend decision tree per `references/research-patterns.md` §5:

- `day_trip` only — total worthwhile sight + meal time fits a single-day round-trip with last-transport margin.
- `weekend_trip` only — overnight unlocks meaningfully more (night atmosphere, sunrise sight, second-day cluster) AND day frame doesn't work.
- `[day_trip, weekend_trip]` — day works AND weekend unlocks more (the common case for keepers).
- `[]` (skip verdict) — cultural draw is thin, duplicates the hub, OR logistics are prohibitive.

Skip verdict requires a structured reason populated into the `skip_verdict` field. The dossier is still written — the reasoning is the value, so editorial-planner doesn't commission a card the operator would abandon.

#### Step 8L: Research transport modes and logistical friction

Apply the transport-mode rubric per `references/research-patterns.md` §6. For each viable mode (rail / bus / rental car / drive), capture:

- **Frequency** (departures per day; last return time).
- **Transfers** (number; complexity).
- **Cost band** (per-person round-trip).
- **Friction flag** if frequency is poor, transfers are complex, or return schedule is brutal.

Rank modes by friction (lowest friction first). The dossier's primary recommendation is the lowest-friction mode; alternatives are listed with their trade-offs.

**Search budget for Step 8L:** 4–8 searches per satellite. Sources: operator official pages, Rome2Rio, Seat 61 (rail), regional bus aggregators.

#### Step 9L: Capture seasonality windows

Apply the seasonality capture rule per `references/research-patterns.md` §7. Surface:

- **Annual cultural events** (festivals, regional fairs, religious processions, food/wine seasons) with date windows.
- **Closed-season warnings** (museums shut Nov–Feb, sights inaccessible in winter, etc.).
- **Weather windows** if the experience is meaningfully season-bound (lavender fields, ski towns, beach towns).

**Search budget for Step 9L:** 2–4 searches per satellite.

#### Step 10L: Compose Section 0.5 — Satellite metadata

Populate the extension fields per `references/satellite_extension_template.md`:

- `hub_anchor` — from inputs.
- `off_radar_score` — from Step 5L (with signals_breakdown).
- `transport_modes` — from Step 8L (with friction notes; primary mode first).
- `recommended_card_types` — from Step 7L.
- `season_windows` — from Step 9L.
- `sibling_card_link_target` — leave as `null` (post-brief-builder populates later when both day and weekend cards exist).
- `skip_verdict` — populated only if Step 7L returned `[]`; otherwise `null`.

#### Step 11L: Research Sections 1–11 of the base dossier

Apply the destination-researcher workflow with these satellite-specific overrides:

- **Section 1 (Gateway story)** — reframe as **"The satellite story."** Why this satellite earns the excursion from the hub: specific cultural draw (from Step 6L), what the day or weekend shape looks like (from Step 7L), audience boundary (who this is for — flexible travelers willing to take a train, etc.). Pricing context is omitted in the satellite case (the flight pricing context lives in the hub's dossier; satellite pricing context is the transport-mode rubric in Section 0.5). Replace pricing language with the satellite-vs-hub framing: "you're flying into {hub} — here's why {satellite} earns a {day_trip / weekend_trip / either} from your itinerary." Target 200–400 words.

- **Section 2 (Onward connections)** — reframe as **"Transport from hub to satellite."** This is the prose-form expansion of Section 0.5's `transport_modes`. Per mode: operator, journey duration, frequency, cost band, booking notes, friction flag. Do not also write return-from-satellite-to-other-cities content; the satellite is treated as a leg from the hub, not as a launching point for further travel. Target 200–400 words.

- **Section 3 (Anchor recommendations)** — sized by `recommended_card_types`:
  - Day frame only: 4–7 anchors tight enough for one day (1–2 primary sight clusters, 1–2 food anchors, 1 neighborhood, 1 view/walk).
  - Weekend frame only or both: 8–12 anchors with rest stops and an overnight pivot.
  - Skip verdict: still write 3–5 anchors at minimum — the dossier serves a "skip and here's why" purpose for editorial-planner, but the anchors document what's there for completeness.
  - Apply traveler-vs-tourist framing where Tier-3 local writers support it. Apply the cliché filter — never seed "hidden gem," "off the beaten path," etc.

- **Section 4 (Factual anchors)** — same as destination-researcher (population, currency, language, time zone, best months, visa context if cross-border). Add one satellite-specific factual anchor: **"Distance and time from hub,"** with primary mode and duration.

- **Section 5 (Practical notes)** — same as destination-researcher. Add satellite-specific notes where relevant: last-transport-back timing for day-frame travelers, whether overnight lodging is plentiful or thin for weekend-frame travelers.

- **Section 6 (FAQ-worthy questions)** — same as destination-researcher. Likely includes satellite-specific questions: "Can I do {satellite} as a day trip from {hub}?", "Is it worth staying overnight in {satellite}?", "Best way to get from {hub} to {satellite}?".

- **Section 7 (Honest caveats and counter-framing)** — same four-sub-question structure as destination-researcher. In skip-verdict cases, Section 7 carries the load of explaining why the satellite doesn't earn a trip, with sourced counter-evidence. In non-skip cases, Section 7 still surfaces what the satellite is overhyped for (commonly the famous sight everyone goes to but locals avoid) and what's underhyped (the second-tier site or food experience that earns the trip more than the famous one).

- **Section 8 (Internal linking)** — same as destination-researcher. Likely candidates: the hub's dossier (if it exists), other satellites of the same hub, parallel satellites in nearby regions.

- **Section 9 (Image direction)** — same as destination-researcher, sized to the recommended card types.

- **Section 10 (Open questions)** — same as destination-researcher. Add satellite-specific open questions where relevant: whether to lean into the day frame or weekend frame in the eventual card (when both are recommended), how to handle a borderline skip verdict, etc.

- **Section 11 (Flagged issues)** — same as destination-researcher, with these additional satellite-specific flags:
  - **`[info]` Off-radar score breakdown** — always include, with the per-signal numbers.
  - **`[warning]` Borderline hub-uniqueness** — when the cultural draw partially duplicates the hub.
  - **`[warning]` Skip verdict issued** — when Step 7L returned `[]`, surface the reason here as well as in Section 0.5.
  - **`[info]` Logistical-friction primary mode** — call out which mode the skill recommended and why.

**Search budget for Step 11L:** 30–60 searches per satellite, sized to the card recommendation. Skip-verdict dossiers run at the low end (~30); both-frame dossiers run at the high end (~60).

#### Step 12L: Compose Section 0 (Metadata)

Standard metadata. Add hub anchor as a metadata field.

#### Step 13L: Write the satellite dossier file

Atomic write to `{output_directory}/{satellite_slug}_satellite_dossier.md`. Output structure:

```markdown
# Satellite Research Dossier — {Satellite name} (satellite of {Hub name})

## 0. Metadata
{populated per Step 12L}

## 0.5 Satellite metadata
{populated per Step 10L, per satellite_extension_template.md}

## 1. The satellite story (required)
{populated per Step 11L, 200–400 words}

## 2. Transport from hub to satellite (required)
{populated per Step 11L, 200–400 words}

## 3. Anchor recommendations (required, sized to recommended_card_types)
{populated per Step 11L}

## 4. Factual anchors (required, including distance/time from hub)
{populated per Step 11L, 200–400 words}

## 5. Practical notes (recommended)
{populated per Step 11L, 200–400 words}

## 6. FAQ-worthy questions (required)
{populated per Step 11L, 8–12 questions}

## 7. Honest caveats and counter-framing (recommended, load-bearing on skip-verdict cases)
{populated per Step 11L, with 4 sub-question sub-headers + tone coda}

## 8. Internal linking candidates (optional)
{populated per Step 11L}

## 9. Image direction notes (optional)
{populated per Step 11L}

## 10. Open questions for editorial review
{populated per Step 11L}

## 11. Flagged issues (from satellite-researcher)
{populated per Step 11L}
```

If the write fails, abort with the standard write-error message. If the write succeeds, proceed to the next satellite (if any). When all satellites in the input list are processed, the skill's run is complete.

## Voice and tone notes for the skill itself

Read `references/voice-and-tone.md` for the canonical principles. The satellite voice anchor — *"you're flying into {hub} — here's why {satellite} earns a day/weekend"* — is the load-bearing addition vs. destination-researcher's hub voice.

## Examples

### Example 1: Hub mode, Lisbon

**User invocation:**
> Find satellites within 2 hours of Lisbon. mode=hub, hub=Lisbon, hub_iata=LIS, country=Portugal, region=europe, max_satellites=12, templates_path=..., dossier_template_path=..., output_directory=/path/to/working.

**Skill behavior:**
1. Validate inputs. All hard-required present. Hub IATA supplied. No output collision. Proceed.
2. Branch: hub mode.
3. Step 3H discovers candidates: Sintra, Cascais, Évora, Óbidos, Setúbal, Mafra, Ericeira, Tomar, Sesimbra, Arrábida, Nazaré, Coimbra. 12 survivors after dedup. Coimbra borderline on 2-hour check (~2:00 by Alfa Pendular); included with note.
4. Step 4H scores each candidate. Sintra scores 2 (heavily covered, Pena Palace saturation). Évora scores 6 (moderate coverage, UNESCO but less Instagram-saturated). Óbidos scores 4. Setúbal scores 7. Etc.
5. Step 5H writes `/path/to/working/lisbon_satellite_triage.md` with the 12 candidates, scores, draws, day/weekend hints, and verdicts. Sintra verdict: research-but-the-angle-must-be-non-Pena (heavily covered but a Quinta da Regaleira / Monserrate angle could still work). Cascais verdict: skip (duplicates Lisbon coast + cuisine). Évora verdict: research. Óbidos verdict: research (day-frame). Etc.
6. Step 6H terminates. Operator reviews the triage and re-invokes in list mode with their keepers.

### Example 2: List mode, Évora + Óbidos

**User invocation:**
> Research these satellites of Lisbon: Évora and Óbidos. mode=list, hub=Lisbon, hub_iata=LIS, country=Portugal, region=europe, satellites=[Évora, Óbidos], templates_path=..., dossier_template_path=..., output_directory=/path/to/working.

**Skill behavior:**
1. Validate inputs. Two satellites; no output collision. Hub IATA supplied. Proceed.
2. Branch: list mode.
3. Step 3L initializes per-satellite plans.
4. Évora processing (Steps 5L–13L): off-radar score 6 (signals: 7 article count, 5 guidebook, 6 Instagram, 6 TripAdvisor). Cultural draw uniqueness vs Lisbon: UNESCO Roman temple + Capela dos Ossos + Alentejo cuisine (porco preto, açorda) — distinct from Lisbon's Manueline + seafood/bacalhau profile. Recommended cards: `[day_trip, weekend_trip]` — day works on a tight Alfa Pendular round-trip; weekend unlocks the Alentejo wine country pivot. Transport: rail (CP Alfa Pendular, 1:30, ~€20–€25, hourly, primary), bus (Rede Expressos, 1:45, ~€13, less frequent, alternative), drive (1:30 via A6, alternative for groups). Seasonality: Festa de São João (June 24), wine harvest (Sept–Oct). Sections 1–11 populate. Write `/path/to/working/evora_satellite_dossier.md`.
5. Óbidos processing: off-radar score 4 (signals: 4 article count, 3 guidebook, 5 Instagram, 4 TripAdvisor). Cultural draw uniqueness vs Lisbon: walled medieval town + ginjinha (sour cherry liqueur) — partially duplicates Lisbon's Alfama feel but the walled-village experience differs. Recommended cards: `[day_trip]` — town is small enough that overnight doesn't unlock more; lodging is limited. Transport: bus (Rede Expressos, 1:00, ~€8, primary because rail involves transfer at Cacém), drive (1:00 via A8, alternative). Seasonality: Festival do Chocolate (April/May), Mercado Medieval (July). Sections 1–11 populate. Write `/path/to/working/obidos_satellite_dossier.md`.
6. Run complete.

### Example 3: List mode, skip verdict

**User invocation:**
> Research Cascais as a satellite of Lisbon. mode=list, hub=Lisbon, hub_iata=LIS, country=Portugal, region=europe, satellites=[Cascais], templates_path=..., dossier_template_path=..., output_directory=/path/to/working.

**Skill behavior:**
1. Validate, branch to list mode.
2. Cascais processing: off-radar score 3 (heavily covered, on every Lisbon day-trip listicle). Cultural draw uniqueness vs Lisbon: coastal seafood + casino + beach — but the seafood overlaps Lisbon/Belém, the beach is a 40-minute train from central Lisbon as part of a regular outing rather than a destination, and the casino isn't a Treverra-worthy draw. Step 7L returns `[]` skip verdict with structured reason: "Coastal/seafood/beach experience duplicates Lisbon coast offering; cultural distinctness insufficient for excursion framing; logistically more of a Lisbon-extension than a satellite."
3. Dossier still written. Section 0.5 carries the skip_verdict. Sections 1–11 populate with skip-reasoning load-bearing on Section 7. Section 3 anchors document what's there for completeness (5 anchors). Section 11 flags the skip and the borderline hub-uniqueness.
4. Write `/path/to/working/cascais_satellite_dossier.md`.

The operator sees the skip verdict and knows not to commission a Cascais card. The dossier remains in the workspace as the documented basis for that decision.

## Reference files

Bundled with the skill in `references/`:

- **`research-patterns.md`** — operational reference: IATA inference rule (mirrors destination-researcher), candidate-discovery queries for hub mode, off-radar scoring rubric with per-signal query patterns, hub-uniqueness cultural-draw comparison, day-vs-weekend decision tree, transport-mode evaluation rubric, seasonality capture rule, skip-verdict criteria, satellite-specific tier-target overrides for the base dossier sections.
- **`satellite_extension_template.md`** — schema contract for Section 0.5 fields (hub_anchor, off_radar_score with signals_breakdown, transport_modes, recommended_card_types, season_windows, sibling_card_link_target, skip_verdict).
