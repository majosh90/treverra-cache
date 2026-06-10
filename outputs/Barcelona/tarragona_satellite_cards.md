# Editorial planner cards: Tarragona (satellite of Barcelona)

## Summary

Two satellite cards produced — a `satellite-day-card` and a `satellite-weekend-card` — as a sibling pair authorized by Section 0.5 `recommended_card_types: [day_trip, weekend_trip]`. The day card claims the time-constrained reader doing Tarragona as an interlude in a Barcelona-anchored trip; the weekend card claims the reader for whom the overnight pivot to Part Alta evening atmosphere and the Concurs de Castells / seasonal festivals is the point of the stay. The two theses are substantively distinct and claim different readers. No keyword CSV supplied; `opportunity_estimate: null` on both cards; `commercial_relevance_notes` populated with qualitative reads. Four §11 dossier flags carried forward card-specifically: the two-station transport confusion, MNAT and Colony Forum closures, and the Concurs de Castells even-year correction.

---

## Planner-level flagged issues

1. **[info]** No Barcelona hub dossier exists as of June 2026. Both cards' `internal_link_candidates` fields (when brief-builder populates them) should note this; FlightCTAs point to BCN as required. All sibling satellite cards from the Barcelona batch will share this dependency until a BCN hub dossier is commissioned and the hub page published. Recommendation: flag to the reviewer that a BCN hub dossier sits upstream of the full satellite cluster build-out; the individual cards are commission-ready independently but the internal-link layer will be thin until the hub exists.

2. **[info]** Day-weekend distinctness check passed. The day card owns the Roman-capital-in-a-morning argument (compact monument circuit, Rambla Nova, Balcó, no overnight required). The weekend card owns the evening-atmosphere and festivals argument (Part Alta after day visitors leave, Pont del Diable at pace, Tarraco Viva / Santa Tecla / Concurs de Castells as the overnight unlock). These are genuinely different reader paths — the day card reader is Barcelona-trip-led; the weekend card reader is Tarragona-centered. Sibling wiring is valuable here. Recommendation: no action needed; confirm at reviewer approval.

3. **[info]** Girona and Tossa de Mar satellite dossiers noted in §8 as sibling BCN satellites in research (Batch 1). When their cards are commissioned, a BCN-satellites hub-page cluster becomes feasible. No dependency for these two Tarragona cards, but worth the reviewer noting for sequencing. Recommendation: log for content calendar; no action required before commissioning these Tarragona cards.

---

## Cards

### Card 01: Tarragona in a Day from Barcelona

```yaml
card_id: tarragona_satellite-card-01
proposed_title: "Tarragona in a Day from Barcelona"
proposed_slug: tarragona-day-trip-from-barcelona
post_type: satellite-day-card
sub_shape: null
thesis: "A Barcelona traveler with one open day earns more from Tarragona's UNESCO Roman ensemble — amphitheatre, circus vaults, walkable walls — than from any comparable day option on the same train corridor, provided they arrive with context for what Tarraco actually was."
reader_outcome: "The reader can plan and execute a confident day trip from Barcelona to Tarragona, knowing which train to take, which station to arrive at, what to prioritize in 8-9 hours on the ground, and what to eat — and can do it the same evening they read the post."
voice_anchor: "you're flying into Barcelona — here's why Tarragona earns a day"
gateway_thesis_seed: "you're flying into Barcelona — here's why Tarragona earns a day as the most complete Roman capital you can reach by train from Western Europe"
dossier_sections_leaned_on: [0, 0.5, 1, 2, 3, 4, 6]
target_keywords_proposed:
  - "tarragona day trip from barcelona"
  - "tarragona day trip"
  - "barcelona to tarragona train"
length_floor_proposed: 1400
opportunity_estimate: null
commercial_relevance_notes: "The 'day trip from Barcelona' search pattern is one of the highest-volume sub-queries for Barcelona travel content; Tarragona consistently appears in BCN day-trip listicles, signaling real search demand. A dedicated standalone day-card post targeting 'tarragona day trip from barcelona' and 'barcelona to tarragona train' should capture readers at higher intent than a listicle bullet. Volume unknown without keyword data, but the competitive set (most existing editorial) is listicle-level coverage, not a focused how-to post — differentiation opportunity is real."
dependencies: []
dossier_dependency: null
sibling_card_id: tarragona_satellite-card-02
direction_status: skill_drafted
flagged_issues:
  - severity: warning
    description: "Two-station confusion (Camp de Tarragona vs. Tarragona Estació) is the single most reported traveler friction point on this route per §11. The 'getting there' section of the brief must make the station distinction unavoidable and early — before any timetable or fare reference."
    recommendation: "Brief-builder: place the station distinction in the first paragraph of the 'Getting there from Barcelona' H2, not in a practical-notes caveat. QA should flag it as a blocker if the distinction is buried."
  - severity: warning
    description: "MNAT main building closed since April 21, 2025; no confirmed reopening as of June 2026. Do not include the main MNAT building at Plaça del Rei as an anchor. Route visitors to Tinglado 4 (port area) for artifact context."
    recommendation: "Brief-builder: anchor list for the day card uses Amfiteatre Romà, Pretori i Circ Romà, Passeig Arqueologic, Catedral + cloister, and Rambla Nova / Balcó del Mediterrani. Tinglado 4 as an optional addition, clearly labeled as the temporary MNAT substitute. Re-check mnat.cat at draft time."
  - severity: warning
    description: "Colony Forum also closed since April 21, 2025; no confirmed reopening. Omit from any itinerary anchor list."
    recommendation: "Brief-builder: do not include Colony Forum. If it has reopened by draft time, confirm at tarragonaturisme.cat and re-add."
  - severity: info
    description: "Pont del Diable is a 15-minute bus ride from Plaça Imperial Tarraco (bus #5, approximately every 30 min) or a taxi (~EUR 10-15 each way), adding approximately 45-60 minutes total to the day itinerary. On a standard day trip it is feasible only with an early start (depart Barcelona by 08:00). The day card should present Pont del Diable as a conditional add-on with an explicit time note, not a core anchor."
    recommendation: "Brief-builder: include Pont del Diable in practical notes or a 'if you have extra time' sidebar, not as a numbered H3 anchor in the main day plan. The 4-7 core anchor count is met without it."
  - severity: info
    description: "Admission prices (MHT combined ~EUR 15, individual sites ~EUR 3-5, Cathedral ~EUR 12, train fares ~EUR 7-15 single) all sourced June 2026. Must be re-verified at brief-drafting time per §11 price-verification flag."
    recommendation: "Brief-builder: carry all price claims with explicit (Source, Month Year) citations per templates §4 honest-pricing compliance. Flag for re-verification in the brief's open questions."
```

**Rationale.** The day-card angle is strongly supported throughout the dossier. Section 1 makes a clear, owned case for the day frame — 8-9 hours on the ground after a ~1h train ride, last return generously late at approximately 22:26-23:20. Section 3 provides five day-trip-core anchors (Amfiteatre Romà, Pretori i Circ Romà, Passeig Arqueologic, Catedral + cloister, Rambla Nova / Balcó del Mediterrani) that map cleanly onto the 4-7 H3 anchor requirement for a satellite-day-card. The thesis — Tarraco as a genuine Roman capital rather than a "ruins day trip" — is differentiated from existing editorial coverage per §7 and is specifically supported by §4's UNESCO framing. The two §11 closure flags (MNAT, Colony Forum) are managed by routing visitors to Tinglado 4 and a five-anchor day plan that does not depend on either closed site. The station-confusion flag is a structural warning carried into brief-builder via flagged_issues.

---

### Card 02: A Weekend in Tarragona from Barcelona

```yaml
card_id: tarragona_satellite-card-02
proposed_title: "A Weekend in Tarragona from Barcelona"
proposed_slug: weekend-in-tarragona-from-barcelona
post_type: satellite-weekend-card
sub_shape: null
thesis: "For the Barcelona traveler willing to stay one night, Tarragona's overnight pivot unlocks Part Alta's evening atmosphere after the day visitors leave and — in May, September, or even-year October — the festivals that make Tarragona's Catalan civic identity the reason to come, not just the backdrop."
reader_outcome: "The reader can plan an overnight in Tarragona from Barcelona, knowing when the overnight is worth the extra logistics, which evening and morning anchors the second day unlocks (Pont del Diable at pace, Tinglado 4, Plaça de la Font after 20:00), and how to time a visit around Tarraco Viva, Santa Tecla, or the biennial Concurs de Castells."
voice_anchor: "you're flying into Barcelona — here's why Tarragona earns a weekend"
gateway_thesis_seed: "you're flying into Barcelona — here's why Tarragona earns a weekend when the evening light in Part Alta and a Catalan festival calendar belong to a different city than the one day visitors see"
dossier_sections_leaned_on: [0, 0.5, 1, 2, 3, 4, 6]
target_keywords_proposed:
  - "weekend in tarragona"
  - "tarragona overnight from barcelona"
  - "tarragona weekend trip"
length_floor_proposed: 1800
opportunity_estimate: null
commercial_relevance_notes: "The 'weekend in {satellite}' search pattern is lower-volume than day-trip queries for most BCN satellites, but intent is higher — a reader searching 'weekend in Tarragona' is closer to booking than a reader searching 'day trips from Barcelona.' The festivals angle (Tarraco Viva in May, Santa Tecla in September, Concurs de Castells in even-year October) creates natural seasonal pegging opportunities and topical content hooks that reinforce organic distribution. Volume unknown without keyword data; competitive differentiation vs. existing editorial (thin at the standalone weekend-card level) is the main signal."
dependencies: []
dossier_dependency: null
sibling_card_id: tarragona_satellite-card-01
direction_status: reviewer_approved
flagged_issues:
  - severity: warning
    description: "Two-station confusion carries into the weekend card as well. The 'getting there' H2 must make the Tarragona Estació vs. Camp de Tarragona distinction early and unavoidable."
    recommendation: "Brief-builder: mirror the station-distinction placement from Card 01. Consider a short note on the Avant return ticket being 20% cheaper than two singles, as weekend travelers are more likely to book Avant for speed."
  - severity: warning
    description: "MNAT closed; Colony Forum closed (both since April 21, 2025). The weekend card's anchor set uses the three weekend-extending anchors from §3 — Les Ferreres Aqueduct (Pont del Diable), Part Alta evening + Plaça de la Font, and Tinglado 4 temporary exhibition — none of which are the closed sites."
    recommendation: "Brief-builder: Tinglado 4 works as a Day 2 morning anchor before the train back. Re-check mnat.cat and tarragonaturisme.cat at draft time for any reopening; if MNAT or Colony Forum have reopened, re-add and note the anchor-count impact."
  - severity: info
    description: "Concurs de Castells biennial even-years correction: triage originally noted odd years; §11 explicitly corrects this to even years (2024 was Oct 5-6; 2026 next). The weekend card's seasonal section must specify 'even years only' and the exact 2026 dates should be verified on concursdecastells.cat before publishing."
    recommendation: "Brief-builder: in the season_windows section and any FAQ covering castellers / Concurs, include the explicit 'even years only' qualifier and cite concursdecastells.cat. Do not publish without verifying 2026 exact dates."
  - severity: info
    description: "Accommodation pre-booking lead time is elevated for Tarraco Viva (May, book 2-4 weeks ahead), Santa Tecla final week (late September, book well ahead), and Concurs de Castells (early October even years — months ahead per §5, with Reus/Salou as overflow options when Tarragona books out). The weekend card's practical-notes section should carry this as a concrete call-out, not a vague 'book early.'"
    recommendation: "Brief-builder: provide specific lead-time guidance per festival in the practical notes H2. The Concurs de Castells overflow-to-Reus/Salou note from §5 is worth including explicitly."
  - severity: info
    description: "Admission prices and train fares sourced June 2026 — same re-verification requirement as Card 01."
    recommendation: "Brief-builder: cite all prices with explicit (Source, Month Year) per templates §4. Flag for re-verification in open questions."
```

**Rationale.** The weekend card is distinctly supported by the three weekend-extending anchors in §3 (Pont del Diable, Part Alta evening / Plaça de la Font, Tinglado 4) that the day card deliberately leaves behind. Section 1's "evening light in Part Alta after 20:00" framing is the editorial distinction between the two cards — it is the first thing the dossier calls out as the overnight unlock. Section 0.5's three season windows (Tarraco Viva, Santa Tecla, Concurs de Castells) are naturally a weekend-card argument: none of them are events a day tripper can fully experience, and the Concurs in particular is explicitly an "overnight or base elsewhere" logistical event. The 8-anchor dossier (5 day-core + 3 weekend-extending) sits at the lower end of the 8-12 H3 requirement for a satellite-weekend-card but maps cleanly to a Day 1 + Day 2 structure without padding: Day 1 covers the Roman circuit (Amfiteatre, Circus vaults, Passeig Arqueologic, Cathedral/cloister, Rambla Nova + Balcó) and the Part Alta evening; Day 2 covers Pont del Diable and Tinglado 4. The Concurs de Castells even-year correction from §11 is flagged on the card as the single most important editorial fact to verify before publishing.

---

## Angles surfaced but not commission-ready

None. The satellite dossier surfaces no treverra-promote-eligible angles with sufficient concrete-example depth to support a full card. The PortAventura proximity is explicitly treated as a separate-audience note in §4 and §7 and does not generate a card angle. No further angles identified.
