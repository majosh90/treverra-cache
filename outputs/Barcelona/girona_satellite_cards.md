# Editorial planner cards: Girona (satellite of Barcelona)

## Summary

Two satellite cards produced: a `satellite-day-card` and a `satellite-weekend-card` forming a sibling pair, per Section 0.5 `recommended_card_types: [day_trip, weekend_trip]`. The day card serves the time-constrained traveler using Girona as a single-day interlude in a Barcelona-anchored trip; the weekend card serves the traveler for whom Girona is the overnight centerpiece with deliberate pacing. Sibling distinctness check passed — the two cards claim distinct readers and cannot be collapsed. Dossier density is strong across all required sections (9 anchors, 12 FAQ seeds, substantive caveats). Two planner-level warnings are carried forward from dossier §11.

---

## Planner-level flagged issues

1. **[warning]** Partial hub-uniqueness on El Call and Cathedral must be made explicit in both posts. Both draws carry partial duplication verdicts relative to Barcelona (Barcelona's own El Call is less extensive; Barcelona Cathedral follows a three-aisled layout vs. Girona's single-span nave). Leaving the comparison implicit risks disappointment from Barcelona veterans. Recommendation: brief-builder must include explicit comparison language for each partial-verdict draw in both cards; reviewer should confirm this is in scope before commissioning.

2. **[warning]** Rail fare figures (€7–€17 one-way; €14–€30 round trip from Renfe/Omio/Trainline, June 2026) are dynamic-pricing point-in-time snapshots. Both posts must apply honest-pricing framing per templates §4. Recommendation: drafter must not present these figures as stable; use "fares from approximately €X as of June 2026 — check renfe.com for current pricing" in both cards.

3. **[info]** No Barcelona hub dossier exists as of June 2026. The satellite voice anchor ("you're flying into Barcelona — here's why Girona earns a day/weekend") references Barcelona as the hub, but no `/blog/{barcelona-hub-slug}` internal link target exists yet. Recommendation: brief-builder should leave the hub link as a pending placeholder; the reviewer should note this dependency in the commissioning queue.

4. **[info]** Game of Thrones over-hype vector (dossier §11). Both posts should reference GoT once at most (FAQ or caveat), never as a section opener or primary draw. Recommendation: carry this constraint into both briefs as a drafter direction note.

5. **[info]** Temps de Flors 2026 dates are already past (festival ran May 9–17, 2026; dossier dated June 8, 2026). Any post content must frame Temps de Flors as a recurring annual event with a direction to check girona.cat/turisme for the current year's dates — not use 2026 as forward guidance. Applies to both cards. Recommendation: brief-builder should carry a dated-content flag for this item.

---

## Cards

### Card 01: Girona in a Day from Barcelona

```yaml
card_id: girona_satellite-card-01
proposed_title: "Girona in a Day from Barcelona"
proposed_slug: girona-day-trip-from-barcelona
post_type: satellite-day-card
sub_shape: null
thesis: "A time-constrained traveler on a Barcelona trip earns more medieval depth from one day in Girona — El Call, the single-span Gothic nave, the walkable Roman walls — than from a second day in Barcelona's own Gothic Quarter."
reader_outcome: "The reader can plan a Girona day trip from Barcelona Sants the same evening: train booked, four-to-six anchor itinerary laid out, realistic time budget confirmed, and transport logistics settled."
voice_anchor: "you're flying into Barcelona — here's why Girona earns a day"
gateway_thesis_seed: "you're flying into Barcelona — here's why Girona earns a day for a Gothic nave with no parallel in the city, a medieval Jewish quarter more legible than Barcelona's own, and a 40-minute train that costs less than a Barcelona taxi"
dossier_sections_leaned_on: [0, 0.5, 1, 2, 3, 4, 6]
target_keywords_proposed:
  - "girona day trip from barcelona"
  - "barcelona to girona train"
  - "day trip from barcelona"
length_floor_proposed: 1400
opportunity_estimate: null
commercial_relevance_notes: "The 'day trip from Barcelona' search pattern is among the highest-volume Barcelona-adjacent queries; Girona is the canonical answer in most existing guides. Competing content is abundant but largely generic — an anchored, specific post (El Call, nave engineering, wall walk, time budget) has a strong differentiation angle. Search volume unknown without keyword data."
dependencies: []
dossier_dependency: null
sibling_card_id: girona_satellite-card-02
direction_status: skill_drafted
flagged_issues:
  - severity: warning
    description: "El Call and Cathedral both carry partial hub-uniqueness verdicts (Barcelona has its own El Call museum; Barcelona Cathedral is Gothic but three-aisled). The post must include brief, explicit comparison language for each — not just assert Girona's distinction."
    recommendation: "Brief-builder should include a named comparison in both the El Call and Cathedral anchor sections, per dossier §7 and §11 flagged issue."
  - severity: warning
    description: "Rail fares (€7–€17 one-way, June 2026) are dynamic-pricing snapshots and will shift by date and booking window."
    recommendation: "Apply honest-pricing framing in the transport section per templates §4: 'fares from approximately €X as of June 2026 — verify at renfe.com.'"
  - severity: info
    description: "GoT framing risk: Game of Thrones filming connection is a known traffic draw but sets a misleading expectation for non-fans. The 2019 survey data (5% visitor awareness, Catalan News) grounds the honest editorial position."
    recommendation: "Mention GoT once (FAQ or practical-notes caveat), do not lead any section or anchor with it, do not use GoT framing in image alt text or captions."
  - severity: info
    description: "El Celler de Can Roca (~1 year booking wait) is not a realistic day-trip anchor. Including it without caveat language would mislead the day-trip reader most."
    recommendation: "If mentioned at all in this card, frame only as orientation context with explicit booking-lead-time caveat."
  - severity: info
    description: "Temps de Flors 2026 dates have passed. If the post uses Temps de Flors as a seasonal draw, frame it as a recurring annual event in the second week of May and direct readers to girona.cat/turisme for current-year dates."
    recommendation: "Do not cite 2026 dates as forward guidance."
```

**Rationale.** The day card targets a reader who has 4–6 days in Barcelona and has one open day to allocate. The dossier makes the day-trip case precisely: a 38–40 minute AVANT from Sants, six core anchors that fill 7–7.5 hours without rushing (Cathedral, El Call + Museum of Jewish History, city walls walk, Arab Baths, Catalan lunch, Onyar riverfront), and last trains past 22:00. This card's thesis is anchored in the three no- or partial-duplication draws that specifically earn the trip from Barcelona rather than generic medieval atmosphere. The day card's anchor set draws from dossier §3 items 1–6 (day-trip core); it does not reach for the overnight-pivot anchors (Sant Pere de Galligants, Mercat del Lleó, Pujada de Sant Domènec) which belong to the weekend card. The sibling deeplink to Card 02 fires in the "Back to Barcelona" section per templates §8 sibling-linkage rule.

---

### Card 02: A Weekend in Girona from Barcelona

```yaml
card_id: girona_satellite-card-02
proposed_title: "A Weekend in Girona from Barcelona"
proposed_slug: weekend-in-girona-from-barcelona
post_type: satellite-weekend-card
sub_shape: null
thesis: "A traveler willing to stay overnight in Girona gets what the day trip cannot deliver: the Barri Vell before the day-trippers arrive, a Saturday at the Mercat del Lleó, the Romanesque cloister at Sant Pere de Galligants, a proper dinner on the Rambla de la Llibertat, and a city that runs meaningfully cheaper than the Barcelona bed they vacated."
reader_outcome: "The reader can plan a Girona overnight from Barcelona with a Day 1 / Day 2 itinerary in hand, accommodation tier and booking window confirmed, transport booked both ways, and a realistic sense of what the overnight unlocks beyond the day-trip core."
voice_anchor: "you're flying into Barcelona — here's why Girona earns a weekend"
gateway_thesis_seed: "you're flying into Barcelona — here's why Girona earns a weekend — the Romanesque cloister, the Saturday market, and morning El Call without a crowd are inaccessible to the day-tripper; the overnight costs less than a comparable Barcelona night"
dossier_sections_leaned_on: [0, 0.5, 1, 2, 3, 4, 6]
target_keywords_proposed:
  - "weekend in girona from barcelona"
  - "girona overnight trip"
  - "girona weekend guide"
length_floor_proposed: 1800
opportunity_estimate: null
commercial_relevance_notes: "The 'weekend in {satellite} from {hub}' pattern has moderate search volume for established day-trip routes. Girona's overnight content is less saturated than its day-trip content — guides to the weekend stay are fewer and shallower than the dominant day-trip coverage. Specific differentiation angles (Mercat del Lleó vs. La Boqueria, cycling culture, Temps de Flors weekend planning) give this card a plausible SEO gap."
dependencies: []
dossier_dependency: null
sibling_card_id: girona_satellite-card-01
direction_status: reviewer_approved
flagged_issues:
  - severity: warning
    description: "Accommodation pricing (€90–€180 mid-range/night; €70–€110 in Jan–Feb) is from dossier §5, no explicit source date or aggregator cited for the specific figures. These should be presented as approximate reference ranges, not firm quotes."
    recommendation: "Apply honest-pricing framing to accommodation figures; include approximate date context and a direction to verify current rates."
  - severity: warning
    description: "El Call and Cathedral partial hub-uniqueness verdicts apply equally to the weekend card. The post must include the same explicit comparison language as Card 01."
    recommendation: "Brief-builder should not assume Card 01 handles this — each card must stand independently with the comparison made explicit in its own body."
  - severity: info
    description: "Cycling culture as a weekend anchor: dossier §1 and §7 surface Girona's professional cycling base (100+ resident pro cyclists, multiple ProTour teams) as an undercovered angle. Dossier §10 raises the question of whether the BCN satellite weekend audience includes cycling-aware travelers at sufficient density to justify a dedicated anchor. This is an editorial judgment call."
    recommendation: "Reviewer should decide before commissioning whether the cycling-culture angle earns a named anchor (e.g., a specific cycling café near Plaça de la Independència) or appears only as color in the Day 2 morning section."
  - severity: info
    description: "Temps de Flors is the clearest event-driven reason to time a weekend stay. The 2026 dates are past; framing must be evergreen (annual, second week of May) with a direction to check current-year dates."
    recommendation: "Brief-builder should include Temps de Flors as a seasonal window note in practical-notes or a FAQ, not as a dated 2026 anchor."
  - severity: info
    description: "GoT framing risk applies equally to this card. The overnight reader has more time and more anchors available — leading with GoT would be an even larger opportunity cost here than in the day card."
    recommendation: "Same constraint as Card 01: mention once, never lead a section with it."
  - severity: info
    description: "Girona bi-millennium 2025 milestone: some sources reference special 2025 programming. This is historical context post-2025, not current-year news — do not frame as a present-day draw."
    recommendation: "Brief-builder should treat the bi-millennium as background context only if it appears at all."
```

**Rationale.** The weekend card claims a genuinely distinct reader from Card 01: someone for whom Girona is the deliberate overnight destination rather than a single-day allocation from a Barcelona base. The overnight unlocks three anchors that are unavailable to the day-tripper — Sant Pere de Galligants (best as a morning museum visit without time pressure), the Mercat del Lleó on a Saturday morning (open until 14:00), and the evening character of the Rambla de la Llibertat after the day-trip crowds leave. The Day 1 / Day 2 structure draws from dossier §3 items 1–9 across both frames, with Day 1 covering the Cathedral, El Call, Arab Baths, and Onyar riverfront (the day-card core absorbed into the first day), and Day 2 opening with the Mercat del Lleó and closing with Sant Pere de Galligants and the Pujada de Sant Domènec. The price-differential argument (Girona meaningfully cheaper than Barcelona across accommodation and meals) gives the weekend card a practical reader benefit the day card cannot make. The sibling deeplink to Card 01 fires in "Back to Barcelona" per the templates §8 sibling-linkage rule.

---

## Satellite day↔weekend distinctness check

**Result: PASS.**

Day card (Card 01) reader: time-constrained traveler on a Barcelona-anchored trip with one open day; Girona is an interlude, not the trip's centerpiece; returns to Barcelona the same evening.

Weekend card (Card 02) reader: traveler for whom Girona is the overnight centerpiece; willing to stay one night; seeking the slower morning rhythms, the Saturday market, and the Romanesque cloister that the day-trip pace cannot reach; motivated partly by the cost differential versus Barcelona.

The two cards' theses, reader outcomes, and anchor sets are substantively distinct. The day card's anchor set (Cathedral, El Call, city walls, Arab Baths, lunch, Onyar riverfront) is absorbed into Card 02's Day 1, but the weekend card's specific claims (evening Rambla, Mercat del Lleó, Sant Pere de Galligants, cost-differential argument, overnight pacing) are not available to Card 01's reader. Not interchangeable. Sibling pairing justified.

