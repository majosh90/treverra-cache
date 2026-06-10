# Editorial planner cards: Tossa de Mar (satellite of Barcelona)

## Summary

Two satellite cards produced: a `satellite-day-card` and a `satellite-weekend-card` (sibling pair, both authorized by `recommended_card_types: [day_trip, weekend_trip]`). Both cards are anchored in the Vila Vella as the primary editorial draw — not the beach — per the dossier's §7 honest-caveats direction, which establishes that the beach partially duplicates Barcelona's coastal offer while the fortified medieval town does not. Key planner-level flags: November–March seasonal closures and bus-only transport are load-bearing practical facts for both cards (must hit practical notes and FAQ in each brief); the Barcelona hub dossier does not yet exist, affecting internal linking. Day↔weekend distinctness check passes — the day card serves the time-constrained traveler executing a historical-monument excursion; the weekend card serves the reader for whom the overnight pivot (evening old town, Camí de Ronda morning) is the centerpiece of a different kind of trip.

---

## Planner-level flagged issues

1. **[warning]** Both cards share a seasonality constraint that is load-bearing for both briefs: November–March sees widespread hotel and restaurant closures and significantly reduced bus frequency (Moventis/SARFA drops to a few services per day). This is not an edge-case caveat — it is the structural reality of a seasonal resort town. Both briefs must carry a seasonal-operating note in practical notes and in FAQ. A brief that omits or buries this warning would leave winter visitors in a difficult position. Recommendation: confirm at commission time that brief-builder includes the Nov–Mar closed-season caveat prominently in both briefs' practical notes section and at least one FAQ each.

2. **[info]** No Barcelona hub dossier exists yet (dossier §8 confirms). Both cards will need an `internal_link_candidates` note pointing to a planned Barcelona hub article; the brief should set `sibling_status: planned` for that link (no broken href). Recommendation: flag at commission time so brief-builder does not suppress or omit the planned internal link — it should appear as a graded `info` unresolved deeplink, not be dropped silently.

3. **[info]** Both cards share the bus-only transport reality: there is no direct rail to Tossa de Mar. The nearest rail point is Blanes, and the Blanes–Tossa leg requires the L69 bus connection (earlier last return, ~18:55 standard schedule, vs. the direct bus's late-evening summer return). This framing — "no direct train; direct bus is the recommended route" — must appear in both briefs' transport section and be stated plainly, not buried. The day card is additionally constrained by the last-return timing for the direct Moventis bus (summer: late evening; winter: earlier — verify moventis.es before publishing). Recommendation: ensure both briefs specify the bus-only reality and note the seasonal last-return variance as a verify-at-publishing item.

---

## Cards

### Card 01: Tossa de Mar in a Day from Barcelona

```yaml
card_id: tossa-de-mar_satellite-card-01
proposed_title: "Tossa de Mar in a Day from Barcelona"
proposed_slug: tossa-de-mar-day-trip-barcelona
post_type: satellite-day-card
sub_shape: null
thesis: "The Vila Vella is the only intact fortified medieval town on the entire Catalan coast; a Barcelona traveler with one open day reaches a genuinely unique historical monument — not merely another beach — on the direct Moventis bus in under two hours."
reader_outcome: "The reader can plan a day trip to Tossa de Mar from Barcelona on the direct bus, knowing the right sequence (Vila Vella, Museu Municipal, beach, lunch, Ava Gardner terrace) and what the day frame realistically delivers and misses."
voice_anchor: "you're flying into Barcelona — here's why Tossa de Mar earns a day"
gateway_thesis_seed: "you're flying into Barcelona — here's why Tossa de Mar earns a day for its 13th-century fortified old town and the only Chagall in any public Costa Brava museum"
dossier_sections_leaned_on: [0, 0.5, 1, 2, 3, 4, 6]
target_keywords_proposed:
  - "tossa de mar day trip from barcelona"
  - "tossa de mar day trip"
  - "day trip barcelona costa brava"
length_floor_proposed: 1400
opportunity_estimate: null
commercial_relevance_notes: "The 'day trip from Barcelona' pattern is a high-traffic search archetype; Tossa de Mar is an established destination in the pattern. Exact volume unknown without keyword data, but the term 'tossa de mar day trip from barcelona' is the natural primary query for this card's audience. The Vila Vella angle is underrepresented relative to beach-dominant coverage — a Treverra post that leads with the fortification stands out in the SERP cluster."
dependencies: []
dossier_dependency: null
sibling_card_id: tossa-de-mar_satellite-card-02
direction_status: skill_drafted
flagged_issues:
  - severity: warning
    description: "Bus-only transport with seasonal last-return constraint. No direct train serves Tossa de Mar; the direct Moventis/SARFA bus from Barcelona Estació del Nord is the recommended route (no transfers, ~1h 40m). The last return in summer runs late enough for dinner in the old town (multiple sources cite 20:00–22:00+ from Tossa); in winter the window shrinks and frequency drops significantly. The exact current last-return time must be verified on moventis.es at brief-building and editing time — it is the single most operationally important fact for this card."
    recommendation: "Brief-builder should include a 'verify last return on moventis.es before your visit date' note in practical notes; QA should flag any specific last-return time not accompanied by a verify-at-publishing caveat and date citation."
  - severity: warning
    description: "November–March seasonal closures. Most hotels and many restaurants in Tossa close from approximately November through March/April. This is the structural reality of a seasonal resort town, not an edge case. A day-trip post must warn readers that November–March logistics are unreliable without advance verification of specific open businesses."
    recommendation: "Ensure the brief includes a seasonal-operating note in practical notes and at least one FAQ addressing winter viability (dossier §6 Q4 'Is Tossa de Mar worth visiting in winter?' is the natural FAQ seed)."
  - severity: info
    description: "Lloret de Mar adjacency — reader perception management. Some readers will group Tossa with Lloret de Mar's mass-market reputation based on geographic proximity (~5 km). The dossier §7 and §11 both flag this. One clear sentence distinguishing the two (character, visitor composition, resort scale) defuses the lumping without belaboring it."
    recommendation: "Brief-builder should include one sentence in the 'Why Tossa de Mar' section distinguishing Tossa from Lloret; do not over-explain or make Lloret the focal point."
  - severity: info
    description: "Price-verification flag. Bus fares (~€14–€17 one-way, ~€28–€34 round-trip), Museu Municipal entry fee, and restaurant price estimates are all June 2026 data from aggregators and guidebooks. These figures must be verified against current operator pages at brief-building and editing time."
    recommendation: "All price claims in the brief should carry a (source, month year) inline citation and a 'verify before publishing' note per templates §4 honest-pricing rules."
  - severity: info
    description: "No Barcelona hub dossier exists yet. The primary internal link from this post — to a Barcelona gateway article — will be a planned asset with no current slug. Brief-builder should note this as a planned internal link candidate, not suppress it."
    recommendation: "Set sibling_status as relevant for the Barcelona hub link; do not omit the planned link from internal_link_candidates."
```

**Rationale.** The day card makes the Vila Vella its singular editorial reason for the trip — dossier §7 establishes that the beach partially duplicates Barcelona's coastal offer, while the intact fortified medieval town (declared a National Historic-Artistic Monument in 1931, the only example on the Catalan coast) does not. Five anchors in day-flow order — Vila Vella ramparts and interior (Anchor A), Museu Municipal with the Chagall (B), Platja Gran for a mid-afternoon swim (C), Ava Gardner terrace for elevated views (F), and a suquet de peix lunch at a Vila Vella restaurant (I) — fill the day comfortably without overloading it. The card's distinctness from Card 02 rests on the reader served: the time-constrained traveler executing a historical-monument excursion who returns to Barcelona in the evening, not the reader for whom the overnight pivot is the point.

---

### Card 02: A Weekend in Tossa de Mar from Barcelona

```yaml
card_id: tossa-de-mar_satellite-card-02
proposed_title: "A Weekend in Tossa de Mar from Barcelona"
proposed_slug: weekend-tossa-de-mar-from-barcelona
post_type: satellite-weekend-card
sub_shape: null
thesis: "An overnight in Tossa de Mar empties the day-trippers and unlocks the old town in the evening and the Camí de Ronda coastal trail in the morning — experiences the day frame structurally cannot deliver, and the specific reason the weekend card earns its own recommendation."
reader_outcome: "The reader can plan a 2-day, 1-night Tossa trip from Barcelona knowing precisely what the overnight adds (evening Vila Vella atmosphere, morning Camí de Ronda, early kayak to uncrowded coves) and how to book in shoulder season when the experience is at its best."
voice_anchor: "you're flying into Barcelona — here's why Tossa de Mar earns a weekend"
gateway_thesis_seed: "you're flying into Barcelona — here's why Tossa de Mar earns a weekend when the day-trippers leave the old town and the Camí de Ronda opens the morning"
dossier_sections_leaned_on: [0, 0.5, 1, 2, 3, 4, 6]
target_keywords_proposed:
  - "tossa de mar weekend trip"
  - "tossa de mar overnight"
  - "weekend trip from barcelona costa brava"
length_floor_proposed: 1800
opportunity_estimate: null
commercial_relevance_notes: "The 'weekend from Barcelona' pattern has established search demand; Tossa de Mar appears in several 'weekend escapes from Barcelona' editorial roundups. Exact volume unknown without keyword data. The overnight-specific angle — arguing for the qualitative difference an overnight makes — is relatively underrepresented in current coverage, which tends toward logistics-forward day-trip framing. Treverra's post, anchored in the evening-empties-of-day-trippers argument, occupies a distinct editorial position in the SERP cluster."
dependencies: []
dossier_dependency: null
sibling_card_id: tossa-de-mar_satellite-card-01
direction_status: reviewer_approved
flagged_issues:
  - severity: warning
    description: "November–March accommodation closures are especially load-bearing for the weekend card. The overnight recommendation requires functioning hotels and restaurants. Most hotels close from approximately November; many restaurants close October–November and reopen April/Easter. An overnight visitor who arrives in this window and finds the recommended Hotel Diana or Hotel Cap d'Or closed is in a genuinely bad position. The shoulder-season framing (May–June, September–October) should be the recommended window, not a footnote."
    recommendation: "Brief-builder should make shoulder season the primary recommendation window for the overnight, with July–August noted as viable-but-crowded and November–March flagged clearly as not recommended without advance verification of specific open accommodation and dining."
  - severity: warning
    description: "Winter bus frequency affects the weekend card's return logistics. The direct Moventis/SARFA bus drops to a few services per day in winter; even for a 2-day visit, the Sunday return window becomes constrained. Shoulder-season framing mitigates this (adequate frequency May–October), but the brief should include the seasonal transport note."
    recommendation: "Include a transport-season note in practical notes; link the accommodation and transport seasonal closures in a single consolidated practical-notes warning rather than scattering them across the brief."
  - severity: info
    description: "Anchor count check: 10 anchors across Day 1 (A Vila Vella, B Museu Municipal, C Platja Gran, E Roman Villa, J Far de Tossa, K Evening in old town) and Day 2 (G Camí de Ronda north, D Platja de Mar Menuda, L kayak/paddleboard, I suquet de peix lunch) — within the 8–12 H3 anchor target per templates §1 Type 5. Day 1 carries 6 anchors (upper end; brief-builder should pace them against the 30–40 word per-H2 answer-block requirement); Day 2 carries 4 (lower end; each needs enough body development to reach the length floor)."
    recommendation: "Brief-builder should ensure Day 1 anchor paragraphs are developed to full 2–3-paragraph depth rather than bullet-length; Day 2 anchors (especially the Camí de Ronda section and kayak activity) carry the body weight of the second day and should not be compressed."
  - severity: info
    description: "Hotel price-verification required at brief stage. The brief will seed the 'Where to stay' section. Hotel Diana and Hotel Cap d'Or are the dossier-cited options; specific pricing (peak vs. shoulder) was not captured at dossier-research time (§10 open question 3). Brief-builder should pull current prices at commission time."
    recommendation: "Treat hotel pricing as a verify-at-commission item; do not carry forward dossier-level qualitative notes as price figures in the brief."
  - severity: info
    description: "Price-verification flag applies to all fares and restaurant estimates (same as Card 01). June 2026 data from aggregators; must be verified with inline citation and date per templates §4."
    recommendation: "All price claims carry (source, month year) citation and a 'verify before publishing' note."
  - severity: info
    description: "No Barcelona hub dossier exists yet. Same planned-internal-link note as Card 01 applies."
    recommendation: "Note Barcelona hub as planned internal link candidate in brief; do not suppress."
```

**Rationale.** The weekend card's editorial case is structural, not additive: it does not argue that the day card is inadequate, but that the overnight accesses a categorically different version of the same town — the evening atmosphere in a 13th-century fortified settlement after the day-trippers have gone, and the morning access to the Camí de Ronda (Anchor G, northern section toward Cala Bona) and the coastal kayak coves (Anchor L) before the beach crowds arrive. Ten anchors across two days fit the 8–12 H3 range. The card's distinctness from Card 01 is confirmed by the day↔weekend distinctness check: Day serves the time-constrained excursion reader; Weekend serves the overnight-pivot reader for whom the Camí de Ronda morning and the evening Vila Vella are the reason to stay. The sibling deeplink from the brief's "Back to Barcelona" section will point to Card 01's brief when commissioned.

---

## Angles surfaced but not commission-ready

None. No treverra-promote-eligible angles were identified in this satellite dossier that meet the Step 2 dossier-support bar for the concrete-example layer. The dossier's §2 transport section briefly mentions the Rodalies/SARFA combined ticket as a budget route and notes the TAP-equivalent practicality of the BCN gateway, but neither rises to a paragraph-depth treatment that would support a definitional treverra-promote card. If a future research cycle expands the BCN gateway story into a full hub dossier, the "cheapest ways to reach the Costa Brava from BCN on a stopover" angle becomes commission-eligible from that dossier.
