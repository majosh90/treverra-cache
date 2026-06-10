# Editorial planner cards: Vic (satellite of Barcelona)

## Summary

Two satellite cards produced — a `satellite-day-card` and a `satellite-weekend-card` — forming a sibling pair orbiting Barcelona (BCN). The day card serves the time-constrained Barcelona traveller fitting Vic in as a focused interlude: MEV as the arrival anchor, Plaça Major market timing as the scheduling key, embotits circuit and a café lunch under the arcades. The weekend card serves the traveller who treats Vic as an overnight pivot: a slower, unhurried Cathedral/Sert visit on the afternoon of Day 1, a working-town evening not designed around tourist turnover, and the Saturday market as the Day 2 centerpiece rather than a rushed last-active-hour catch. Three planner-level flags are raised: one on MEV partial hub-uniqueness (carry-forward from dossier §11, relevant to both cards' thesis framing), one on Mercat Medieval 2026 date handling, and one on the absence of a Barcelona hub dossier (affects internal linking for both cards).

---

## Planner-level flagged issues

1. **[warning]** MEV partial hub-uniqueness — the MEV's Romanesque collection is complementary to, not fully distinct from, the MNAC's Barcelona Romanesque galleries (MNAC holds detached frescoes; MEV holds three-dimensional objects: sculpture, metalwork, textiles). Both draw from the same Catalan Romanesque tradition. Both cards' theses must frame MEV as the "other half of the picture" for MNAC visitors, not as a superior or fully non-overlapping collection. Recommendation: in brief-builder, wire the thesis to the complementarity argument — "the MNAC shows what was detached from the walls; the MEV holds what stood on the altars" — rather than an independence argument. This is the editorial-honesty obligation from dossier §7.

2. **[info]** Mercat Medieval 2026 dates unconfirmed as of research date (June 2026). The 2024 and 2025 editions both ran December 6–8; the pattern is consistent but the 2026 dates are not posted on vic.cat. Both cards (and their briefs) should reference "typically the first weekend of December" rather than specific 2026 dates. The weekend card's seasonal notes are particularly affected; brief-builder should carry this as a seasonality flag.

3. **[info]** No Barcelona hub dossier exists yet. Both cards carry `dossier_dependency: requires_barcelona_hub_dossier` for their internal-link candidates — the cards cannot carry a back-link to a Barcelona gateway post until that dossier is commissioned and a post published. When the Barcelona hub dossier is built, the Vic posts should be updated to include an internal link. Ripoll (the next R3 stop north) is called out as a natural sibling in dossier §8; when a Ripoll satellite dossier is commissioned, both Vic cards should note the Vic + Ripoll combination on the same R3 line.

---

## Cards

### Card 01: Vic in a Day from Barcelona: MEV, Plaça Major, and the Embotits Capital

```yaml
card_id: vic_satellite-card-01
proposed_title: "Vic in a Day from Barcelona: MEV, Plaça Major, and the Embotits Capital"
proposed_slug: vic-day-trip-from-barcelona-mev-placa-major-embotits
post_type: satellite-day-card
sub_shape: null
thesis: "A Barcelona traveller with one open day gets something the MNAC cannot give them — Vic's three-dimensional Romanesque collection, a 9th-century working market, and the source of the llonganissa that Barcelona sells as an import — all on a 90-minute commuter train."
reader_outcome: "The reader can plan and execute a Vic day trip from Barcelona the same evening: book the R3 train, target a Tuesday or Saturday for the market, arrive in time for MEV, and return after dinner on the late train."
voice_anchor: "you're flying into Barcelona — here's why Vic earns a day"
gateway_thesis_seed: "you're flying into Barcelona — here's why Vic earns a day for the three-dimensional Romanesque collection the MNAC doesn't hold and the embotits you can only buy at the source"
dossier_sections_leaned_on: [0, 0.5, 1, 2, 3, 4, 6]
target_keywords_proposed:
  - "vic day trip from barcelona"
  - "museu episcopal de vic"
  - "vic spain"
length_floor_proposed: 1400
opportunity_estimate: null
commercial_relevance_notes: "The 'day trip from Barcelona' search pattern is well-established and high-volume; Girona and Montserrat dominate this cluster but Vic has virtually no English-language SEO competition at the day-trip level. The MEV angle — 'the Romanesque complement to the MNAC' — is editorially differentiated and searches for the museum itself are likely low-volume but high-intent (culturally engaged travellers already in planning mode)."
dependencies: []
dossier_dependency: null
sibling_card_id: vic_satellite-card-02
direction_status: skill_drafted
flagged_issues:
  - severity: warning
    description: "MEV is partial hub-uniqueness vs. Barcelona's MNAC (dossier §7, §11). The day card's thesis rests on the MEV's three-dimensional Romanesque objects as distinct from the MNAC's detached frescoes — this is accurate but requires careful framing. The brief must position MEV as complementary to MNAC, not superior or non-overlapping. A reader who has visited the MNAC and found it satisfying needs the 'other half of the picture' argument, not the 'completely different museum' argument."
    recommendation: "Brief-builder should anchor the MEV framing explicitly in the complementarity argument from dossier §1 and §7: 'The MNAC holds the frescoes that were stripped from the walls; the MEV holds the altarpieces and sculpture that stood on them.' This is the honest, differentiated hook."
  - severity: warning
    description: "MEV admission price (€8.50 as of 2025) and last-train return (~22:30–22:51) both require pre-publication verification — dossier §10, §11. These are load-bearing figures in the practical planning layer of the day card."
    recommendation: "Brief-builder should tag both figures with a verification flag in the brief; drafter should include parenthetical source + date; QA should check both figures are within the stale-source threshold before publish."
  - severity: info
    description: "Market-day timing (Tue/Sat, 08:00–14:00) is a scheduling dependency that materially affects the day card's value. A Saturday arrival catching the market's last active hour (10:00–14:00) is the optimal day-trip pattern. The post should make this timing concrete, not advisory."
    recommendation: "Brief-builder should structure the day plan around a Saturday morning; the 'Getting there' section should note the 08:30 departure from Sants, ~10:00–10:15 arrival in Vic, with the market sequence running first and MEV filling the afternoon."
  - severity: info
    description: "Sagalés bus last return (~18:35) needs a friction flag in the practical notes so readers don't accidentally plan a return on the bus and miss the evening. Rail is unambiguously the primary option."
    recommendation: "Brief should note rail as the default and flag the bus last-return explicitly as a constraint — e.g., 'the last Sagalés bus back to Barcelona leaves Vic at around 18:35 on weekdays, before dinner; use the train.'"
  - severity: info
    description: "Three xarcuteria shop names (Can Vilada, Xarcuteria Solà, Ca La Teresona 1837) are from the Culinary Backstreets 2016 source (pre-window) and other secondary sources. Operating status should be verified before publication."
    recommendation: "Add an operating-status verification flag in the brief; drafter should not present these as definitively open without checking."
```

**Rationale.** The day card rests on three non-overlapping draws that are either unique to Vic or unavailable in Barcelona: the MEV's three-dimensional Romanesque objects (complementary to, not replicating, the MNAC's frescoes), the Plaça Major's 9th-century continuous market on Tuesdays and Saturdays, and the embotit source-market experience on the Osona plain's PGI-tied microclimate. The R3 commuter train (direct, ~€8 one-way, last return past 22:00) makes logistics uncomplicated, and the day plan structure — market in the morning, MEV in the afternoon, embotit lunch under the arcades, evening train — fits naturally within a single day. Dossier §1, §2, §3, and §7 all support the card substantively. The day card is the primary commercial draw in this sibling pair; the off-radar score of 6 means English-language SEO competition is minimal in this post shape.

---

### Card 02: A Weekend in Vic from Barcelona: Cathedral, Market, and a Working Town

```yaml
card_id: vic_satellite-card-02
proposed_title: "A Weekend in Vic from Barcelona: Cathedral, Market, and a Working Town"
proposed_slug: weekend-in-vic-from-barcelona
post_type: satellite-weekend-card
sub_shape: null
thesis: "For the Barcelona traveller with a free weekend, Vic in two days gives what the day trip can't: an unhurried afternoon with the Sert murals when the Cathedral nave is quiet, a working-town evening dinner that isn't designed around tourist throughput, and the Saturday market as a Day 2 centerpiece rather than a rushed last-hour catch."
reader_outcome: "The reader can plan a two-day Vic weekend from Barcelona with a logical itinerary: Day 1 arriving for MEV and an afternoon Cathedral visit, an overnight in Vic or at the Parador, and Day 2 centred on the Saturday market and embotits circuit before a relaxed afternoon return."
voice_anchor: "you're flying into Barcelona — here's why Vic earns a weekend"
gateway_thesis_seed: "you're flying into Barcelona — here's why Vic earns a weekend: the Sert murals need quiet, the Saturday market needs morning time, and the embotit shops deserve more than a rushed pass"
dossier_sections_leaned_on: [0, 0.5, 1, 2, 3, 4, 6]
target_keywords_proposed:
  - "weekend in vic from barcelona"
  - "vic barcelona day trip"
  - "vic spain travel"
length_floor_proposed: 1800
opportunity_estimate: null
commercial_relevance_notes: "Weekend-trip content from Barcelona is a moderately searched pattern; Vic's position as a low-competition destination in this cluster is an advantage. The weekend card unlocks the overnight accommodation layer (Parador de Vic-Sau, Les Clarisses, UP Rooms Vic) and the Mercat Medieval seasonal draw — both have commercial affiliate or booking-link potential that the day card does not. The 'working town with no tourist orientation' angle is a credible differentiator from the Girona/Montserrat weekend weekend pattern."
dependencies: []
dossier_dependency: null
sibling_card_id: vic_satellite-card-01
direction_status: reviewer_approved
flagged_issues:
  - severity: warning
    description: "MEV partial hub-uniqueness (same structural issue as Card 01) — the weekend card's MEV framing must maintain the complementarity argument and not overstate distinctness from the MNAC."
    recommendation: "Brief-builder should use the same framing guidance as Card 01 — the MNAC/MEV split is 'frescoes vs. altarpieces,' not 'two competing Romanesque collections.'"
  - severity: info
    description: "Overnight accommodation editorial decision needed: Parador de Vic-Sau (14 km out, atmospheric, higher-priced) vs. UP Rooms Vic or Les Clarisses (in-centre, more accessible) — dossier §10, open question 7. The weekend card's accommodation section depends on which audience the brief targets: special-occasion/couples framing supports the Parador; practical traveller framing supports the town-centre options."
    recommendation: "Brief-builder should surface this as an editorial decision flag for the reviewer before commissioning. The card is valid either way; the choice shapes the weekend card's voice and accommodation section."
  - severity: info
    description: "Mercat Medieval de Vic (typically first weekend of December) is the strongest seasonal draw for the weekend card but 2026 dates are unconfirmed. The weekend card's seasonal framing should use 'typically the first weekend of December' — not specific 2026 dates."
    recommendation: "Brief-builder should note this as a seasonality flag; the drafter should use the 'typically' phrasing and not commit to specific 2026 dates until confirmed on vic.cat."
  - severity: info
    description: "The Espai Sert and Osona countryside/Parador anchors (dossier §3, marked [W]) add depth to Day 2 of the weekend card but are secondary to the market/Cathedral/MEV core. The brief should assign these as optional enrichment rather than required anchors — the weekend card needs 8–12 anchors total and these contribute without being load-bearing."
    recommendation: "Brief-builder should include Espai Sert as a natural add-on to the Cathedral visit (same ticket, no extra logistics) and note the Parador surroundings as an option for travellers staying outside town. Neither needs its own H3 unless anchor count falls short."
  - severity: info
    description: "R3 line track-work closures (historical pattern; October 2025 closure documented) — standard verification caveat appropriate in practical notes. The weekend card's 'getting there' section should include a note to check for planned closures."
    recommendation: "Standard line: 'Check rodalies.gencat.cat for planned R3 maintenance closures before booking accommodation — the line has an established pattern of brief track-work windows.'"
```

**Rationale.** The weekend card claims a distinct reader from Card 01: not the day-tripper fitting Vic into a Barcelona trip, but the traveller who wants to slow down and engage with Vic on its own terms — unhurried Sert murals, an evening meal at a local restaurant not running on tourist-turnover timing, and the Saturday market as the morning centerpiece of Day 2 rather than a rushed 10:00–14:00 window. The dossier §3 anchors cleave naturally into a Day 1 set (MEV, Cathedral with Espai Sert, Roman Temple, Plaça Major evening) and a Day 2 set (Saturday market, embotits circuit, Osona extension option), supporting a weekend structure without padding. The Mercat Medieval seasonal angle and the overnight accommodation layer (Parador de Vic-Sau being one of the stronger Parador locations in the region) give the weekend card commercial differentiation from the day card. The sibling pairing is valid — the two cards serve readers in different time positions relative to the same destination.

---

## Angles surfaced but not commission-ready

1. **Vic + Ripoll: A Two-Day Romanesque Trail on the R3** — `gateway-primer-listicle` (single-destination, day-trip-pairing variant) or `satellite-day-card` for Ripoll. Angle: the R3 line runs directly from Barcelona through Vic to Ripoll (~35 minutes further north); a two-day trip pairing the MEV with the Monestir de Santa Maria de Ripoll is a natural Romanesque trail. The angle is credible and dossier §8 surfaces it explicitly, but it requires a Ripoll satellite dossier before commissioning. Unlock requires: commission of a Ripoll satellite dossier; once both Vic and Ripoll posts exist, a combination pointer can be built.

2. **Girona vs. Vic from Barcelona: Choosing Your Day Trip** — `treverra-promote` (comparative). Angle: both are the same journey distance from Barcelona on separate rail lines; Girona offers medieval Jewish quarter + cathedral + walls; Vic offers MEV + Romanesque + embotits. Dossier §8 surfaces this cross-link explicitly. Not satellite-card territory (satellite dossiers don't carry comparative shapes). Unlock requires: a Girona satellite dossier plus a dedicated comparative post brief; the Vic dossier alone is insufficient — the comparison requires substantive Girona-side content.

