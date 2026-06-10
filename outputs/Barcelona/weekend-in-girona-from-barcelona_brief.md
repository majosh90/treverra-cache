# Brief: A Weekend in Girona from Barcelona

## Summary

`satellite-weekend-card` for Girona, Barcelona-hub. The post argues that an overnight stay unlocks what the day trip cannot: the Barri Vell at its own rhythm, a Saturday Mercat del Lleó, the Romanesque cloister at Sant Pere de Galligants, a proper dinner on the Rambla de la Llibertat, and a city that runs meaningfully cheaper than the Barcelona bed vacated. Dossier is substantively populated across all required sections (0, 0.5, 1, 2, 3, 4, 6). Transport is the cleanest in the BCN constellation — Renfe AVANT, 38–40 min, no transfers, last return past 22:00. Two carry-forward warnings require action from drafter: explicit hub-comparison language on El Call and Cathedral, and honest-pricing framing on rail fares and accommodation figures. Editorial direction carries verbatim from Card 02 with Status `reviewer_approved`.

---

## Editorial direction

**Status:** reviewer_approved

**Thesis:** A traveler willing to stay overnight in Girona gets what the day trip cannot deliver: the Barri Vell before the day-trippers arrive, a Saturday at the Mercat del Lleó, the Romanesque cloister at Sant Pere de Galligants, a proper dinner on the Rambla de la Llibertat, and a city that runs meaningfully cheaper than the Barcelona bed they vacated.

**Reader outcome:** The reader can plan a Girona overnight from Barcelona with a Day 1 / Day 2 itinerary in hand, accommodation tier and booking window confirmed, transport booked both ways, and a realistic sense of what the overnight unlocks beyond the day-trip core.

**Voice anchor:** you're flying into Barcelona — here's why Girona earns a weekend

---

## Flagged issues

1. **[warning]** Partial hub-uniqueness on El Call — Barcelona has its own El Call museum (MUHBA El Call) and medieval synagogue remains near Plaça de Sant Jaume, but Girona's Call is substantially more extensive as navigable urban fabric. Recommendation: drafter must include an explicit one-sentence comparison (e.g., "Barcelona's own Call is partially overlaid by later construction; Girona's is the more legible neighborhood of the two") — do not leave this implicit.

2. **[warning]** Partial hub-uniqueness on the Cathedral — Barcelona Cathedral (La Seu) is Gothic but three-aisled; Girona's nave is a single 23-metre span with no interior columns. Recommendation: drafter must name the engineering distinction explicitly; stating "widest Gothic nave in the world" without the Barcelona comparison does not discharge the partial-verdict obligation.

3. **[warning]** Rail fares are dynamic-pricing point-in-time snapshots (€7–€17 one-way; €14–€30 round-trip; Renfe/Omio/Trainline, June 2026). Recommendation: drafter must apply honest-pricing framing per templates §4 — "fares from approximately €X based on searches in June 2026 — check renfe.com for current pricing" — not present figures as stable or current.

4. **[warning]** Accommodation figures (€90–€180 mid-range/night; €70–€110 Jan–Feb) are approximate ranges from dossier §5; no explicit aggregator source date cited for those specific numbers. Recommendation: present as approximate reference ranges with "as of June 2026" context and a direction to verify current rates before booking. Do not present as firm quotes.

5. **[info]** Sibling cross-brief (Step 11.5): dossier §0.5 authorizes both `day_trip` and `weekend_trip` frames, but no Girona day brief (`*girona*day*_brief.md` or similar) exists in the Barcelona outputs directory as of this build. `sibling_brief_slug` and `sibling_status` are both null. A sibling day brief could be commissioned next to enable the deeplink in the "Back to Barcelona" section — when that brief is built, it should back-edit this brief's `sibling_brief_slug` field per the skill's Step 11.5 mechanic.

6. **[info]** Game of Thrones framing: mention GoT once at most (FAQ or practical-notes caveat), never as a section opener or primary draw. Do not use GoT framing in image alt text or captions. The 2019 survey data (5% visitor awareness, Catalan News) is the grounding citation for the honest editorial position.

7. **[info]** Temps de Flors evergreen framing required: the 2026 festival (May 9–17) has already occurred as of dossier date June 8, 2026. All post content must frame Temps de Flors as an annual event in the second week of May — "check girona.cat/turisme for the current year's exact dates" — not use 2026 dates as forward guidance.

8. **[info]** Cycling-culture anchor is an editorial judgment call: dossier §1 and §7 surface Girona's professional cycling base (100+ resident pro cyclists, multiple ProTour teams) as an undercovered angle; dossier §10 raises the question of whether the BCN weekend audience includes cycling-aware travelers at sufficient density to justify a named anchor. The day structure below folds cycling culture in as Day 2 color (Devesa park coffee stop observation) rather than a named H3 anchor. Reviewer may promote this to a named anchor if audience data warrants.

9. **[info]** No BCN hub dossier exists as of June 2026. The satellite voice anchor references "flying into Barcelona" but there is no `/blog/{barcelona-hub-slug}` internal link target yet. `internal_link_candidates` is empty. When a Barcelona hub post is commissioned and published, it becomes the primary cross-link target for both Girona satellite cards. Tarragona, Tossa de Mar, and Vic satellite cards are anticipated future sibling links once those posts are published.

---

## Brief (YAML)

```yaml
post_type: satellite-weekend-card
sub_shape: null
title: "A Weekend in Girona from Barcelona"
slug: weekend-in-girona-from-barcelona
slug_status: pending_uniqueness_check

destination_iata: BCN
destination_city: Girona
destination_country: Spain
destination_region: europe

related_destinations:
  - BCN

target_keywords:
  primary: "weekend in girona from barcelona"
  secondary:
    - "girona overnight trip"
    - "girona weekend guide"

length_floor: 1800

voice_notes_applied: true

sections:
  - hook
  - why_girona_from_barcelona
  - flight_cta_to_hub
  - getting_there_from_barcelona
  - day_1
  - where_to_stay_overnight
  - day_2
  - back_to_barcelona
  - practical_notes

treverra_hook_required: false
satellite_voice_anchor_required: true

faqs_seed:
  - "Is Girona worth staying overnight, or is a day trip enough?"
  - "How do I get from Barcelona to Girona?"
  - "When is the Mercat del Lleó open?"
  - "What is Temps de Flors in Girona?"
  - "Is Girona cheaper than Barcelona?"
  - "What is El Call in Girona?"
  - "Do I need to book Girona Cathedral tickets in advance?"
  - "What is pa amb tomàquet?"

hero_image_direction: "Cases de l'Onyar — the painted-house row (yellows, oranges, reds, blues) viewed from Pont de Pedra or the Eiffel Bridge, reflected in the Onyar River. Late-afternoon light with warm tones. Horizontal composition, wide enough to show the full terrace of compressed facades. Avoid: Game of Thrones location framing in alt text or caption; describe as 'painted houses along the Onyar River in Girona's old town' or similar. This is Girona's clearest single-frame signal that the city differs from Barcelona."

meta_description: "A weekend in Girona from Barcelona: Renfe AVANT in 40 min, medieval El Call, widest Gothic nave in the world, Mercat del Lleó — what one overnight unlocks."

tags:
  - gateway
  - satellite
  - weekend-trip
  - europe
  - spain
  - bcn-satellites

internal_link_candidates: []

multi_destination_caveat_required: false
publication_date_visible: false

# Editorial direction
direction_status: reviewer_approved
thesis: "A traveler willing to stay overnight in Girona gets what the day trip cannot deliver: the Barri Vell before the day-trippers arrive, a Saturday at the Mercat del Lleó, the Romanesque cloister at Sant Pere de Galligants, a proper dinner on the Rambla de la Llibertat, and a city that runs meaningfully cheaper than the Barcelona bed they vacated."
reader_outcome: "The reader can plan a Girona overnight from Barcelona with a Day 1 / Day 2 itinerary in hand, accommodation tier and booking window confirmed, transport booked both ways, and a realistic sense of what the overnight unlocks beyond the day-trip core."
voice_anchor: "you're flying into Barcelona — here's why Girona earns a weekend"

# Satellite extension (v2.1.1)
hub_anchor:
  name: Barcelona
  iata: BCN
  country: Spain

satellite_frame: weekend_trip

transport_primary_mode:
  mode: rail
  operator: Renfe (AVANT high-speed service)
  duration: "38–40 minutes"
  cost_band: "from approximately €7–€17 one-way; round trip approximately €14–€30 (searches as of June 2026 — verify at renfe.com)"
  source: "(Renfe operator pages, renfe.com; Omio, omio.com; Trainline, thetrainline.com; June 2026)"

season_windows:
  - name: "Temps de Flors"
    range: "Second week of May annually (check girona.cat/turisme for current-year dates)"
    effect: "Over 100 floral installations across the Barri Vell including usually-closed private courtyards; free entry; 350,000+ visitors over 9 days. Accommodation fills 3–4 weeks ahead — midweek nights have better availability than weekends during the festival."
  - name: "Spring shoulder"
    range: "April to early June (excluding Temps de Flors week)"
    effect: "Best overall conditions — 15–22°C, longer days, crowds below summer peak. Recommended default window."
  - name: "Summer peak"
    range: "July through August"
    effect: "Midday heat 28–32°C; coach-tour crowds peak in August. Early arrivals (pre-10:00) recommended; exposed city walls and El Call stairways uncomfortable 11:00–17:00. Accommodation pricing elevated."
  - name: "Autumn shoulder"
    range: "Mid-September to early October"
    effect: "Excellent conditions — temperatures cooler, day-tripper volumes down from August peak."
  - name: "Fires de Sant Narcís"
    range: "Late October to early November (2025: October 24–November 2; annual timing)"
    effect: "Girona's largest annual festival honoring the city's patron saint — correfoc (fire-run), castells (human towers), parades. Most events free; lodging pricing uptick in late October."
  - name: "Winter quiet"
    range: "January–February"
    effect: "Low crowds, reduced accommodation (approximately €70–€110/night). Core monuments open. Cold and sometimes wet (5–13°C)."

sibling_brief_slug: null
sibling_status: null

dossier_signals:
  off_radar_score: 3
```

---

## Day structure (anchor-to-section mapping)

**Day 1 — Cathedral, El Call, city walls, Onyar riverfront**

*4–5 anchors; draws from dossier §3 day-trip core (items 1–6, sequenced for morning-to-evening flow)*

1. **Catedral de Girona** — open from 10:00 (Cathedral + Sant Feliu €7.50 adults; Cathedral + Sant Feliu + Art Museum combo €12; catedraldegirona.cat, 2026). Morning visit, before coach groups arrive. Drafter must name the single 23-metre nave span explicitly and note contrast with Barcelona Cathedral's three-aisled layout.
2. **El Call — Girona's medieval Jewish quarter** — Museu d'Història dels Jueus at Carrer de la Força 8 (€4 adults; open Tue–Sat 10:00–18:00, Mon/Sun 10:00–14:00; girona.cat/call, 2026). Allow 1.5–2 hours for the quarter plus museum combined. Drafter must include explicit comparison: Barcelona's MUHBA El Call is partially overlaid by later construction; Girona's is a more legible navigable neighborhood.
3. **Passeig de la Muralla — city walls walk** — free; approximately 45–60 minutes; best accessed from behind the Cathedral. Late-afternoon light favors views over the Barri Vell rooftops toward the Pyrenean foothills.
4. **Catalan lunch in the Barri Vell** — menú del dia €12–€18 on Rambla de la Llibertat and adjacent streets. Rule B terms to handle inline or via FAQ: *pa amb tomàquet* (bread rubbed with tomato and olive oil), *botifarra amb mongetes* (grilled Catalan pork sausage with white beans), *crema catalana* (Catalan custard with caramelized sugar crust). Treat *menú del dia* with an inline parenthetical on first use.
5. **Cases de l'Onyar** — the painted-house riverfront; best viewing from Pont de Pedra or the Eiffel Bridge (1876 iron footbridge by Gustave Eiffel's engineering firm). Best light: late afternoon approximately 17:00–19:00. No ticket required. Casa Masó (northern end of the row) has seasonal opening hours — direct readers to girona.cat to check.

Day 1 concludes at the Rambla de la Llibertat for evening — the local aperitivo-hour crowd arrives after tour groups leave. Dinner on the river or in the Barri Vell. Day 1 sets up the overnight rationale.

*Note:* **Banys Àrabs (Arab Baths)** — dossier §3 item 5; this anchor is day-trip-core material that the day card carries explicitly. For the weekend card, the Arab Baths are a natural fit on Day 1 if time allows after the city walls (€3 adults, 30–40 min; banysarabs.cat, 2026). Brief leaves the decision to drafter — it can be woven into the city walls sequence or positioned as a quick stop before lunch. If drafter omits it from Day 1 body prose, flag it as an "if you have time" aside in practical-notes.

---

**Where to stay overnight — single paragraph, no 3-night language**

*draws from dossier §5 weekend traveler notes*

Hotels in and near the Barri Vell: Hotel Museu Llegendes de Girona (historic center, near Cathedral and Arab Baths) and Hotel Nord 1901 (a few minutes' walk from the old town) are named examples. Mid-range nightly rates approximately €90–€180 (April–October); approximately €70–€110 in January–February — approximate ranges as of June 2026, verify current rates before booking. Drafter must apply honest-pricing framing. Booking in advance is essential during Temps de Flors (second week of May) — accommodations fill 3–4 weeks ahead; midweek during the festival has better availability than weekends. No "extending to 3 nights" language; 2-night cap is structural.

---

**Day 2 — Mercat del Lleó, Sant Pere de Galligants, Pujada de Sant Domènec**

*3–4 anchors; draws from dossier §3 overnight-pivot additions (items 7–9); day opens early before the Mercat closes at 14:00*

1. **Mercat del Lleó — Saturday morning** — open Mon–Sat 07:00–14:00; Plaça Calvet i Rubalcaba. A functioning local market (60+ stalls; artisan botifarra, local cheeses, Catalan charcuterie). Note the contrast with La Boqueria: the Lleó retains a working local-market character where Girona residents shop. Drafter should apply Rule B to *botifarra* on first use (or defer to the FAQ). A Saturday morning visit is the timing rationale; flag for drafter that the post should not assume a weekday visit is equally optimal.
2. **Sant Pere de Galligants — Romanesque monastery and archaeological museum** — open June–September Tue–Sat 10:30–19:00, Sun/holidays 10:00–14:00; October–May Tue–Sat 10:00–18:00, closed Mondays. €7 adults (patrimoni.gencat.cat, 2026). Allow 1–1.5 hours. Drafter should name the paired Romanesque columns and sculpted cloister capitals as the architectural draw. Rule B: *Romanesque* is likely known to this audience but if drafter treats it as a cultural-term trigger, a parenthetical ("Romanesque — the pre-Gothic style of rounded arches and carved capitals") is acceptable.
3. **Pujada de Sant Domènec** — stepped street flanked by Renaissance palaces (Palau dels Agullana, 15th–16th century) and baroque Sant Martí Sacosta facade. Free, no ticket. 30–45 minutes for a deliberate walk. During Temps de Flors, installations concentrate here. Day 2 afternoon close — pace toward the station for the return train.

*Cycling culture as Day 2 color:* The professional cycling community (100+ resident pro cyclists; multiple ProTour teams including Israel Premier Tech and EF Education First) gathers at café stops near Plaça de la Independència and along the Devesa park on morning training rides. Drafter may weave this in as atmospheric color in the Day 2 morning section — "you may share the café terrace with riders in kit before the Mercat opens." Not a named H3 anchor per reviewer instructions at flagged issue #8 above; reviewer may promote if warranted by audience data.

*Return train:* Last trains from Girona to Barcelona past 22:00. A Day 2 that finishes Pujada de Sant Domènec by 17:00–18:00 leaves time for a final drink on the Rambla de la Llibertat before a 20:00–21:00 train.

---

**Anchors not in this brief's day structure:**

- **Banys Àrabs** — included as an "if you have time" Day 1 aside (see Day 1 notes above); not assigned a named H3 anchor position in Day 2 because the morning pivot opens Day 2 at the Mercat (before 14:00 close).
- **El Celler de Can Roca** — not an anchor for either card. If mentioned, orientation context only with explicit ~1-year booking-lead caveat (dossier §10, FAQ 12). Drafter should avoid prominently featuring it.
- **GoT filming locations** — not an anchor. Mention once only (FAQ 5 from seed), never as a section opener.

---

## Notes for drafter

**Rule A compliance (templates §7, hard fail):** The following pipeline-vocabulary terms are banned in body prose and FAQ answers: `load-bearing`, `day frame`/`weekend frame`, `single-day frame`, `gateway thesis`, `the brief`/`the dossier`/`the template` (as pipeline artifacts), `hinge` (editorial sense), `mechanic` (editorial sense), `editorial seed`, `hook seed`, `voice anchor`. Use the translation table: "with a weekend you can also do X" not "the weekend frame unlocks X"; "what one overnight gets you" not "the weekend frame's unlock." The satellite locked title pattern and the "earns a weekend" voice-anchor phrasing are explicit exceptions.

**Partial hub-uniqueness — REQUIRED explicit comparisons (flagged issues #1 and #2):** Both the El Call and Cathedral sections must include brief, concrete comparative language. These are not optional color — they are required to discharge the partial-duplication verdict. Suggested language is in the Day 1 anchor notes above. Drafter must not assume the reader infers the distinction.

**GoT — once max, never section lead:** Game of Thrones may appear once in the post, in the FAQ for "Is Girona just a Game of Thrones filming location?" (faqs_seed item, though not seeded explicitly above — add it as an 8th or handle within FAQ 6 from the dossier). Do not lead any Day 1 or Day 2 anchor with GoT framing. Do not use GoT framing in image alt text.

**Temps de Flors — evergreen framing only:** All references must frame the festival as annual, second week of May, with "check girona.cat/turisme for the current year's exact dates." Do not cite May 2026 dates as forward guidance. This applies to both the season_windows pass-through in practical-notes and any FAQ answer.

**Rule B — Catalan cultural terms to handle inline or via FAQ:**
- *pa amb tomàquet* — inline parenthetical on first use: "(bread rubbed with tomato and olive oil — the standard Catalan bread service)"
- *botifarra* — inline: "(a Catalan fresh or cured pork sausage)" or dedicate FAQ "What is pa amb tomàquet?" to cover the broader Catalan bread culture
- *crema catalana* — inline: "(Catalan custard with a caramelized sugar crust)"
- *menú del dia* — inline: "(fixed-price two- or three-course lunch)"
- *Barri Vell* — inline on first use: "(Girona's old quarter)"
- *El Call* — covered by dedicated FAQ seed "What is El Call in Girona?" — no need for an additional inline if FAQ is present
- *correfoc* and *castells* — if mentioned in Fires de Sant Narcís context, inline parentheticals: *correfoc* "(a fire-run procession)"; *castells* "(human tower building, a Catalan tradition)"
- *Mercat del Lleó* — name is self-explanatory as "Girona's central indoor market"; no Rule B trigger

**Honest-pricing dating:** Every fare and accommodation figure carries "as of June 2026" context and a direction to verify (renfe.com for rail; booking platforms for accommodation). Never use "current," "available now," or "live price."

**Answer blocks:** Every H2 section opens with a 30–40 word answer block, liftable by an answer engine. Practical-notes is not exempt.

**Image markers for weekend card:** Hero (Cases de l'Onyar, per hero_image_direction above) lives in frontmatter only. Two section-break inline markers required — one before Day 1 H2, one before Day 2 H2 — per templates §9. Suggested subjects from dossier §9: Day 1 marker = Cathedral single nave looking toward apse (full width, absence of interior columns visible); Day 2 marker = Mercat del Lleó stall detail (Catalan charcuterie, candid).
