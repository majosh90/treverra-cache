# Editorial planner cards: Brussels

## Summary

**Reviewer decision (Josh, 2026-06-07):** Cards **01, 04, 05** approved → commissioned to `post-brief-builder`. Cards 02, 03, 06, 07 remain `skill_drafted` (Card 04/05 chosen over 06/07 per planner flag 1's sequence-don't-ship-all-four recommendation).

7 cards produced from the Brussels (BRU) hub dossier: 2 itineraries (3-day with Flemish day trip; 2-day honest-minimum stopover), 3 single-destination listicles (Top-10 stopover; the 4-countries-by-rail ring; a reasons-listicle vs the mega-hubs), and 2 treverra-promote (1 definitional rail-hub-gateway concept, 1 comparative vs Paris — whose dossier already exists). Normal count range, no threshold flags. The entire set rides the dossier's §7/flag-4 reframe — **Brussels' gateway value is rail-hub position, not airfare arbitrage** — and four of the seven cards argue facets of that one thesis, so reviewer sequencing matters more than usual (see planner flag 1).

## Planner-level flagged issues

1. **[warning]** Cards 04, 05, 06, and 07 all argue facets of the same rail-ring thesis (the four-legs listicle, the reasons listicle, the definitional concept, the comparative vs Paris). Each claims distinct ground (see rationales), but commissioning all four together risks four posts that read like one post in four shapes. Recommendation: commission 1–2 first (Card 04 and/or 07 are the most distinct), let them land, then revisit the rest — mirrors the Paris Card-04/07 precedent.
2. **[warning]** Every gateway card depends on the dossier's flag-4 editorial spine: Brussels does NOT reliably undercut Paris/Amsterdam on transatlantic fare; the value is positional (17–20-min airport transfer + four capitals inside a 2-hour rail ring). Any drift back to "cheapest way in" framing at brief or draft time is an honest-pricing overreach. Brief-builder must carry this constraint into every brief.
3. **[info]** Cards 01 and 02 (3-day vs 2-day itinerary) are adjacent. Theses are written maximally distinct (full-first-leg-with-day-trip vs anti-one-day-stopover minimum), but the reviewer may prefer to commission one first and hold the other.
4. **[info]** Theme overlap: Card 01 (3-day itinerary) and Card 03 (Top-10 stopover listicle) draw on the same §3 anchors. Editorial difference: 01 is a planned path with logistics; 03 is a menu the reader assembles. Standard sibling pair — both can ship.
5. **[info]** Strategic: dossier §8 anticipates Ghent and Bruges **satellite day cards** (Type 4, hub=BRU). Those are not producible from this hub dossier — they need `satellite-researcher` runs (list mode, hub=Brussels). Commissioning those two satellite dossiers would unlock 2–4 additional cards and the natural internal-link cluster for Cards 01/03/04.
6. **[info]** Time-sensitive content flows through most cards: UK ETA (£20, live since 25 Feb 2026) on any London leg, ETIAS (Q4 2026; fee discrepancy — dossier flags €7 vs €20; `reference/evergreen-facts.md` since resolved it to **€20**), and June-2026 fare snapshots. Briefs must inherit the dating and hedging.

## Cards

### Card 01: 3 Days in Brussels: The Rail-Hub Gateway to Western Europe

```yaml
card_id: brussels-card-01
proposed_title: "3 Days in Brussels: The Rail-Hub Gateway to Western Europe"
proposed_slug: 3-days-in-brussels-rail-hub-gateway
post_type: gateway-primer-itinerary
sub_shape: null
thesis: "Brussels earns the first three days of a Western Europe trip on position, not airfare — a 20-minute airport-to-centre transfer, icons done at the right hours plus the neighborhoods where the city actually lives, a Flemish day trip under €10, and four capitals within two hours by rail when you leave."
reader_outcome: "The reader can book the BRU flight, plan three concrete days (icons early, Saint-Gilles/Ixelles, Ghent-or-Bruges day trip), and pick and book their Eurostar onward leg the same evening."
voice_anchor: "warm, not condescending — make the second-day moves easy to find without gatekeeping the Grand Place; counter the boring-Brussels stereotype without leaning on it"
gateway_thesis_seed: "Brussels is the lowest-friction rail hub for a multi-city Western Europe trip — fly in once, and Paris, Amsterdam, London, or Cologne are under two hours away by train."
dossier_sections_leaned_on: [0, 1, 2, 3, 4, 5, 6]
target_keywords_proposed:
  - "3 days in brussels"
  - "brussels itinerary"
length_floor_proposed: 1800
opportunity_estimate: null
commercial_relevance_notes: "The '{N} days in {city}' pattern is Treverra's proven archetype (Porto/Dublin/Paris siblings all shipped it); Brussels adds the live 'is Brussels worth visiting' search current the dossier §6 surfaces. Volume unknown without keyword data."
dependencies: []
dossier_dependency: null
sibling_card_id: null
direction_status: reviewer_approved
flagged_issues:
  - severity: info
    description: "Onward leg is rail (Eurostar) → flight_cta_onward: null; single entry FlightCTA to=BRU. Mirrors the Dublin/Paris rail-onward pattern."
    recommendation: "Brief-builder sets flight_cta_onward: null up front so QA expects one CTA."
  - severity: warning
    description: "Day-3 day trip (Ghent or Bruges) and the Midi-station safety/transfer guidance (§5) are both load-bearing; the Midi note is gateway-critical because every onward leg departs from the pickpocket hotspot."
    recommendation: "Carry §5's Midi guidance into practical notes verbatim in spirit; do not soften it away."
```

**Rationale (for reviewer scan).** The canonical Treverra shape applied to the dossier's strongest material: §1's trip shape literally is "2–3 nights + a half-day to Ghent or Bruges + Eurostar onward." Day 3 = the day trip that justifies basing in Brussels; the post ends on the onward-leg choice, which is this destination's whole argument. Distinct from Card 02 by claiming the full first-leg reader (day trip included), not the stopover-minimum reader.

### Card 02: 2 Days in Brussels: The Stopover That Fixes the One-Day Mistake

```yaml
card_id: brussels-card-02
proposed_title: "2 Days in Brussels: The Stopover That Fixes the One-Day Mistake"
proposed_slug: 2-days-in-brussels-stopover
post_type: gateway-primer-itinerary
sub_shape: null
thesis: "One rushed day is why travelers call Brussels boring — two real days (icons at the right hours, then Saint-Gilles, Ixelles, and the Marolles) is the honest minimum before the onward train, and it flips the verdict."
reader_outcome: "The reader re-plans a one-day Brussels stopover into a two-day stay with a concrete hour-by-hour structure, and knows exactly which onward Eurostar leg to book and when."
voice_anchor: "owned, not hedged — state the two-day minimum as a position; warm toward readers who'd planned one day, never smug"
gateway_thesis_seed: "Most multi-city itineraries give Brussels one rushed day between trains — here's the two-day version that makes the stopover the best-value leg of the trip."
dossier_sections_leaned_on: [0, 1, 2, 3, 4, 5, 6]
target_keywords_proposed:
  - "2 days in brussels"
  - "brussels stopover"
  - "is brussels worth visiting"
length_floor_proposed: 1800
opportunity_estimate: null
commercial_relevance_notes: "Directly serves the 'is Brussels boring / worth visiting' search current (§6) with a contrarian-but-honest answer; the 2-day shape matches how multi-city travelers actually allocate Brussels."
dependencies: []
dossier_dependency: null
sibling_card_id: null
direction_status: skill_drafted
flagged_issues:
  - severity: info
    description: "2-day shape is explicitly supported (§1 'spend 2–3 nights'; §7 'give Brussels two real days') but is non-canonical — the day-trip anchor goes unused in this shape."
    recommendation: "Brief-builder may mention Ghent/Bruges as the extend-to-3-days option in the onward section without building a day around it."
  - severity: info
    description: "Adjacent to Card 01 (see planner flag 3)."
    recommendation: "Reviewer sequencing call."
```

**Rationale.** §7's "one day undersells it" finding is strong enough to carry its own post aimed at a different reader than Card 01: the multi-city planner deciding how many days Brussels deserves, not the reader who already committed to a full first leg. The thesis is the dossier's most contrarian honest claim and answers §6's highest-intent question ("is Brussels boring?") head-on.

### Card 03: 10 Things to Do in Brussels on a 2–3 Day Stopover

```yaml
card_id: brussels-card-03
proposed_title: "10 Things to Do in Brussels on a 2–3 Day Stopover"
proposed_slug: 10-things-brussels-stopover
post_type: gateway-primer-listicle
sub_shape: single-destination
thesis: "Brussels rewards the traveler who does the icons at the right hour and spends the saved time on Art Nouveau streets, a real friterie, lambic at the source, and the neighborhoods where the city actually lives."
reader_outcome: "The reader assembles their own 2–3 day Brussels menu from ten concrete stops, each with timing, cost, and the tourist-trap to skip alongside it."
voice_anchor: "traveler-vs-tourist without gatekeeping — every icon kept, but timed and paired with the better local move"
gateway_thesis_seed: "Between landing at BRU and boarding the Eurostar onward, Brussels gives you two or three days — here are the ten stops that make them count."
dossier_sections_leaned_on: [0, 1, 3, 4, 6]
target_keywords_proposed:
  - "things to do in brussels"
  - "brussels in 2 days"
length_floor_proposed: 1400
opportunity_estimate: null
commercial_relevance_notes: "'Things to do in {city}' is the highest-volume archetype in the category; the stopover qualifier differentiates from generic competitors and serves the gateway angle."
dependencies: []
dossier_dependency: null
sibling_card_id: null
direction_status: skill_drafted
flagged_issues:
  - severity: info
    description: "Title-N vs anchor count: §3 carries 12 anchors; N=10 means dropping the two weakest (likely Galeries Saint-Hubert as a standalone item — foldable into Grand Place — and one of Sablon/Atomium depending on the list's balance)."
    recommendation: "Brief-builder picks the 10 and folds the dropped anchors into adjacent items rather than losing them."
```

**Rationale.** 12 anchors cleanly support a Top-10 with headroom, and §3's structure (every icon paired with its trap — Grand Place vs Rue des Bouchers, Cantillon vs Delirium, friterie vs €12 plate) gives the listicle a distinctive honest texture rather than a generic countdown. Menu-shape sibling to Card 01's planned path (planner flag 4).

### Card 04: 4 Countries Under 2 Hours from Brussels by Train

```yaml
card_id: brussels-card-04
proposed_title: "4 Countries Under 2 Hours from Brussels by Train"
proposed_slug: 4-countries-2-hours-brussels-train
post_type: gateway-primer-listicle
sub_shape: single-destination
thesis: "No other Western European entry point puts four countries — France, the Netherlands, the UK, and Germany — inside a two-hour direct train ring; Brussels' real gateway payoff is measured in onward legs, not airfare."
reader_outcome: "The reader can pick their onward country and book the specific Eurostar/ICE leg tonight — operator, journey time, fare band, frequency, and the booking caveat for each of the four."
voice_anchor: "concrete beats abstract — every item lands on operator, minutes, and euros, not vibes"
gateway_thesis_seed: "Fly into Brussels once, and Paris, Amsterdam, London, and Cologne are each a direct train of two hours or less away — four countries on one transatlantic ticket."
dossier_sections_leaned_on: [0, 1, 2, 4, 6]
target_keywords_proposed:
  - "day trips from brussels by train"
  - "brussels to paris train"
  - "eurostar from brussels"
length_floor_proposed: 1400
opportunity_estimate: null
commercial_relevance_notes: "Rides the high-volume point-to-point rail searches (brussels-to-paris/amsterdam/london) while arguing the Treverra gateway angle; §2 carries every number the post needs."
dependencies: []
dossier_dependency: null
sibling_card_id: null
direction_status: reviewer_approved
flagged_issues:
  - severity: warning
    description: "The London item must surface the UK ETA (£20, required since 25 Feb 2026, separate from ETIAS) — a reader following this post without it is refused boarding at Midi."
    recommendation: "ETA goes inline in the London item AND as an FAQ; non-negotiable for publish."
  - severity: info
    description: "All four fare bands are June-2026 snapshots; rail fares are bucket-priced and the cheap tiers sell out on weekends/holidays."
    recommendation: "Inherit dating; frame fares as 'from €X (advance, June 2026)' per honest-pricing rules."
```

**Rationale.** The most distinctively *Brussels* card in the set — it converts §2's onward table (the dossier's single strongest section) directly into a listicle, and the four-countries framing is more striking and more accurate than a four-cities one (Cologne isn't a capital; the country count is the hook). Item count = title number = 4, fully supported. This is the card the rail-hub thesis was made for.

### Card 05: 5 Reasons to Fly Into Brussels Instead of Paris or Amsterdam

```yaml
card_id: brussels-card-05
proposed_title: "5 Reasons to Fly Into Brussels Instead of Paris or Amsterdam"
proposed_slug: 5-reasons-fly-into-brussels
post_type: gateway-primer-listicle
sub_shape: single-destination
thesis: "The case for Brussels over the mega-hubs isn't the airfare — it's everything after landing: a 20-minute transfer instead of an arrival slog, four capitals in a two-hour rail ring, and a calmer, cheaper, walkable first 48 hours in Europe."
reader_outcome: "The reader can decide, for their specific trip shape, whether Brussels beats their default Paris/Amsterdam entry — and knows exactly which trip shapes it doesn't."
voice_anchor: "honest about boundaries — concede the fare point early and own the positional case; never oversell"
gateway_thesis_seed: "Paris and Amsterdam often beat Brussels on the headline fare — and Brussels is still the smarter way into Western Europe for a multi-city trip. Here's the case."
dossier_sections_leaned_on: [0, 1, 2, 4, 5, 7]
target_keywords_proposed:
  - "cheapest city to fly into europe"
  - "brussels vs paris flights"
length_floor_proposed: 1400
opportunity_estimate: null
commercial_relevance_notes: "Serves the high-intent 'which European city to fly into' decision search; the against-the-grain honesty (conceding the fare point) is the differentiation."
dependencies: []
dossier_dependency: null
sibling_card_id: null
direction_status: reviewer_approved
flagged_issues:
  - severity: warning
    description: "This card inverts the standard Treverra reasons-listicle logic: the alternative hubs are often CHEAPER, not more expensive (dossier flag 4). Every reason must be positional (transfer, rail ring, walkability, day trips, food/beer texture) — a fare-undercut reason would be an honest-pricing overreach."
    recommendation: "Brief-builder writes the fare concession into the hook seed so drafter can't drift; QA checks no 'cheaper to fly into' claim survives."
  - severity: info
    description: "Thematic overlap with Card 07 (comparative promote) — see planner flag 1."
    recommendation: "If both are commissioned, this card owns the multi-reason traveler case; Card 07 owns the head-to-head decision framework."
```

**Rationale.** The dossier supports a reasons-listicle only in inverted form, and that inversion is the interesting post: §1 and §7 supply five genuinely positional reasons plus the honest fare concession that makes the post credible. Ships with the constraint flagged hard because this is the card most at risk of drifting into the framing flag 4 forbids.

### Card 06: What Is a Rail-Hub Gateway? Seeing Western Europe on One Transatlantic Flight

```yaml
card_id: brussels-card-06
proposed_title: "What Is a Rail-Hub Gateway? Seeing Western Europe on One Transatlantic Flight"
proposed_slug: what-is-rail-hub-gateway
post_type: treverra-promote
sub_shape: definitional
thesis: "For a multi-city Western Europe trip, the smartest entry point is the best-connected rail city, not the cheapest airfare — fly in once, and let high-speed rail replace every intra-Europe flight."
reader_outcome: "The reader understands the rail-hub gateway concept, can apply the pick-your-entry-by-rail-ring logic to any multi-city trip, and sees a fully-costed Brussels worked example."
voice_anchor: "definition-first, high citation density, no anecdote opening — concept post discipline per templates §1 Type 3"
gateway_thesis_seed: "A rail-hub gateway is a city you fly into not because the flight is cheapest, but because everywhere you actually want to go is under two hours away by train."
dossier_sections_leaned_on: [0, 1, 2, 4, 7]
target_keywords_proposed:
  - "europe by train one flight"
  - "best city to start europe trip"
length_floor_proposed: 1200
opportunity_estimate: null
commercial_relevance_notes: "Concept-level evergreen that every future rail-hub destination post can link back to; directly expresses Treverra's value proposition (search the entry, train the rest)."
dependencies: []
dossier_dependency: requires_concept_dossier_or_repurpose_acknowledgment
sibling_card_id: null
direction_status: skill_drafted
flagged_issues:
  - severity: warning
    description: "Promote-from-destination-dossier: the dossier's §11 angle is multi-paragraph and near the support bar, but the post's worked example (summed loop cost: BRU → Ghent/Bruges <€10 → Amsterdam €25–34 → Paris €29 ≈ €64–73 advance-fare rail total vs multi-flight alternative) must be assembled from §2 fares at brief time — it is not pre-computed in the dossier."
    recommendation: "Either acknowledge the repurpose (brief-builder assembles the worked example from §2, all numbers present and dated) or commission a small concept dossier first. The former looks sufficient here."
```

**Rationale.** The one treverra-promote angle the dossier itself surfaced as eligible (§11, multi-paragraph support), shipped as a card because §2 contains every number the concrete-example layer needs — the only assembly work is summing the loop. Definitional shape chosen over comparative because the concept (entry-by-rail-ring) is what generalizes to future destinations.

### Card 07: Brussels vs. Paris: Which Is the Better Way Into Western Europe?

```yaml
card_id: brussels-card-07
proposed_title: "Brussels vs. Paris: Which Is the Better Way Into Western Europe?"
proposed_slug: brussels-vs-paris-europe-entry
post_type: treverra-promote
sub_shape: comparative
thesis: "Pick your entry by trip shape, not city fame: a one-city Paris trip should fly into Paris — often cheaper, with more nonstops — but a multi-city rail trip should enter at Brussels, where the four-capital ring repays the fare difference within the first onward leg."
reader_outcome: "The reader applies a concrete decision rule (one city → Paris; multi-city by rail → Brussels) to their own trip and books the right entry with eyes open on fares, transfers, and onward legs."
voice_anchor: "symmetric and concrete — argue Paris's case at full strength before Brussels'; the recommendation takes a real position, no 'it depends'"
gateway_thesis_seed: "Paris usually wins the fare search and Brussels usually wins the trip — which one you should fly into depends on exactly one question: how many cities are you visiting?"
dossier_sections_leaned_on: [0, 1, 2, 4, 7]
target_keywords_proposed:
  - "brussels vs paris"
  - "best european city to fly into from us"
length_floor_proposed: 1800
opportunity_estimate: null
commercial_relevance_notes: "Head-to-head decision posts convert well for high-intent planners; this one also creates the first cross-link into the published Paris/ORY cluster."
dependencies: [requires_paris_dossier]
dossier_dependency: requires_paris_dossier
sibling_card_id: null
direction_status: skill_drafted
flagged_issues:
  - severity: info
    description: "Dependency already satisfied: outputs/Paris/paris_research_dossier.md exists. Note it is ORY-anchored (low-cost-Orly thesis), which sharpens the comparison — but the Paris side's CDG fare/nonstop data may need a supplemental check at brief time since the Paris dossier argues Orly, not CDG."
    recommendation: "Brief-builder pulls the Paris side from the Paris dossier and verifies one or two CDG-side fare points; flag any gap to the reviewer rather than inventing."
  - severity: info
    description: "Thematic overlap with Card 05 — see planner flag 1."
    recommendation: "If both ship, this card owns the decision framework; Card 05 owns the multi-reason case."
```

**Rationale.** The comparative the dossier practically writes itself toward — §1 and §7 already argue both sides honestly, and the peer dossier exists (rare), making this the lowest-dependency promote available. The trip-shape decision rule satisfies the templates' concrete-recommendation requirement, and the two existing Paris draft posts give it immediate internal-link targets.

## Angles surfaced but not commission-ready

1. **UK ETA + ETIAS: the two authorizations North Americans now need for a multi-country Europe trip** — treverra-promote (definitional). Angle: a Brussels→London-and-back traveler needs BOTH the UK ETA (£20, live 25 Feb 2026) and, from Q4 2026, ETIAS (€20) — a genuinely confusing dual requirement no competitor explains well. Dossier support: §4's visa block + §2's London caveat (data-point level — application flows, edge cases, and exemptions are not in the dossier). Unlock requires: a small concept dossier covering both schemes' application processes, fees, validity, and the dual-requirement edge cases; note `reference/evergreen-facts.md` already settles the ETIAS fee (€20) and is the right source for the ETIAS side.
