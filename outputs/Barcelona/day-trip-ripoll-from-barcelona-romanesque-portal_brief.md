# Brief: A Day Trip to Ripoll from Barcelona: the "Bible in Stone" Portal and the Origins of Catalonia

## Summary

A `satellite-day-card` targeting history-engaged travelers flying into Barcelona who want the origin site behind the MNAC's Romanesque collection — specifically, Santa Maria de Ripoll's 12th-century carved portal (the "Bible in stone"), the founding burial ground of Catalonia's comital line, and a programme that fits a single day via direct Teisa bus (~1h30, 3×/day). The post's editorial spine is honest audience framing: this is a specific-interest day trip (Romanesque architecture, Catalan history) proportionate to ~3 hours of round-trip transit for a monument of genuine European significance. Primary operational blocker: Teisa last-return time from Ripoll is UNCONFIRMED — this must be resolved at teisa-bus.com before drafting. Secondary transport warning: R3 Rodalies suspended until ~January 2027; all transport framing is bus-first, point-in-time, dated June 2026.

---

## Editorial direction

**Status:** reviewer_approved

**Thesis:** Santa Maria de Ripoll's 12th-century carved portal — the "Bible in stone" — is one of the great works of European Romanesque sculpture and the founding burial site of the Catalan nation, standing 90 minutes from Barcelona on a direct bus with no equivalent anywhere in the city.

**Reader outcome:** The reader can decide whether Ripoll earns a day from their Barcelona itinerary, understand the one reliable transport option (Teisa bus, 3×/day, ~1h30), plan a timed programme around the monastery's midday closure, and know exactly which audience this trip is built for.

**Voice anchor:** you're flying into Barcelona — here's why Ripoll earns a day

---

## Flagged issues

1. **[blocker]** Teisa last-return time from Ripoll UNCONFIRMED — the single most operationally critical datum in the post. The dossier (§0.5 and §5) explicitly states the exact evening departure from Ripoll has not been confirmed from the operator's timetable. Publishing without a confirmed, dated time risks stranding readers with a 3-per-day bus schedule and no reliable fallback. Recommendation: resolve at teisa-bus.com (or +34 972 201 896) before drafting; drafter must include the exact last-return time verbatim, cited as "as of [month year]." Do NOT clear this blocker until the time is confirmed from the operator directly.

2. **[warning]** R3 Rodalies suspended until ~January 2027 — transport section is point-in-time, bus-first, dated June 2026. The post must include an explicit revisit note: "Transport accurate as of June 2026; check rodalies.gencat.cat for R3 restoration updates — after restoration rail becomes the primary option and this section should be updated." Post-January 2027 revisit: if R3 restores, reclassify recommended_card_types to `[day_trip, weekend_trip]`, re-run planner, update transport section. Recommendation: add the revisit note in practical notes; brief carries it as an open question.

3. **[warning]** Teisa price from Rome2Rio aggregation (June 2026), not operator-direct. Honest-pricing rules (templates §4) require a directly sourced price with explicit date. The "~€18–23 one-way (Rome2Rio, June 2026)" cost_band in this brief is a placeholder. Recommendation: drafter must replace with direct Teisa price pulled from teisa-bus.com at draft time, cited as "(Teisa, [month year])."

4. **[info]** Monastery midday closure (13:30–15:30 weekdays; Sunday 10:00–14:00 only) — day-plan must be explicitly timed. Arrive by ~10:30 for full pre-closure monastery visit (portalada + cloister + countal tombs); lunch in town during 13:30–15:30 gap; afternoon Farga Palau / Ethnographic Museum. Sunday note: compressed 4-hour morning window (all sites close 14:00); if on the morning Teisa bus, confirm it arrives before 10:15. Recommendation: drafter must build the timed closure logic into the day-plan section, not treat it as an aside.

5. **[info]** Off-radar score 8/10 and thin English-language coverage — differentiation must come from precise draw-naming (the "Bible in stone" portal, Catalan founding-history), not novelty or "off the beaten path" framing (banned). State audience boundary once (Romanesque / Catalan-history interest) explicitly without apologizing. The Section 7 honest-framing is the editorial spine: "if Romanesque interests you enough to have visited the MNAC and wanted more, this is the next step — the origin site, not the repository." Recommendation: drafter should lean on the Paris–Chartres analogy (Section 7.1) for the proportionality framing; do not oversell broad appeal.

6. **[info]** Borderline draw-for-distance (dossier §11 warning) — the portal and monastery can be fully visited in 2–3 hours; round-trip transit adds ~3 hours. The editorial case is that this is proportionate for the intended audience. The post's "Why Ripoll earns a day" section carries this framing and must be explicit about the audience boundary. Recommendation: one clean statement of scope in the why section; do not repeat the caveat throughout the post.

7. **[info]** No Barcelona hub dossier exists yet — note for internal linking. The FlightCTA (`to=BCN`) is the primary hub reference. Vic satellite dossier produced in the same batch is the most natural internal link candidate once commissioned (planned, not published); note in flagged_issues and keep `internal_link_candidates` empty at this stage. Recommendation: when a BCN hub dossier is created, add an internal link from the monastery/Romanesque-heritage angle back to the MNAC context.

8. **[info]** Rule B — culturally-specific terms require inline parenthetical or dedicated FAQ entry. Terms in this post that need treatment: `portalada` (the carved archway portal of the monastery), `farga catalana` / Farga Palau (Catalan forge), `Romanesque` (may need a FAQ entry for first-time travelers), `Mercadal del Comte Guifré` (the medieval festival), `scriptorium` (manuscript-production workshop). FAQ seed includes the farga catalana and Romanesque-style entries; drafter chooses inline parenthetical vs. FAQ per Rule B. Recommendation: portalada and farga catalana take inline parentheticals on first use; Romanesque and farga catalana also have FAQ seeds; drafter may combine.

---

## Brief (YAML)

```yaml
post_type: satellite-day-card
sub_shape: null
title: "A Day Trip to Ripoll from Barcelona: the \"Bible in Stone\" Portal and the Origins of Catalonia"
slug: day-trip-ripoll-from-barcelona-romanesque-portal
slug_status: pending_uniqueness_check

destination_iata: BCN
destination_city: Ripoll
destination_country: Spain
destination_region: europe
related_destinations:
  - BCN

target_keywords:
  primary: "day trip to ripoll from barcelona"
  secondary:
    - "santa maria de ripoll monastery"
    - "ripoll romanesque portal"

length_floor: 1400
voice_notes_applied: true

sections:
  - hook
  - why_ripoll_from_barcelona
  - flight_cta_to_hub
  - getting_there_from_barcelona
  - day_plan
  - back_to_barcelona
  - practical_notes

treverra_hook_required: false
satellite_voice_anchor_required: true

faqs_seed:
  - "Can I do Ripoll as a day trip from Barcelona?"
  - "How do I get from Barcelona to Ripoll?"
  - "Is the Santa Maria de Ripoll monastery worth the trip from Barcelona?"
  - "What are the monastery opening hours — does it close at midday?"
  - "What is the Romanesque style, and how does it differ from what I see in Barcelona?"
  - "What is a farga catalana — and why is the Farga Palau worth seeing?"
  - "What is the Mercadal del Comte Guifré?"

hero_image_direction: >
  The south-facing portalada of Santa Maria de Ripoll captured in full from a frontal angle —
  the entire 12th-century stone archway showing all seven carved narrative bands top to bottom,
  in afternoon light (south-facing facade; best 14:00–17:00 in summer). The carved figures must
  be legible, not flattened by overexposure. Pull back far enough to include the full archway
  height; include a small human figure at the base for scale if possible. This is the signature
  image for the destination. Rights note: the portal is a public monument; photography for
  editorial use does not require special permission, but commercial use may require notification
  to the Departament de Cultura, Generalitat de Catalunya. Source: dossier §9.

meta_description: "Day trip to Ripoll from Barcelona: the 12th-century \"Bible in stone\" portal, Catalan founding history, and a full-day programme — 90 min by direct Teisa bus."

tags:
  - gateway
  - satellite
  - day-trip
  - europe
  - spain
  - bcn-satellites

internal_link_candidates: []

multi_destination_caveat_required: false
publication_date_visible: false

# --- Editorial direction ---
direction_status: reviewer_approved
thesis: >
  Santa Maria de Ripoll's 12th-century carved portal — the "Bible in stone" — is one of the
  great works of European Romanesque sculpture and the founding burial site of the Catalan
  nation, standing 90 minutes from Barcelona on a direct bus with no equivalent anywhere
  in the city.
reader_outcome: >
  The reader can decide whether Ripoll earns a day from their Barcelona itinerary, understand
  the one reliable transport option (Teisa bus, 3×/day, ~1h30), plan a timed programme around
  the monastery's midday closure, and know exactly which audience this trip is built for.
voice_anchor: "you're flying into Barcelona — here's why Ripoll earns a day"

# --- Satellite extension (v2.1.1) ---
hub_anchor:
  name: Barcelona
  iata: BCN
  country: Spain

satellite_frame: day_trip

transport_primary_mode:
  mode: bus
  operator: "Teisa (Transports Elèctrics Interurbans S.A.)"
  route: "Barcelona Gran Via, 658 → Ripoll (direct)"
  duration: "~1h30"
  frequency: "3×/day in each direction"
  last_return: "UNCONFIRMED — verify at teisa-bus.com (or +34 972 201 896) before drafting; include exact time verbatim with 'as of [month year]'"
  cost_band: "~€18–23 one-way (Rome2Rio aggregation, June 2026 — replace with direct Teisa price at draft)"
  booking_notes: "Book via teisa-bus.com or at Barcelona Nord bus terminal; 3 daily departures means schedule flexibility is limited — confirm times before travelling"
  source: "(Rome2Rio, June 2026; Teisa operator site consulted June 2026)"
  friction_flag: yes
  friction_note: "Only 3 departures per day; last-return time UNCONFIRMED — treat as hard constraint when planning day programme"

season_windows:
  - name: "Spring / autumn sweet spot"
    range: "April–May, September–October"
    effect: "Milder temperatures (15–22°C), lower precipitation in May; October can be wetter; best balance of weather, monastery lighting (afternoon sun on the portal), and off-peak accommodation pricing. Source: Champion Traveler 2024; Weather Atlas Ripoll 2024."
  - name: "Mercadal del Comte Guifré (medieval market festival)"
    range: "Early August (2026 dates approx. August 8–11)"
    effect: "Annual festival filling Ripoll's streets with craft stalls, medieval re-enactments, local gastronomy, and costumed demonstrations; built around August 11 (traditional date of Count Guifré's death); significantly transforms the town's atmosphere; book accommodation weeks ahead. Source: festescatalunya.com; turismeacatalunya.cat 2025–2026."
  - name: "Peak summer"
    range: "June–August"
    effect: "Warmest weather (avg highs 25–27°C), most tourist activity, lowest precipitation; good for combining monastery with Pyrenean foothill scenery; summer crowds are modest at this scale."
  - name: "Winter cold caveat"
    range: "December–February"
    effect: "Average highs 4–6°C, sub-zero overnight lows, significant snowfall; monastery accessible year-round but logistics less forgiving; R3 disruption plus winter driving on C-17 adds friction. Source: Weather Atlas / WeatherSpark Ripoll December data 2024–2026."
  - name: "Vall de Núria rack railway seasonal note"
    range: "Year-round except annual maintenance closure (typically late November–mid-December)"
    effect: "Cremallera rack railway from Ribes de Freser operates most of the year; during R3 disruption, reaching Ribes de Freser from Barcelona via public transport adds substantially to the journey — practical primarily by car. Do not include Núria as a same-day option in the post under current conditions. Source: turistren.cat; pirineu365.cat consulted June 2026."

sibling_brief_slug: null
sibling_status: null

dossier_signals:
  off_radar_score: 8

# --- Open questions (blocker/warning items for drafter) ---
open_questions:
  - id: OQ-1
    severity: blocker
    question: "What is the exact last-return bus time from Ripoll to Barcelona on the current Teisa schedule?"
    source_to_check: "teisa-bus.com or +34 972 201 896"
    note: "This is the single most operationally critical datum in the post. Do NOT draft without a confirmed time. Include verbatim in practical notes with 'as of [month year]' date. Do not clear this blocker until confirmed."
  - id: OQ-2
    severity: warning
    question: "What is the current morning departure time from Barcelona to Ripoll, and what is the direct Teisa one-way price?"
    source_to_check: "teisa-bus.com"
    note: "Replace the Rome2Rio ~€18–23 estimate with operator-direct pricing at draft time. Cite as '(Teisa, [month year])' per honest-pricing rules."
  - id: OQ-3
    severity: warning
    question: "Has the R3 Rodalies line been restored? (Expected January 2027.)"
    source_to_check: "rodalies.gencat.cat"
    note: "If post is drafted after January 2027 and R3 has restored, rewrite transport section with rail as primary mode; reassess whether recommended_card_types should expand to [day_trip, weekend_trip]; include a revisit note in the brief."
  - id: OQ-4
    severity: info
    question: "Are there any winter/holiday-season variations to monastery opening hours (December–February)?"
    source_to_check: "visit.ripoll.cat or +34 972 704 203"
    note: "Standard hours captured (Mon–Sat 10:00–13:30/15:30–18:00; Sun 10:00–14:00). Winter hours not confirmed at research time. Verify before publishing any winter-visit guidance."
  - id: OQ-5
    severity: info
    question: "Does the Teisa Sunday morning bus arrive in Ripoll before 10:15, allowing a full Sunday visit?"
    source_to_check: "teisa-bus.com"
    note: "Sunday monastery and museum hours are 10:00–14:00 only. Arrival after 10:15 compresses the already-tight Sunday window significantly."
```

---

## Day structure (anchor-to-section mapping)

**Day plan — portalada + cloister + countal tombs → midday break → Farga Palau + Ethnographic Museum; Mercadal del Comte Guifré as early-August seasonal enhancement.**

Timed around monastery midday closure (13:30–15:30 weekdays; Sunday 10:00–14:00 only). Arrive at the monastery by ~10:30 at the latest. The 4 core anchors below map directly to the `day_plan` H2; sequence is morning → meal-break → afternoon → return prep.

1. **The portalada of Santa Maria — the "Bible in stone"** (H3, Tier 1; Anchor 3.1)
   Morning, first stop. The 12th-century carved archway — seven bands of Old Testament narrative from God enthroned above to mythical beasts at the base. Drafter: establish legibility and scale before moving to specific carved bands. Afternoon light is best for photography (south-facing facade), but the visit itself belongs in the morning to protect the pre-closure window. The "Bible in stone" phrase is the editorial hook and primary keyword cluster; introduce it here.

2. **The double-storey cloister** (H3, Tier 1; Anchor 3.2)
   Morning, immediately after the portalada — they are connected. Two floors of arcaded galleries with fantastical carved columns (12th–16th centuries); small garden with central fountain. Plan 30–45 minutes. Drafter: the interior quiet here contrasts the monumental exterior of the portal — use this transition.

3. **Countal tombs and the tomb of Guifré el Pelós** (H3, Tier 1/2; Anchor 3.3)
   Morning, inside the basilica — completes the pre-closure monastery circuit. The founding burial site of Catalonia's comital line; multi-language scriptorium display (Bibles of Ripoll). Admission €7.50 full / €5.50 reduced / €3.50 under 18 (Visit Ripoll, 2026). Drafter: this is where the Catalan founding-history thread lands; connect to the intellectual legacy (scriptorium → MNAC frescoes) for the reader who came from the MNAC.

   *Midday break — 13:30–15:30 (weekdays).* Lunch in town. Drafter: acknowledge the closure explicitly and frame it as a natural meal break, not a frustration. Mention a restaurant or two if the dossier supports specifics (dossier §5 references general Ripoll town services; drafter may use local knowledge for a brief eat-here note, flagged in the sidecar).

4. **Farga Palau (Palau Forge) + Museu Etnogràfic de Ripoll** (combined H3 or two short H3s; Anchors 3.4 and 3.5)
   Afternoon, after the midday break. Farga Palau: 17th-century Catalan iron forge (farga catalana — needs inline parenthetical on first use per Rule B), one of the last surviving examples; original waterwheel, furnace, two large hammers. Ethnographic Museum housed in the 12th-century Romanesque church of Sant Pere. Hours: Tue–Sat 10:00–13:30 / 16:00–18:00; Sun/holidays 10:00–14:00; closed Mondays. Ticket includes both sites (museuderipoll.org, 2026). Plan 45–60 minutes combined. Drafter: the forge differentiates the day from a pure architecture visit and gives the industrial-heritage reader a hook; the Romanesque church shell adds a resonant coda.

   *Return prep.* Before closing the day-plan section, the drafter should remind readers to confirm their return bus time (this ties to the blocker in open_questions; omit the exact time here pending OQ-1 resolution — drafter inserts the confirmed time at draft).

**Seasonal enhancement (early August only):**

5. **Mercadal del Comte Guifré** (H3 or inline addition to the day-plan intro; Anchor 3.6)
   If visiting early August (2026 dates: approx. August 8–11) this seasonal layer is available. Festival centred on the monastery square — craft stalls, medieval re-enactments, costumed demonstrations, local gastronomy; built around August 11 (traditional date of Count Guifré's death). Drafter: introduce as "if your dates align" seasonal note within the day-plan intro or as a standalone H3 under the day-plan H2. Do not present it as a year-round anchor.

**Anchors intentionally NOT in this day-plan:**

- **Camí del Ferro i del Carbó (Anchor 3.7)** — the 12 km cycling/walking path between Ripoll and Sant Joan de les Abadesses is excluded from the day-plan. It requires a car or bike to be practical; hiring a bike in Ripoll is not confirmed at research time. It also extends the day beyond the bus-constrained window. Note it in practical notes as an "if driving and want to extend" option.
- **Sant Joan de les Abadesses pairing** — reachable by car (9 min) or local Teisa bus (~20–30 min), but the logistics on a 3-per-day Teisa schedule are tight. By car it is viable; by bus it requires pre-verification of local connection times. Drafter may mention as a "by car, this pairs well" aside in practical notes or back_to_barcelona section; do NOT present it as a standard day-trip add-on for bus travelers.
- **Vall de Núria rack railway** — explicitly excluded from this post. Under R3 disruption, the combined journey to Núria from Barcelona via public transport is approximately 5+ hours round trip. Do not mention as a same-day option.

---

## Notes for drafter

**Rule A reminder.** Do not use `load-bearing`, `day frame`, `day-frame`, `single-day frame`, `gateway thesis`, `the brief`, `the dossier`, `the template`, `hinge`, `mechanic`, `editorial seed`, `hook seed`, or `voice anchor` in body prose or FAQ answers. In particular, "the day frame works because" → "a single day works because"; "earns a day" is allowed only in the title, slug, and satellite voice anchor context (explicit exception per templates §1 and §7).

**Banned clichés.** Do NOT use: `hidden gem`, `must-see`, `must-visit`, `must-do`, `off the beaten path`, `bucket list`, `instagrammable`, `instagram-worthy`, `secret spot`, `under-the-radar`, `undiscovered`, `well-kept secret`, `tucked away`, `quaint`. The off-radar score (8/10) lives in the dossier; it never appears in the post body.

**Audience framing.** State the audience boundary once — clearly, without apology — in the "Why Ripoll from Barcelona" section. The dossier's Section 7 gives the exact framing: if Romanesque architecture and Catalan history are specific interests (not just ambient curiosity), and if visiting the MNAC's Romanesque hall has left you wanting the origin site, Ripoll is the next logical step. For everyone else, the MNAC is sufficient. State this once; do not repeat the caveat throughout the post or hedge every paragraph.

**Rule B — cultural terms.** These terms need inline parenthetical on first use OR a dedicated FAQ entry (do both for the most significant terms):
- `portalada` — use inline parenthetical: e.g. "the portalada (the monastery's carved stone portal archway)"
- `farga catalana` — use inline parenthetical: e.g. "the farga catalana (Catalan forge — a pre-industrial iron-smelting technique using water-powered bellows)"; also has a FAQ seed
- `Romanesque` — FAQ seed provided; if the term appears in the opening sections before the FAQ context is established, add a brief parenthetical on first use
- `Mercadal del Comte Guifré` — FAQ seed provided; inline translation also acceptable: "the Mercadal del Comte Guifré (Wilfred's Count Market)"
- `scriptorium` — inline parenthetical: "the scriptorium (the monastery's manuscript-production workshop)"
- `Guifré el Pelós` — inline parenthetical: "Guifré el Pelós (Wilfred the Hairy, the 9th-century count credited with founding the Catalan nation)"

**Honest-pricing.** ALL pricing claims require an explicit source and date. The bus cost_band in this brief is a placeholder (Rome2Rio, June 2026). The drafter must replace it with a direct Teisa price. Monastery admission (€7.50 full / €5.50 reduced / €3.50 under 18) is sourced to Visit Ripoll 2026 — cite it as "(Visit Ripoll, 2026)." Do not use "current price" anywhere.

**Transport section.** The getting_there_from_barcelona section must:
- Lead with the Teisa bus as the primary mode, framed explicitly as "as of June 2026"
- Include the confirmed last-return time from Ripoll verbatim with "as of [month year]" (OQ-1 — this is a blocker; do not draft this section until confirmed)
- Acknowledge the R3 disruption clearly (not buried — state it in the first paragraph of the getting-there section or in a callout)
- Add the revisit note: "Transport accurate as of June 2026; check rodalies.gencat.cat for R3 restoration updates — if the line has restored by your travel dates, rail becomes the primary option"
- Include the car option (C-17, ~1h20, toll ~€4–6 each way) as secondary, especially for groups or drivers who want flexibility on the return schedule

**Definition-lead.** Every H2 must open with a 30–40 word answer block (25-word floor at QA). Practical notes is NOT exempt. The opening of the post's first body section (hook or why section) must establish desirability before the tactical case — name the carved portal, the Catalan founding narrative, the monastery's specific draw — before introducing the transit logistics.

**Image markers.** Hero slot: the south-facing portalada in full, afternoon light (see brief YAML `hero_image_direction`). Optional inline body marker 1: the double-storey cloister (arcade view, lower columns, fountain and garden; soft or morning light). Optional inline body marker 2: Farga Palau interior showing the original furnace and a water-powered hammer. Drafter emits `[IMAGE: {descriptor} — {description}]` placeholders; polisher resolves to Figure shortcodes.

**Sibling deeplink.** `sibling_brief_slug: null` — no sibling weekend card exists. The back_to_barcelona section should NOT include a deeplink sentence to a weekend brief. Clean omission per templates §8. If a Vic day-card brief is commissioned and published in the same batch, a natural cross-link is: "If the Romanesque thread has you wanting more, Vic's Episcopal Museum (MEV) is roughly 40 minutes closer to Barcelona on the same corridor" — include in back_to_barcelona or practical_notes with a link placeholder once the Vic slug is known.

**FlightCTA.** Exactly one, `to=BCN` (the hub IATA). Fires in the `flight_cta_to_hub` section (after "Why Ripoll from Barcelona"). No second CTA.

**Internal linking.** `internal_link_candidates` is empty at commissioning time. Note two planned candidates in the post sidecar:
- Vic satellite card (same batch, planned not yet published) — link when live
- Barcelona hub dossier (not yet created) — link from MNAC/Romanesque angle when available

