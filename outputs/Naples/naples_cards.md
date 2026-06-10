# Editorial planner cards: Naples

## Summary

7 cards produced from the Naples dossier: 2 itineraries (3-day and 5-day Campania arc), 3 single-destination listicles (Top-10 stopover, inverted reasons-listicle, day trips), 1 multi-destination listicle stub, and 1 comparative treverra-promote (Naples vs. Rome). Normal range, no count flags. The editorial spine of the whole set is dossier flag 3 / §7: **Naples is NOT cheaper to fly into than Rome — the gateway case is routing logic plus the new (2019–2024) US direct-flight landscape, with open-jaw (in NAP, out FCO) as the structural move.** Every card must concede the fare inversion rather than hide it; the set collectively covers arrival logic, regional depth, the Rome comparison, and the direct-flight angle.

## Planner-level flagged issues

1. **[warning]** Pricing inversion is binding set-wide: the search_cache shows FCO materially cheaper than NAP from US hubs (min $194/median $339 vs. min $528/median $613 one-way). No card may claim or imply Naples is the cheaper entry; gateway thesis = routing position + direct-flight availability, with the fare concession explicit (§7 outranks §1). Recommendation: brief-builder encodes this constraint verbatim in every commissioned brief.
2. **[warning]** Cards 04 (reasons-listicle) and 07 (Naples-vs-Rome comparative promote) argue adjacent theses. Recommendation: divide labor before commissioning both — Card 04 owns the positional case with the fare concession in the hook (the Brussels 5-reasons inverted-premise pattern); Card 07 owns the symmetric decision framework that can honestly send Rome-anchored readers to Rome. If the division won't hold at brief time, collapse to one.
3. **[info]** Theme overlap, Cards 01 and 03: the 3-day itinerary and the Top-10-on-a-3-day-stopover listicle draw on largely the same §3 anchors. Editorial difference: 01 is a sequenced day-by-day plan ending on the onward leg; 03 is a ranked menu for readers who plan loosely. Reviewer decides whether both ship.
4. **[info]** Dependency cluster: a Rome dossier fully unlocks Card 07, sharpens the open-jaw exit in Cards 01/02, and is named in dossier §8 as the most-needed sibling. First dossier in the Italy cluster — internal links are planned-only across all cards.
5. **[info]** Strategic concept-dossier opportunity: Card 06 (multi-dest stub) and both appendix angles share the US-direct-flights-to-secondary-cities theme. A single cross-destination mini-dossier (route launches 2019–2025 + cache fare rows) would unlock Card 06 and appendix angle 1 together, and feed appendix angle 2's open-jaw math.

## Cards

### Card 01: 3 Days in Naples: The Southern Italy Gateway Itinerary

```yaml
card_id: naples-card-01
proposed_title: "3 Days in Naples: The Southern Italy Gateway Itinerary"
proposed_slug: 3-days-in-naples-gateway-itinerary
post_type: gateway-primer-itinerary
sub_shape: null
thesis: "For a trip anchored on Pompeii, Campania, or the Amalfi Coast, flying into Naples puts you at the trip's center of gravity on day one — the half-day backtrack from Rome is the cost the obvious routing hides."
reader_outcome: "The reader can plan the Naples arrival leg of a Southern Italy trip the same evening — flights, Alibus transfer, three sequenced days, the Pompeii-or-Herculaneum call, and the onward exit."
voice_anchor: "Name the real risks once and move on — no defensive safety register; honest that Rome is cheaper to fly into (§7 tone coda)."
gateway_thesis_seed: "Naples is where a Southern Italy trip actually starts: fly into NAP and Pompeii is 35 minutes away the morning you wake up — you just have to know Rome will beat it on fare."
dossier_sections_leaned_on: [0, 1, 2, 3, 4, 6]
target_keywords_proposed:
  - "3 days in naples"
  - "naples itinerary"
  - "naples or rome southern italy"
length_floor_proposed: 1800
opportunity_estimate: null
commercial_relevance_notes: "The 3-day-{city} pattern is Treverra's highest-confidence search archetype; Naples adds the Pompeii/Amalfi query gravity. Specific volume unknown without keyword data."
dependencies: []
dossier_dependency: null
sibling_card_id: null
direction_status: skill_drafted
flagged_issues:
  - severity: warning
    description: "Dossier §11 flag 4: MANN and Castel dell'Ovo hours/prices are thin-sourced (Lonely Planet-tier, not official sites)."
    recommendation: "Drafter verifies against official museum sites before publish; brief carries the warning forward."
  - severity: info
    description: "Onward leg is rail (Frecciarossa to Rome) or the dossier's open-jaw exit — flight_cta_onward likely null, single entry CTA to NAP."
    recommendation: "Brief-builder confirms CTA structure per templates §10."
```

**Rationale (canonical itinerary card).** The dossier's strongest material is exactly itinerary-shaped: §3's 11 anchors split cleanly into three days (historic center / MANN+Pompeii-or-Herculaneum / waterfront+Vomero or Sanità), §2 carries the onward menu, §5 the gateway-buffer logistics. The routing-logic thesis is the honest version of the gateway story and is fully §1/§7-aligned.

### Card 02: 5 Days in Naples: The Full Campania Arc

```yaml
card_id: naples-card-02
proposed_title: "5 Days in Naples: The Full Campania Arc"
proposed_slug: 5-days-naples-campania-arc
post_type: gateway-primer-itinerary
sub_shape: null
thesis: "With five days, Naples stops being a stopover and becomes the base of a complete Campania arc — Pompeii AND Herculaneum without rushing, a properly-planned coast day, and a high-speed exit through Rome that turns the fare inversion into an open-jaw advantage."
reader_outcome: "The reader can structure a 5-day Campania-anchored trip — city days, both ruins, the coast done right (shoulder-season-aware), and the open-jaw booking mechanics for the Rome exit."
voice_anchor: "Amalfi overtourism lands as information, not apology; honest about what five days can and cannot hold (§7)."
gateway_thesis_seed: "The 3-day version of Naples proves the routing logic; five days is where it pays off — both ruins, the coast on your terms, and you still fly home from Rome's cheaper outbound."
dossier_sections_leaned_on: [0, 1, 2, 3, 4, 5, 6]
target_keywords_proposed:
  - "5 days in naples"
  - "naples and amalfi coast itinerary"
  - "campania itinerary"
length_floor_proposed: 1800
opportunity_estimate: null
commercial_relevance_notes: "Naples+Amalfi multi-day queries are a high-demand cluster; the honest overtourism framing differentiates against saturated coverage. Qualitative read only."
dependencies: []
dossier_dependency: null
sibling_card_id: null
direction_status: reviewer_approved
flagged_issues:
  - severity: warning
    description: "Days 4–5 lean on §2/§5 transport-and-logistics material (Salerno-ferry coast access, buffer rules) more than on §3 anchors — the coast day has no dossier anchor items of its own."
    recommendation: "Brief-builder scopes the coast day from §2/§5/§7 honestly (one or two towns, not the three-town tour §7 flags as overhyped); if more coast depth is wanted, expand the dossier or commission an Amalfi satellite dossier first."
  - severity: info
    description: "Thesis distinctness vs. Card 01 is held by frame: 01 owns arrival logic inside the Portugal-style 3-day frame; 02 owns the region and the open-jaw payoff."
    recommendation: "Reviewer confirms both earn commissioning; if not, 01 is the keeper."
```

**Rationale.** The dossier explicitly frames the trip shape as "2–3 nights city + day trips + coast + onward" (§1), which a 3-day frame can only gesture at. The 5-day card owns the Pompeii-AND-Herculaneum call (§7 says pick one per day, never both in one), the coast-with-buffer logistics (§5), and the open-jaw exit — the three things short-trip coverage of Naples reliably botches.

### Card 03: 10 Things to Do in Naples on a 3-Day Stopover

```yaml
card_id: naples-card-03
proposed_title: "10 Things to Do in Naples on a 3-Day Stopover"
proposed_slug: 10-things-naples-3-day-stopover
post_type: gateway-primer-listicle
sub_shape: single-destination
thesis: "Naples rewards travelers who treat it as a destination rather than a transit point to the coast — ten specific places and plates that argue the city's own depth, from the Veiled Christ to the three tiers of pizza."
reader_outcome: "The reader can build a personal shortlist for a 2–3 day Naples stay with real practical info (prices, hours, transit) per item, and knows the Herculaneum-over-Pompeii call."
voice_anchor: "Specific beats general — named pizzerias and named neighborhoods, no generic superlatives; anti-'just-a-base' framing (§7)."
gateway_thesis_seed: "Most travelers route around Naples or sprint through it to a ferry — here's what the city itself holds when you give your Southern Italy trip its first three days."
dossier_sections_leaned_on: [0, 1, 3, 4, 6]
target_keywords_proposed:
  - "things to do in naples italy"
  - "naples italy 3 days"
length_floor_proposed: 1400
opportunity_estimate: null
commercial_relevance_notes: "'Things to do in Naples' is a head-term archetype with heavy competition; Treverra's angle (stopover frame + honest tiering) is the differentiator. Qualitative read only."
dependencies: []
dossier_dependency: null
sibling_card_id: null
direction_status: reviewer_approved
flagged_issues:
  - severity: info
    description: "§3 has 11 anchors for N=10 — one drop needed; Piazza del Plebiscito/Castel dell'Ovo is the weakest standalone item or merges naturally into one waterfront entry."
    recommendation: "Brief-builder makes the drop/merge call explicit so item count equals the title number exactly."
  - severity: warning
    description: "Inherits dossier §11 flag 4 (thin-sourced hours/prices on MANN, Castel dell'Ovo)."
    recommendation: "Verify against official sources at draft time."
```

**Rationale.** §3's anchor set was researched at listicle density (11 items with prices, hours, transit, and named sources), so this card is nearly free to brief. The overlap with Card 01 is surfaced at planner level (flag 3); the listicle serves the loose-planner reader the itinerary doesn't.

### Card 04: 5 Reasons to Fly Into Naples Instead of Rome

```yaml
card_id: naples-card-04
proposed_title: "5 Reasons to Fly Into Naples Instead of Rome"
proposed_slug: 5-reasons-fly-into-naples-not-rome
post_type: gateway-primer-listicle
sub_shape: single-destination
thesis: "Rome wins the fare search — and for a Southern Italy trip, Naples still wins the routing: position, new direct US flights, day-one access to Pompeii, a high-speed exit that captures Rome's cheap outbound anyway, and a rail-and-ferry hub for the push south."
reader_outcome: "The reader can decide whether their specific trip shape justifies the NAP fare premium, and knows the open-jaw structure that captures both airports' strengths."
voice_anchor: "Inverted premise, owned not hedged: concede the fare loss in the hook, then argue position (the Brussels 5-reasons pattern)."
gateway_thesis_seed: "Flying into Naples usually costs more than flying into Rome — and for a trip built around Pompeii, Campania, or the coast, it's still the sharper move."
dossier_sections_leaned_on: [0, 1, 2, 4, 7]
target_keywords_proposed:
  - "fly into naples or rome"
  - "naples vs rome airport"
length_floor_proposed: 1400
opportunity_estimate: null
commercial_relevance_notes: "Decision-stage query with direct booking intent — strategically the most Treverra-shaped card in the set despite likely lower volume than the head terms."
dependencies: []
dossier_dependency: null
sibling_card_id: null
direction_status: skill_drafted
flagged_issues:
  - severity: warning
    description: "Inverted premise is publish-blocking in spirit: the fare concession must appear in the first 150 words and no reason may be fare-based (planner flag 1)."
    recommendation: "Brief encodes the concession-in-hook requirement explicitly, mirroring the Brussels 5-reasons brief."
  - severity: info
    description: "Adjacent thesis to Card 07 — see planner flag 2 for the labor division."
    recommendation: "Commission per the division or sequence 04 first."
```

**Rationale.** §1 establishes Rome as the specific alternative and §7 audits the framing hard — the two preconditions for the reasons-listicle shape. The inverted-premise variant already shipped successfully for Brussels, and Naples' version is stronger: the direct-flight expansion (43 weekly US flights) is concrete, dated, and under-covered.

### Card 05: 5 Best Day Trips From Naples

```yaml
card_id: naples-card-05
proposed_title: "5 Best Day Trips From Naples"
proposed_slug: 5-best-day-trips-from-naples
post_type: gateway-primer-listicle
sub_shape: single-destination
thesis: "Naples is the best-positioned day-trip base in Southern Italy — two of the world's great ancient sites within 40 minutes, plus the coast and the islands — provided you respect the Circumvesuviana's quirks and the coast's seasonal crowds."
reader_outcome: "The reader can pick and logistically execute the right day trips for their dates — including the Pompeii-vs-Herculaneum call and the honest July–August coast warning."
voice_anchor: "Calibrated, not promotional: Herculaneum-over-Pompeii for most, the coast with eyes open (§7)."
gateway_thesis_seed: "The case for basing in Naples is what sits within an hour of it: Pompeii, Herculaneum, Sorrento, and the Amalfi Coast — each with a specific right way to do it."
dossier_sections_leaned_on: [0, 2, 3, 5, 7]
target_keywords_proposed:
  - "day trips from naples"
  - "naples to pompeii day trip"
length_floor_proposed: 1400
opportunity_estimate: null
commercial_relevance_notes: "Day-trips-from-{city} is a reliable mid-funnel archetype; the Pompeii/Herculaneum decision content is the differentiator against listicle boilerplate."
dependencies: []
dossier_dependency: null
sibling_card_id: null
direction_status: skill_drafted
flagged_issues:
  - severity: warning
    description: "Dossier solidly supports 4 day trips (Pompeii, Herculaneum, Sorrento, Amalfi-via-Salerno). A 5th (Procida) rests on a §7 caveat that its 'undiscovered' framing is ~4 years stale, with no §3 anchor of its own."
    recommendation: "Reviewer either commissions at N=4, or accepts Procida as item 5 written WITH the §7 calibration (island option, not undiscovered gem), or expands the dossier (Capri/Vesuvius research) before commissioning at N=5."
```

**Rationale.** §2 + §3 carry unusually deep day-trip logistics (Circumvesuviana fares and warnings, Campania Express, Salerno-ferry routing, per-site strategy), and §7's Herculaneum-over-Pompeii call is the kind of contrarian-but-sourced position the format needs. The N question is the only real gap — surfaced on the card.

### Card 06: 7 European Cities You Can Now Fly to Nonstop From the US

```yaml
card_id: naples-card-06
proposed_title: "7 European Cities You Can Now Fly to Nonstop From the US"
proposed_slug: 7-european-cities-nonstop-from-us
post_type: gateway-primer-listicle
sub_shape: multi-destination
thesis: "The 2019–2025 wave of new US nonstops to Europe's secondary cities quietly rewrote gateway math — you no longer have to route through Rome, Paris, or London to start a regional trip where it actually begins."
reader_outcome: "The reader learns which secondary European cities now have US nonstops, what that does to trip routing, and how to check current fares (cached-snapshot caveat applied)."
voice_anchor: "Informational gap-closing — most travelers don't know these routes exist (§7 underhyped)."
gateway_thesis_seed: "For decades, starting a European trip anywhere interesting meant connecting through a mega-hub — a wave of new nonstops to cities like Naples has been dismantling that assumption since 2019."
dossier_sections_leaned_on: [0, 1, 4]
target_keywords_proposed:
  - "direct flights to europe from us"
  - "new nonstop flights europe"
length_floor_proposed: 1800
opportunity_estimate: null
commercial_relevance_notes: "Potentially the set's widest-audience card and a natural cache showcase, but it is genuinely multi-dossier work — only the Naples item is currently researched."
dependencies:
  - requires_additional_destination_dossiers
dossier_dependency: requires_additional_destination_dossiers
sibling_card_id: null
direction_status: skill_drafted
flagged_issues:
  - severity: blocker
    description: "Stub only: one of seven items (Naples) is dossier-supported. The other six need destination dossiers or a dedicated cross-destination mini-dossier on the US-nonstop expansion."
    recommendation: "Do not commission until supporting dossiers exist — see planner flag 5 for the concept-dossier route, which is cheaper than six full destination dossiers."
  - severity: info
    description: "Multi-destination rules apply: visible publication date, cached-snapshot caveat after the hook, /search CTA with no pre-filled ?to=."
    recommendation: "Brief-builder applies templates §1 Type-2 multi extras verbatim."
```

**Rationale.** The dossier's most distinctive finding — the post-2019 US direct-flight wave with named carriers and launch dates — is bigger than Naples, and §7 explicitly flags it as underhyped. A stub keeps the angle visible while being honest that one dossier can't carry seven items.

### Card 07: Naples vs. Rome: Which Gateway for Your Southern Italy Trip?

```yaml
card_id: naples-card-07
proposed_title: "Naples vs. Rome: Which Gateway for Your Southern Italy Trip?"
proposed_slug: naples-vs-rome-southern-italy-gateway
post_type: treverra-promote
sub_shape: comparative
thesis: "Rome wins fares and outbound inventory; Naples wins position for a southward trip — the honest answer is a decision framework keyed to trip shape, and for many Southern Italy travelers it resolves to open-jaw: in through Naples, out through Rome."
reader_outcome: "The reader can run their own trip through the framework (trip anchor, nights, booking window, fare spread) and come out with a concrete airport decision rather than 'it depends'."
voice_anchor: "Symmetric and concrete: the recommendation takes a position, including sending Rome-anchored readers to Rome without apology."
gateway_thesis_seed: "Two airports, one decision: Rome is almost always cheaper to reach, Naples is almost always closer to why you're going — the answer comes down to which one your trip is actually shaped around."
dossier_sections_leaned_on: [0, 1, 2, 4, 6, 7]
target_keywords_proposed:
  - "naples vs rome"
  - "fly into naples or rome"
  - "open jaw italy"
length_floor_proposed: 1800
opportunity_estimate: null
commercial_relevance_notes: "Comparative decision posts convert: the reader is at booking stage. The cache's NAP and FCO rows give this card live fare-data citations the generic competition lacks."
dependencies:
  - requires_rome_dossier
dossier_dependency: requires_rome_dossier
sibling_card_id: null
direction_status: reviewer_approved  # commissioned scoped to the airport/routing decision (card flag option a)
flagged_issues:
  - severity: warning
    description: "Partial self-containment: the Naples dossier carries the FCO fare data (cache), the Rome routing logic, and the Frecciarossa link — enough for an airport/routing-level comparison (the Paris Card-07 precedent) — but no Rome city-side content for a full destination comparison."
    recommendation: "Reviewer chooses: (a) commission now scoped strictly to the airport/routing decision, with Rome's city case argued only at the trip-shape level; or (b) hold for a Rome dossier. Option (a) is defensible; the brief must scope it explicitly."
  - severity: info
    description: "Adjacent thesis to Card 04 — see planner flag 2."
    recommendation: "Apply the labor division: 07 owns the symmetric framework and the open-jaw mechanics."
```

**Rationale.** §1, §7, and the cache data make the comparison unusually well-armed: real fare numbers on both sides, a routing argument that's already been stress-tested by the dossier's own counter-framing, and an open-jaw recommendation that gives the post a concrete position. The Rome-dossier dependency is real but partially relaxable (card flag).

## Angles surfaced but not commission-ready

1. **US direct-flight expansion to secondary European cities** — treverra-promote (definitional). Angle: the 2019–2025 route wave (Delta JFK–NAP, AA PHL–NAP, United EWR–NAP as worked examples) makes "fly direct to where the trip starts" newly viable. Unlock requires: a cross-destination mini-dossier covering 4–6 comparable route launches with dates, carriers, and cache fare rows — the same expansion that unlocks Card 06 (planner flag 5).
2. **Open-jaw Italy routing (in NAP, out FCO)** — treverra-promote (comparative). Angle: when the one-way-in/one-way-out structure beats a round trip into either airport. Unlock requires: a cache enrichment pass comparing NAP+FCO one-way totals vs. FCO round-trips on matched dates (both corridors are already cached; the comparison data is one kiwi-cache-enricher run away).
