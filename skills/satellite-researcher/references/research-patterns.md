# Research Patterns — satellite-researcher reference

> **Purpose:** Operational reference loaded by `satellite-researcher` at run start. Carries the IATA inference rule (mirroring destination-researcher's pattern), hub-mode candidate-discovery queries, the off-the-radar scoring rubric with per-signal queries, the hub-uniqueness cultural-draw comparison, the day-vs-weekend decision tree, the transport-mode evaluation rubric, the seasonality capture rule, the skip-verdict criteria, and satellite-specific tier-target overrides for the base dossier sections.
>
> **Read order in the skill workflow:** loaded after `treverra_content_templates_v2.1.md` (rules), `destination_research_dossier_template.md` (base output structure), and before `satellite_extension_template.md` (the extension fields). The skill consults this doc during research; it does not reproduce these patterns from memory.
>
> **Inherits from destination-researcher.** The four-tier source taxonomy, honest-pricing language compliance, cliché-avoidance list, source-conflict reconciliation rule, pricing-snapshot dating rule, and stale-source thresholds are identical to those in `destination-researcher/references/research-patterns.md` and are not restated here. Satellite-researcher applies them unchanged. This doc covers what's *different* for satellite work.

---

## 1. IATA inference rule (hub IATA only)

Triggered when `hub_iata` is not supplied as input. The skill runs a targeted research operation before beginning candidate discovery (hub mode) or per-satellite research (list mode).

This rule mirrors `destination-researcher/references/research-patterns.md` §4. It applies only to the **hub** IATA — satellites themselves don't get IATA-anchored (most satellites don't have commercial airports, and the satellite dossier's airport anchor is always the hub's).

**Goal:** identify the hub's most internationally-connected commercial airport.

**Canonical queries:**
- `{hub} airport IATA code`
- `airports near {hub}`
- `{hub} international airport list`

**Source priority:** FlightsFrom > Wikipedia destination airport pages > official tourism board / airport authority pages.

**Decision rule:**
- **Single dominant gateway** → proceed with the inferred IATA. Surface as `[info]` flag in every dossier produced.
- **Multi-airport metro** (London LHR/LGW/STN/LCY, NYC JFK/LGA/EWR, Paris CDG/ORY/BVA, Tokyo NRT/HND, Moscow SVO/DME/VKO) → abort.
- **Genuinely contested** → abort.

**Abort message:** `"Hub IATA missing and inference ambiguous for {hub}. Multiple commercial airports serve this metro: {list}. Specify hub_iata and re-invoke."`

**Search budget cost:** 1–2 searches before workflow begins.

---

## 2. Hub-mode candidate-discovery queries

Used in hub-mode Step 3H to surface candidate satellites within a 2-hour journey of the hub. Cast a wide net at this step — survivors get scored at Step 4H, and the operator filters at the triage review.

**Canonical queries:**
- `day trips from {hub}`
- `weekend trips from {hub}`
- `towns near {hub}`
- `villages near {hub}`
- `{hub} excursions 2 hours`
- `best day trips from {hub} train`
- `where to go near {hub} not touristy`
- `{hub} surrounding area worth visiting`
- `site:reddit.com "day trip from {hub}"`
- `site:reddit.com "weekend from {hub}"`

**Freeform follow-ups:** Once 2–3 strong Tier-2/Tier-3 sources surface (regional guides, "X day trips from {hub}" listicles), `site:` queries against them: `site:timeout.com/{hub} day trip`, `site:portugalist.com/lisbon-day-trips`.

**2-hour verification:** every surviving candidate must be confirmed reachable within 2 hours by at least one mode. Use Rome2Rio for a fast multi-modal duration estimate. Candidates that fail (e.g., a town that's 2.5 hours by train and 3 hours by car) drop with a one-line note in flagged_issues.

**Deduplication:** merge spelling variants ("Sintra"/"Sintra, Portugal"), collapse multi-mention same-name candidates, and consolidate cluster references (a Reddit thread mentioning "Cascais, Estoril, Sintra" surfaces three separate candidates).

**Cap enforcement:** survivor list is capped at `max_satellites` (default 12, hard ceiling 20). If discovery surfaces more than the cap, rank by how often the candidate appears across the queries (frequency proxy for "the obvious satellites") and take the top N. Note in flagged_issues which candidates were trimmed.

**Stop rule:** 6–10 searches OR `max_satellites + 4` survivors collected, whichever comes first.

---

## 3. Off-the-radar scoring rubric

Composite 1–10 score from four observable signals, equal-weight average, rounded to nearest integer. Higher score = more off-the-radar. The per-signal breakdown is captured in the dossier's `off_radar_score.signals_breakdown` field so the call is auditable.

### Signal 1: Editorial article count (last 24 months)

**Query patterns:**
- `{satellite} travel guide 2025`
- `{satellite} travel guide 2024`
- `"{satellite}" travel article`
- `site:nytimes.com "{satellite}"`
- `site:guardian.co.uk travel "{satellite}"`

**Scoring:**
- 10+ recent editorial pieces from Tier-1/Tier-2 publications → score 1–3 (heavily covered)
- 4–9 pieces → score 4–6 (moderate coverage)
- 1–3 pieces → score 7–8 (light coverage)
- 0 pieces → score 9–10 (essentially uncovered in English-language editorial)

### Signal 2: Major guidebook presence

**Query patterns:**
- `Lonely Planet {satellite}`
- `Rick Steves {satellite}`
- `"{satellite}" "NYT 36 Hours"`
- `Frommer's {satellite}`
- `Fodor's {satellite}`

**Scoring:**
- All four guidebooks have dedicated chapters/coverage → score 1–2
- 2–3 guidebooks cover it → score 3–5
- 1 guidebook covers it (often a regional mention) → score 6–7
- No guidebook coverage → score 8–10

### Signal 3: Instagram hashtag density (top sights)

**Query patterns:**
- `site:instagram.com "{satellite}"`
- For each named top sight: hashtag search via Google: `"#{sight_name}" instagram count`

Use total hashtag post count for the satellite's name plus the top 2 sights as the signal. Approximate counts via Google's reported result density rather than direct Instagram crawling.

**Scoring:**
- 100K+ posts → score 1–2 (Instagram-saturated)
- 20K–100K posts → score 3–5 (moderate density)
- 5K–20K posts → score 6–7 (light density)
- <5K posts → score 8–10 (essentially absent from the platform)

### Signal 4: TripAdvisor top-3-sight review velocity

**Query patterns:**
- `{satellite} top attractions tripadvisor`
- For each of the top 3 sights: `"{sight_name}" tripadvisor reviews count`

Use the sum of review counts on the top 3 sights as the signal.

**Scoring:**
- 50K+ combined reviews → score 1–2
- 10K–50K → score 3–5
- 2K–10K → score 6–7
- <2K → score 8–10

### Composite

Average the four signal scores. Round to nearest integer. Capture per-signal breakdown.

**Note on triage depth (Step 4H):** at triage, signal queries are abbreviated — 1 query per signal rather than the full set. Triage score is a coarse approximation; the Phase 2 dossier refines it with the full rubric.

**Note on score interpretation:** The off-radar score is *advisory*, not a hard gate. A score of 2 (heavily covered) doesn't auto-skip; a specific angle nobody's written about may still earn coverage. The skip-verdict criteria in §8 are independent of the score.

---

## 4. Hub-uniqueness cultural-draw comparison

The cultural draw earns the satellite a trip only if it's unavailable at the hub itself. The skill compares each candidate draw against the hub explicitly.

### Categories to evaluate

- **Cuisine** — does the satellite offer a regional cuisine, ingredient, dish, or food experience the hub doesn't?
- **Architecture / historical period** — does the satellite feature a distinct architectural style or period that's underrepresented at the hub?
- **Festival / event** — does the satellite host an annual cultural event the hub doesn't replicate?
- **Craft / artisan tradition** — does the satellite carry a specific craft (ceramics, textiles, ironwork, glass) the hub doesn't?
- **Landscape / natural feature** — does the satellite offer a distinct landscape (coast, mountain, wine country, lavender fields) the hub doesn't offer at comparable quality?
- **Religious / spiritual site** — does the satellite hold a pilgrimage site or religious anchor the hub doesn't?

### Comparison query patterns

For each candidate draw at the satellite:
- `{draw category} {satellite} vs {hub}`
- `is {draw} available in {hub}`
- `where can I {experience} near {hub}`

### Verdict per draw

For each cultural draw, the dossier records:
- The draw (one sentence).
- **Duplication verdict** — `yes` (hub has the same draw at comparable depth) / `partial` (hub has a related but distinguishable version) / `no` (hub does not offer this).
- If `partial` or `yes`, what specifically differs — the angle that still earns the trip OR the admission that the draw doesn't.

### Aggregate uniqueness call

If at least one draw is `no`, the satellite has at least one trip-earning draw and proceeds. If all draws are `yes`, the satellite is duplicative and Section 7L's skip-verdict logic triggers. If all draws are `partial`, the dossier records borderline status and flags it in Section 11 as `[warning]` — the operator can decide whether the partial angles aggregate to enough.

---

## 5. Day-vs-weekend decision tree

Apply in this order. First matching rule wins.

### Rule 1: Skip-verdict check

If §8's skip-verdict criteria fire, return `[]`. The rest of the tree is short-circuited. The skill still writes a dossier; `recommended_card_types` is empty.

### Rule 2: Day-frame feasibility

Day frame is feasible if:
- Total worthwhile sight time + 2 meals + buffer fits within a daylight round-trip (typically 8–10 hours satellite-side after subtracting transport).
- Last return transport leaves at a reasonable hour (i.e., the traveler isn't stranded if dinner runs long).
- The satellite's primary draws are accessible by foot or short local transport from the arrival point.

### Rule 3: Weekend-frame feasibility

Weekend frame is feasible if all the following hold:
- Overnight unlocks meaningfully more than a day frame — at least one of: night atmosphere (a town that comes alive after dark, evening promenade culture, a specific nightlife or restaurant scene), sunrise experience worth the early start, second-day cluster of sights the day frame can't reach, or a meaningfully different morning vibe (markets, working town rhythm).
- Lodging exists at meaningful options (not a single overpriced hotel) for at least one demographic (boutique guesthouses, mid-range hotels, etc.).

### Rule 4: Decision

- `[day_trip]` — Day frame feasible AND weekend frame NOT feasible.
- `[weekend_trip]` — Weekend frame feasible AND day frame NOT feasible (rare — usually if it's there, a day frame works too).
- `[day_trip, weekend_trip]` — Both feasible. The common case for keepers.
- `[]` — Neither feasible OR §8 skip verdict fired.

### Sizing note

The weekend frame for satellites is capped at **2 nights / 3 days**, not the destination-researcher 3-day itinerary structure's full extent. Satellites that "need 3 nights to do them justice" are usually hub destinations in their own right and belong in destination-researcher's queue, not here. If a candidate genuinely needs 3+ nights, surface it as `[info]` in Section 11 and write a 2-night weekend frame — the operator can decide whether to escalate to a full hub dossier.

---

## 6. Transport-mode evaluation rubric

For each viable transport mode, capture a structured assessment. Rank modes by friction (lowest first); the lowest-friction mode is the dossier's primary recommendation.

### Modes to evaluate

- **Rail** — operator-run train service from hub to satellite.
- **Bus** — long-distance coach or regional bus service.
- **Rental car / drive** — self-driven from hub airport or city.
- **Private transfer** — taxi, rideshare, pre-booked transfer (usually noted only when it's the only mode; rarely primary).

### Per-mode capture

- **Operator** — named (CP, Rede Expressos, FlixBus, Hertz, etc.).
- **Frequency** — departures per day, peak vs off-peak.
- **Last return time** — when does the last service back to the hub depart from the satellite?
- **Transfers** — number of changes (0 = direct; 1+ = transfers, each noted with the interchange point).
- **Cost band** — per-person round-trip in the local currency, with explicit dating per the inherited pricing-snapshot rule.
- **Booking notes** — advance required, walk-up acceptable, specific platforms (CP.PT, Omio, operator app).
- **Friction flag** — yes/no, with reason if yes.

### Friction flag triggers

Mark a mode `friction_flag: yes` if any of:
- Frequency is below 6 departures per day in the relevant direction
- Last return leaves before 19:00 in a destination where dinner is meaningful
- Transfers are 2+ OR a single transfer is complex (e.g., a 30+ minute walk between stations)
- Cost band is materially higher than the alternative modes (50%+ premium)
- Booking requires a service the typical traveler won't have (local-language-only website, app that requires a local phone number)

### Primary mode rule

The primary mode is the lowest-friction option among modes with `friction_flag: no`. If all modes have friction flags, the primary is the one with the fewest/least-severe flags, and Section 11 carries a `[warning]` that transport is the satellite's biggest friction.

### Source priority

Operator official pages (Tier 1) > Seat 61 for rail (Tier 2) > Rome2Rio for multi-modal overview (Tier 2) > regional bus aggregators (Tier 2/3) > traveler forum reports (Tier 3, for friction reality-check).

---

## 7. Seasonality capture rule

Surface time-window content that meaningfully changes the recommendation.

### Categories

- **Annual cultural events** — festivals, fairs, religious processions, food/wine seasons, music events. Capture with date window (specific dates or month range) and what changes at the satellite during the event (lodging scarcity, sight closures, transport surge, special programming).
- **Closed-season warnings** — sights, museums, restaurants, or operators that shut for part of the year. Common in coastal towns (winter shutdowns), ski regions (summer shutdowns), and small religious sites.
- **Weather windows** — when the experience is meaningfully season-bound (lavender fields, cherry blossoms, fall foliage, ski/beach seasons).

### Query patterns

- `{satellite} festivals annual`
- `{satellite} when to visit`
- `{satellite} closed season`
- `{satellite} winter open hours`
- `{satellite} {experience} best time of year`

### Capture format

For each window, record:
- Window name (festival, season, etc.)
- Date range (specific dates or month range)
- Effect on the satellite recommendation (lodging surge, special programming, sight closure, weather requirement)
- Source citation

### Stop rule

2–4 searches. If the satellite has no significant seasonality (year-round consistent experience), note `"No significant seasonality — year-round recommendation stable"` in the dossier's `season_windows` field.

---

## 8. Skip-verdict criteria

The skip verdict is issued when at least one of the following holds. The verdict is structured: the dossier records which criterion fired and the specific evidence.

### Criterion 1: Thin or duplicative cultural draw

All identified draws are either:
- `duplicates_hub: yes` per §4 (the hub offers the same draw at comparable depth), OR
- Generic without a specific angle (the satellite's draw is "charming old town" with no distinguishing feature)

### Criterion 2: Prohibitive logistics

All transport modes have `friction_flag: yes` AND none of the friction is minor. Specifically:
- Total round-trip exceeds 5 hours combined (more time in transit than at the satellite for a day frame)
- All modes require expensive private transport (no rail, no bus, no reasonable drive option)
- The satellite is only reachable seasonally (e.g., a road that closes in winter and no rail/bus exists)

### Criterion 3: Hub-extension rather than satellite

The satellite is more accurately a Lisbon-style metropolitan-area extension than a true excursion — i.e., locals treat it as part of the regular hub experience (commuter suburb with a beach, etc.) and there's no editorial-honest reason to frame it as a destination of its own.

### Criterion 4: Insufficient research-side evidence

After full-budget research, the skill cannot find:
- 3+ named anchor recommendations, AND
- 1+ Tier-1/Tier-2 source on the satellite's cultural draw, AND
- 1+ Tier-3 first-hand source

This usually indicates either the satellite is so obscure it has no editorial coverage (genuine gap — operator should consider whether the post is even feasible) or the satellite is locally meaningful but not visit-meaningful (no editorial coverage because no editorial reason exists).

### Skip verdict format

When fired, the dossier's `skip_verdict` field is populated with:
- `criterion` — which criterion above fired (1, 2, 3, 4 or combination).
- `reason` — one-paragraph structured explanation citing the specific evidence.
- `disposition` — what the operator should do: `skip` (don't commission a card) / `revisit_with_seed` (try again with a research_seed pointing to local sources we may have missed) / `escalate_to_hub_dossier` (satellite is bigger than the skill thought; consider destination-researcher).

The skip verdict does NOT short-circuit the rest of the dossier. Sections 1–11 still populate. Section 3 anchors are recorded for completeness (3–5 anchors minimum). Section 7 carries the explanatory load with sourced counter-evidence.

---

## 9. Satellite-specific tier-target overrides

The base dossier sections have tier targets defined in `destination-researcher/references/research-patterns.md` §2. The satellite dossier inherits those targets with these overrides:

| Section | Override | Reason |
|---|---|---|
| 1. The satellite story | Tier 3 promoted from "acceptable" to "required" | The satellite story leans on first-hand traveler accounts of the day/weekend shape more than the hub's gateway story does. |
| 2. Transport from hub to satellite | Tier 1 required, Tier 2 required, Tier 3 acceptable | Operator pages and Rome2Rio dominate; first-hand transit reports inform friction reality-check. |
| 4. Factual anchors (distance/time from hub) | Tier 1 required for the distance/time anchor specifically | This factual claim must come from an authoritative source (operator data or Rome2Rio aggregation), not a blog estimate. |

All other sections use the destination-researcher tier targets unchanged.

---

## 10. Update log

This file is updated as patterns refine.

- **v1 (initial):** Locked patterns from the satellite-researcher spec discussion of May 2026. Inherits source taxonomy, cliché filter, and pricing-language rules from destination-researcher v1.

Future updates: append entries with date and short rationale.
