# Satellite Extension Template — Section 0.5 Schema

> **Purpose:** Schema contract for the satellite-specific fields populated into **Section 0.5 — Satellite metadata** of a satellite dossier. The base dossier template (Sections 0 and 1–11) is unchanged from `destination_research_dossier_template.md`; Section 0.5 is inserted between Section 0 and Section 1 to carry the structured satellite extensions.
>
> **Read by:** `satellite-researcher` at write time (populate Section 0.5), `editorial-planner` at read time (branch on `recommended_card_types` and `skip_verdict` to decide what cards to enumerate), `post-brief-builder` at read time (populate `sibling_card_link_target` when both day and weekend cards exist).
>
> **Format choice:** structured markdown with explicit field labels. Editorial-planner parses by label match, not by YAML/JSON. This matches the rest of the dossier's markdown shape and keeps the file human-readable for the operator's review.

---

## Section 0.5 — Satellite metadata (full template)

```markdown
## 0.5 Satellite metadata

**hub_anchor:**
- name: {hub name}
- iata: {hub IATA, e.g., LIS}
- country: {hub country}

**off_radar_score:** {integer 1–10, higher = more off-the-radar}

**off_radar_score.signals_breakdown:**
- editorial_article_count: {1–10} ({source-evidence one-line note})
- guidebook_presence: {1–10} ({source-evidence one-line note})
- instagram_hashtag_density: {1–10} ({source-evidence one-line note})
- tripadvisor_review_velocity: {1–10} ({source-evidence one-line note})
- composite_note: {one sentence on what the aggregate score means in context}

**transport_modes:** (ordered by friction, primary first)

1. **{mode name}** — primary recommendation
   - operator: {name}
   - frequency: {departures/day, peak vs off-peak}
   - last_return: {time}
   - transfers: {count and description}
   - cost_band: {currency amount range with date}
   - booking_notes: {one line}
   - friction_flag: no
   - source: ({source name}, {year})

2. **{mode name}** — alternative
   - operator: {name}
   - frequency: {...}
   - last_return: {...}
   - transfers: {...}
   - cost_band: {...}
   - booking_notes: {...}
   - friction_flag: {yes/no, with reason if yes}
   - source: ({source name}, {year})

(Additional modes as warranted.)

**recommended_card_types:** {one of: `[day_trip]`, `[weekend_trip]`, `[day_trip, weekend_trip]`, `[]` (skip verdict)}

**recommended_card_types.rationale:** {one to two sentences explaining why this card recommendation given the decision tree in research-patterns.md §5}

**season_windows:** (in chronological order through the year)

1. **{window name}** — {date range}
   - effect: {how this affects the satellite recommendation}
   - source: ({source name}, {year})

2. **{window name}** — {date range}
   - effect: {...}
   - source: ({source name}, {year})

(Or, if no significant seasonality: `No significant seasonality — year-round recommendation stable.`)

**sibling_card_link_target:** null

(Populated by post-brief-builder when a sibling day or weekend card is commissioned for the same satellite. Format when populated: `{slug-of-sibling-post}`. Researcher leaves as null.)

**skip_verdict:** {null OR populated structure below}

If populated:

- criterion: {1 / 2 / 3 / 4 / combination — per research-patterns.md §8}
- reason: {one-paragraph structured explanation citing specific evidence: which cultural draws duplicate the hub, which logistics are prohibitive, which research-side evidence was missing}
- disposition: {one of: `skip` / `revisit_with_seed` / `escalate_to_hub_dossier`}
```

---

## Field reference

### `hub_anchor` (object, required)

The hub this satellite orbits. Populated from the skill's `hub`, `hub_iata`, and `country` inputs. Editorial-planner uses this to (a) source the "you're flying into {hub}" voice anchor for downstream cards and (b) cluster satellite cards by hub for internal-linking purposes.

### `off_radar_score` (integer 1–10, required)

Composite score from the four-signal rubric in `research-patterns.md` §3. Higher = more off-the-radar. The score is **advisory**, not a gate — it informs the editorial decision (whether the post angle is differentiated) but does not auto-skip. The skip verdict is a separate, independent call (see `skip_verdict`).

### `off_radar_score.signals_breakdown` (object, required)

The per-signal scores that fed the composite, with a one-line source-evidence note per signal. Makes the call auditable; if the operator disagrees with the composite, they can see exactly which signal drove it.

### `transport_modes` (ordered list, required, length 1+)

Ordered by friction, lowest first. The primary recommendation is entry #1; alternatives follow. Each mode has a structured friction assessment per `research-patterns.md` §6. If all modes have `friction_flag: yes`, Section 11 carries a `[warning]` and Section 0.5 still surfaces the modes in the order of severity (least bad first).

### `recommended_card_types` (list, required)

The skill's editorial recommendation to `editorial-planner`. One of:

- `[day_trip]` — only a day card should be commissioned
- `[weekend_trip]` — only a weekend card should be commissioned (rare; usually day works too)
- `[day_trip, weekend_trip]` — both cards should be commissioned and deeplinked
- `[]` — skip verdict; no cards commissioned. `skip_verdict` must be populated.

### `recommended_card_types.rationale` (string, required)

One to two sentences explaining the recommendation per the decision tree. Editorial-planner reads this to understand the call; if the planner disagrees, the operator has the rationale to push back against.

### `season_windows` (ordered list, required — may be a single "no significant seasonality" entry)

In chronological order through the year. Each window carries date range, effect on the recommendation, and source. Downstream brief-builder uses these to populate "When to go" guidance in the eventual post.

### `sibling_card_link_target` (string or null, required)

The slug of the sibling post (day version's slug if this dossier produces a weekend card, or vice versa). The **researcher always leaves this null** — post-brief-builder populates it when a sibling card is commissioned, since the sibling's slug isn't known at research time.

### `skip_verdict` (object or null, required)

`null` unless `recommended_card_types` is `[]`. When populated, carries the structured skip reasoning per `research-patterns.md` §8. The `disposition` field tells the operator what to do next:

- `skip` — don't commission a card; the dossier documents why.
- `revisit_with_seed` — try the dossier again with a `research_seed` pointing to local sources the skill may have missed. Common when a small satellite has rich local-language coverage the English-language web doesn't index well.
- `escalate_to_hub_dossier` — the satellite is bigger than the skill expected and probably deserves a full hub dossier via `destination-researcher`.

---

## Worked example — Section 0.5 for Évora

```markdown
## 0.5 Satellite metadata

**hub_anchor:**
- name: Lisbon
- iata: LIS
- country: Portugal

**off_radar_score:** 6

**off_radar_score.signals_breakdown:**
- editorial_article_count: 7 (3 Lonely Planet/Time Out pieces in last 24 months; absent from NYT 36 Hours and Guardian Travel in window)
- guidebook_presence: 5 (Lonely Planet Portugal dedicates 4 pages; Rick Steves mentions in regional sweep only; Fodor's covers; absent from NYT 36 Hours)
- instagram_hashtag_density: 6 (#evora ~85K posts, top sights moderate density; meaningfully less saturated than #sintra)
- tripadvisor_review_velocity: 6 (Capela dos Ossos ~12K reviews; Roman Temple ~6K; Cathedral ~4K; combined ~22K — moderate)
- composite_note: Moderate visibility — known to Iberia-focused travelers and guidebook users but not yet at Sintra-saturation. A non-clichéd angle can still earn a post.

**transport_modes:**

1. **Rail (Alfa Pendular)** — primary recommendation
   - operator: CP Comboios de Portugal
   - frequency: ~6 direct services per day in each direction
   - last_return: 21:14 from Évora to Lisbon Oriente (last AP)
   - transfers: 0 (direct from Lisbon Oriente)
   - cost_band: €20–€25 round-trip 2nd class (CP.PT, May 2026)
   - booking_notes: Advance booking recommended for AP class; walk-up acceptable on Intercidades (slower); use CP.PT or Omio
   - friction_flag: no
   - source: (CP.PT operator pages, May 2026)

2. **Bus (Rede Expressos)** — alternative
   - operator: Rede Expressos
   - frequency: ~8 services per day
   - last_return: 20:30 from Évora to Lisbon Sete Rios
   - transfers: 0
   - cost_band: €13–€16 round-trip (Rede-Expressos.pt, May 2026)
   - booking_notes: Cheaper but slightly slower; book on Rede-Expressos.pt or at terminal
   - friction_flag: no
   - source: (Rede Expressos operator pages, May 2026)

3. **Drive (A6)** — alternative for groups
   - operator: self-driven
   - frequency: anytime
   - last_return: anytime
   - transfers: 0
   - cost_band: ~€25–€35 fuel + tolls round-trip per car (Via Verde toll calculator, May 2026)
   - booking_notes: A6 motorway, ~1:30 each way; parking at Évora's edge with short walk into walled center
   - friction_flag: no
   - source: (Via Verde toll calculator, May 2026)

**recommended_card_types:** `[day_trip, weekend_trip]`

**recommended_card_types.rationale:** Day frame works on a tight Alfa Pendular round-trip (out on 08:32, back on 18:00 or 21:14) — enough for Roman Temple, Capela dos Ossos, Cathedral, and an Alentejo lunch. Weekend frame unlocks the Alentejo wine country pivot (Reguengos de Monsaraz, Évora-area quintas) and the slower evening rhythm of the walled town after the day-trip crowds leave.

**season_windows:**

1. **Festa de São João** — June 23–24
   - effect: Town fills with regional visitors; processions and traditional music; lodging tight; book 2–3 weeks ahead
   - source: (Visit Alentejo official events calendar, May 2026)

2. **Wine harvest season** — mid-September to mid-October
   - effect: Quintas open for harvest tastings; consider extending weekend frame to include winery visits; restaurant pricing moderate uplift
   - source: (Wine of Alentejo regional council, May 2026)

3. **Summer heat caveat** — July through August
   - effect: Mid-day heat 35–40°C makes outdoor walking uncomfortable; shift visiting to early morning and evening; some restaurants close mid-day
   - source: (Lonely Planet Évora chapter, 2024 ed.)

**sibling_card_link_target:** null

**skip_verdict:** null
```

---

## Worked example — Section 0.5 for Cascais (skip verdict)

```markdown
## 0.5 Satellite metadata

**hub_anchor:**
- name: Lisbon
- iata: LIS
- country: Portugal

**off_radar_score:** 3

**off_radar_score.signals_breakdown:**
- editorial_article_count: 3 (12+ pieces in window — on every Lisbon day-trip listicle)
- guidebook_presence: 2 (covered by all four; usually as Lisbon's beach annex)
- instagram_hashtag_density: 3 (#cascais ~450K posts, beach-saturated)
- tripadvisor_review_velocity: 3 (Boca do Inferno + Cidadela + beaches combined ~38K reviews)
- composite_note: Heavily covered as Lisbon's day-trip beach extension. A non-clichéd angle is hard to find.

**transport_modes:**

1. **Rail (Cascais Line)** — primary
   - operator: CP Comboios de Portugal (Linha de Cascais)
   - frequency: ~3 services per hour all day
   - last_return: ~01:00 from Cascais to Lisbon Cais do Sodré
   - transfers: 0
   - cost_band: €4.60 round-trip (CP.PT, May 2026)
   - booking_notes: Walk-up; use Viva Viagem card
   - friction_flag: no
   - source: (CP.PT, May 2026)

**recommended_card_types:** `[]`

**recommended_card_types.rationale:** Skip verdict — see skip_verdict below.

**season_windows:**

1. **Summer beach season** — June through September
   - effect: Crowded; weekend day-trippers from Lisbon dominate; book restaurants ahead
   - source: (Time Out Lisbon, 2024)

**sibling_card_link_target:** null

**skip_verdict:**

- criterion: 1 and 3 (thin/duplicative cultural draw AND hub-extension rather than satellite)
- reason: Cascais's primary draws — coastal seafood, beach access, casino — overlap meaningfully with Lisbon's own coastal offering (Belém seafood scene, Costa da Caparica beaches reachable from Lisbon). The walled center and Cidadela are pleasant but offer no architectural period or cultural draw distinct from Lisbon's own historic neighborhoods. Most importantly, Lisbon locals treat the Cascais line as a regular outing — beach day, sunset drink — rather than as a destination of its own. There's no editorial-honest framing where a traveler should "fly into Lisbon to experience Cascais" — Cascais is part of the Lisbon experience.
- disposition: skip
```

---

## Update log

- **v1 (initial):** Schema locked from the satellite-researcher spec discussion of May 2026.

Future updates: append entries with date and short rationale.
