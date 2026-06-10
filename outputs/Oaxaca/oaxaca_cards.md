# Editorial planner cards: Oaxaca, Mexico

## Summary

Seven cards from the Oaxaca hub dossier (OAX): 1 itinerary, 3 single-destination listicles, 1 multi-destination listicle stub, and 2 treverra-promote (1 comparative, 1 definitional). The set's editorial spine is the dossier's **routing-not-arbitrage** gateway thesis (§1) and its honest §7 reframe — Oaxaca is a *destination worth flying to*, reached most cheaply by flying into Mexico City and hopping the ~1h15 to OAX, not a classic onward hub. Per the dossier's own §11 warning, the **listicle is the safer primary** (Card 02): onward-connection depth is structurally thin for the itinerary type, so Card 01 ships flagged. Normal range (7 cards), no count threshold flag.

## Planner-level flagged issues

1. **[info]** Theme overlap (cross-card): Card 01 (3-day itinerary) and Card 02 (Top 10 on a 3-day stopover) cover largely the same anchors over the same trip length. Editorial difference: Card 01 is a day-by-day narrative ending on an onward/return leg; Card 02 is a ranked, standalone list with no day sequencing. The dossier's §11 onward-depth warning makes Card 02 the lower-risk primary. Recommendation: commission Card 02 first; commission Card 01 only if the reviewer wants the day-by-day shape and accepts the MEX-return/coast onward framing.

2. **[warning]** Adjacent theses (cross-card): Card 03 (reasons-listicle) and Card 06 (Mexico City vs. Oaxaca comparative) both argue the "why Oaxaca / how to get there" case and risk reading as the same post twice. They separate cleanly if held to distinct jobs — Card 03 = experiential/positional reasons with the fare concession owned in the hook (Naples/Brussels inverted-listicle pattern); Card 06 = a symmetric airport/routing *decision* framework scoped to MEX-vs-OAX logistics. Recommendation: divide labor on those lines, or sequence one before the other; do not commission both with overlapping theses.

3. **[info]** Dependency cluster (cross-card): Cards 05 and 06 both strengthen with a **Mexico City (MEX) hub dossier**, and Cards 01/02/03/06 all lean on OAX fare figures that are currently WebSearch-summary-only. Recommendation: a MEX dossier unlocks the multi-destination cluster (Card 05) and the cheap-entry promote angle; run `kiwi-cache-enricher` on the OAX corridor before commissioning any card that quotes OAX fares, so the numbers match cached-destination precision (the dossier §10 q5 / §11 flag).

4. **[info]** Post-type fit (cross-card, strategic): the `gateway-primer-itinerary` type is the weakest fit for Oaxaca because the type ends on an onward leg and Oaxaca's dominant "onward" is a return to its own origin hub (MEX) or a full-travel-day coast pivot. This is reflected on Card 01 and is the reason the dossier recommends scoping Oaxaca as a listicle. Recommendation: treat the listicles as the dossier's primary output; the itinerary is a secondary, reviewer's-call card.

5. **[info]** Concept-dossier opportunity (cross-card): Card 07 (mezcal definitional) is well-seeded across §3/§4/§5 but the production-method and regulatory-classification layers are thin. Mezcal is strong enough to anchor its own concept dossier rather than be repurposed from this destination dossier. Recommendation: either expand at brief/research time (~6–10 queries on production + CRM certification per the dossier §11 angle note) or commission a dedicated mezcal concept dossier.

## Cards

### Card 01: 3 Days in Oaxaca: Food, Mezcal, and Zapotec Ruins

```yaml
card_id: oaxaca-card-01
proposed_title: "3 Days in Oaxaca: Food, Mezcal, and Zapotec Ruins"
proposed_slug: 3-days-in-oaxaca-gateway-itinerary
post_type: gateway-primer-itinerary
sub_shape: standard
thesis: "A flexible traveler who flies cheap into Mexico City and hops to Oaxaca gets Mexico's deepest food, mezcal, and pre-Hispanic culture in three days — provided they treat Oaxaca as the anchor leg of a Mexico trip, not a beach substitute."
reader_outcome: "The reader can plan a three-day Oaxaca City trip the same evening — centro on day one, Monte Albán and the eastern valley on day two, markets and mezcal on day three — and knows how to get in and back out."
voice_anchor: "Honest about the connection friction and the post-boom reality; adds to local producers, never romanticizes or gatekeeps."
gateway_thesis_seed: "The cheapest way into Oaxaca from much of North America isn't a nonstop — it's a low fare into Mexico City and a one-hour hop south."
dossier_sections_leaned_on: [0, 1, 2, 3, 4, 6]
target_keywords_proposed:
  - "3 days in oaxaca"
  - "oaxaca itinerary"
  - "oaxaca city itinerary"
length_floor_proposed: 1800
opportunity_estimate: null
commercial_relevance_notes: "The '3 days in {city}' archetype is a high-traffic itinerary search pattern; Oaxaca City has strong and rising US cultural-travel interest. Specific volume unknown without keyword data."
dependencies: []
dossier_dependency: null
sibling_card_id: null
direction_status: skill_drafted
flagged_issues:
  - severity: warning
    description: "Onward-connection depth is structurally weak for the itinerary type (dossier §11 warning 1). The type ends on an onward leg, but Oaxaca's dominant 'onward' is the MEX return (its origin hub) or a full-travel-day coast pivot to Puerto Escondido/Huatulco — neither is a clean Porto→Lisbon-style onward."
    recommendation: "Scope the onward section around the MEX-return or coast pivot and keep flight_cta_onward: null unless a coast flight is used; or prefer Card 02 (listicle), which the dossier recommends as the primary shape."
  - severity: info
    description: "OAX fare figures in §1 are WebSearch-summary-only (OAX is uncached as of June 2026); the MEX cheap-entry anchor is cached and solid."
    recommendation: "Run kiwi-cache-enricher on OAX before publishing; keep OAX fare claims hedged ('search summaries showed fares from ~$X, June 2026') per honest-pricing rules."
```

**Rationale.** §3's 11 anchors cleanly support a three-day shape (Day 1 centro: Santo Domingo, Alcalá, Zócalo, Mercado 20 de Noviembre; Day 2 Monte Albán + an eastern-valley stop; Day 3 mezcal, Jalatlaco, markets). It is a real card, but the itinerary type's onward-leg requirement is the one place Oaxaca's dossier is thin — hence the warning and the steer toward Card 02. Distinct from Card 02 by its day-by-day narrative and explicit get-in/get-out logistics.

### Card 02: 10 Things to Do in Oaxaca City on a 3-Day Stopover

```yaml
card_id: oaxaca-card-02
proposed_title: "10 Things to Do in Oaxaca City on a 3-Day Stopover"
proposed_slug: 10-things-to-do-oaxaca-3-day-stopover
post_type: gateway-primer-listicle
sub_shape: single-destination
thesis: "Oaxaca City rewards a short, food-and-culture-first stopover more than almost any city in Mexico, and ten specific stops — done by a traveler who walks past the Alcalá tourist front to the markets and palenques behind it — prove it."
reader_outcome: "The reader leaves with a ranked, do-able shortlist of ten Oaxaca stops, each with the calibrated 'go here, not the tourist-front version' note, and can assemble a loose 3-day plan from it."
voice_anchor: "Calibrated traveler-vs-tourist guidance without gatekeeping; specific named places over superlatives; honest about what's commercialized."
gateway_thesis_seed: "Flying into Mexico City and connecting to Oaxaca buys you one of the country's richest food cities — here's what to do with three days once you land."
dossier_sections_leaned_on: [0, 1, 3, 4, 6]
target_keywords_proposed:
  - "things to do in oaxaca"
  - "what to do in oaxaca city"
  - "oaxaca 3 day stopover"
length_floor_proposed: 1400
opportunity_estimate: null
commercial_relevance_notes: "The 'top N things to do in {city}' pattern is the highest-traffic listicle archetype across Treverra's destinations; Oaxaca City is a strong, search-heavy subject. The dossier flags this as the primary use case (§8)."
dependencies: []
dossier_dependency: null
sibling_card_id: null
direction_status: skill_drafted
flagged_issues:
  - severity: info
    description: "§3 has 11 anchors; title N=10 requires dropping or merging one. The day-trip anchors (Monte Albán, Teotitlán/Tlacolula, Hierve el Agua/Mitla) sit awkwardly in a 'things to do in the city' list — they may be better consolidated into one 'get out to the valley' item or routed to Card 04."
    recommendation: "At brief time, confirm the 10 items by merging the two weakest §3 entries (e.g., fold a day-trip into a single 'valley day' item) rather than padding; keep item count exactly equal to the title number per templates §1/§11."
```

**Rationale.** This is the dossier's recommended primary output (§8, §11). §3's anchor density (11) maps almost one-to-one onto a Top-10, and the calibrated traveler notes throughout §3/§7 give every item a distinct editorial angle beyond "must-see." Distinct from Card 01 by being a ranked standalone list with no day sequencing or onward leg, which sidesteps the itinerary type's onward-depth problem.

### Card 03: 7 Reasons to Build Your Mexico Trip Around Oaxaca

```yaml
card_id: oaxaca-card-03
proposed_title: "7 Reasons to Build Your Mexico Trip Around Oaxaca"
proposed_slug: 7-reasons-build-mexico-trip-around-oaxaca
post_type: gateway-primer-listicle
sub_shape: single-destination
thesis: "Oaxaca rarely wins the fare search or the convenience test, and it is still the most rewarding place to anchor a Mexico trip — for the food, the mezcal, the Zapotec ruins, and the artisan valley, not the airfare."
reader_outcome: "The reader can decide whether Oaxaca deserves to be the centerpiece of their Mexico trip, with the fare/convenience tradeoff stated honestly up front and seven concrete payoffs laid out."
voice_anchor: "Owns the fare concession in the hook (no overselling the gateway); reasons are experiential and positional, not price claims; honest about boundaries."
gateway_thesis_seed: "Oaxaca usually doesn't win the cheapest-flight search, and it's still worth building a Mexico trip around — you'll likely connect through Mexico City to get there."
dossier_sections_leaned_on: [0, 1, 3, 4, 7]
target_keywords_proposed:
  - "why visit oaxaca"
  - "is oaxaca worth visiting"
  - "reasons to visit oaxaca"
length_floor_proposed: 1400
opportunity_estimate: null
commercial_relevance_notes: "'Is {city} worth visiting / why visit {city}' is a strong decision-stage search pattern. The inverted, fare-concession-in-the-hook framing matches the published Naples and Brussels reasons-listicles."
dependencies: []
dossier_dependency: null
sibling_card_id: null
direction_status: reviewer_approved
flagged_issues:
  - severity: warning
    description: "Adjacent thesis to Card 06 (MEX vs. OAX comparative) — both argue the why-Oaxaca/how-to-get-there case. Risk of two near-identical posts."
    recommendation: "Hold Card 03 to experiential/positional reasons with the fare concession owned in the hook; route all airport/routing-decision content to Card 06. Surfaced at planner level (flag 2)."
```

**Rationale.** The dossier's §1 routing thesis plus the §7 audit ("the framing is real but modest," "Oaxaca doesn't work for beach travelers") are exactly the raw material for an inverted reasons-listicle that concedes the fare/convenience point and wins on substance. This is the established Treverra pattern (Naples 5-reasons, Brussels 5-reasons). Distinct from Card 06 by being experiential and positional rather than a logistics decision framework.

### Card 04: The 5 Best Day Trips from Oaxaca City

```yaml
card_id: oaxaca-card-04
proposed_title: "The 5 Best Day Trips from Oaxaca City"
proposed_slug: 5-best-day-trips-from-oaxaca-city
post_type: gateway-primer-listicle
sub_shape: single-destination
thesis: "Oaxaca City's strongest second act is the eastern valley, and the traveler who rides the colectivos to Monte Albán, Teotitlán, Tlacolula, Mitla, and Hierve el Agua independently gets more — and pays far less — than the organized-tour version."
reader_outcome: "The reader can pick and sequence day trips from Oaxaca City, knowing which to do independently by colectivo, which day of the week matters (Tlacolula on Sunday), and roughly what each costs."
voice_anchor: "Pro-independent-travel without snobbery; concrete transport and cost detail; the DIY-valley-circuit angle from §7, not a tour brochure."
gateway_thesis_seed: "Once you've flown into Oaxaca, the valley around it is the reason to stay a day or two longer — and you can do it on the same colectivos local families use."
dossier_sections_leaned_on: [0, 3, 4, 5, 6]
target_keywords_proposed:
  - "day trips from oaxaca"
  - "oaxaca day trips"
  - "monte alban day trip"
length_floor_proposed: 1400
opportunity_estimate: null
commercial_relevance_notes: "'Day trips from {city}' is a reliable mid-funnel listicle pattern; Monte Albán and Hierve el Agua are individually high-interest search subjects. Strong fit with the §7 'eastern valley circuit done independently' underhyped angle."
dependencies: []
dossier_dependency: null
sibling_card_id: null
direction_status: reviewer_approved
flagged_issues:
  - severity: warning
    description: "The dossier profiles ~3-4 day trips in depth (Monte Albán; Teotitlán + Tlacolula; Hierve el Agua + Mitla). Reaching N=5 means splitting bundled §3 entries (e.g., Tlacolula market and Mitla ruins as separate items) — supportable but thinner than a fully-anchored Top-5. Mirrors the Paris 'day trips ~3 not 5' warning."
    recommendation: "Either confirm 5 distinct items at brief time by splitting the valley-circuit anchors (Teotitlán, Tlacolula, Mitla, Hierve el Agua, Monte Albán) and adding any brief-time detail needed, or drop to N=4. Item count must equal the title number exactly (templates §11)."
```

**Rationale.** §3 carries the strongest day-trip material in the dossier (Monte Albán UNESCO site; Teotitlán weaving + Tlacolula Sunday tianguis; Hierve el Agua + Mitla), and §7's "eastern valley circuit done independently" gives the post a distinct editorial spine — DIY colectivo routing over packaged tours — that the other listicles don't occupy. Distinct from Cards 02/03 by being entirely out-of-city.

### Card 05: Southern Mexico's Cheapest Gateways to Fly Into (stub)

```yaml
card_id: oaxaca-card-05
proposed_title: "Southern Mexico's Cheapest Gateways to Fly Into"
proposed_slug: southern-mexico-cheapest-gateways
post_type: gateway-primer-listicle
sub_shape: multi-destination
thesis: "For southern and central Mexico, flying into a cheap, well-connected hub like Mexico City and hopping onward beats chasing nonstops into smaller cities — and a handful of destinations (Oaxaca among them) prove the pattern."
reader_outcome: "The reader can see, across several Mexican destinations, where flying into a hub and connecting is cheaper than a direct flight, with cached fare snapshots showing the gap."
voice_anchor: "Pattern-level and honest; cached-snapshot caveat owned; no overselling any single city."
gateway_thesis_seed: "The cheapest way into much of southern Mexico is a low fare into Mexico City and a short domestic hop — here are the destinations where that math works."
dossier_sections_leaned_on: [0, 1, 4]
target_keywords_proposed:
  - "cheapest places to fly in mexico"
  - "fly into mexico city connect"
  - "southern mexico gateways"
length_floor_proposed: 1800
opportunity_estimate: null
commercial_relevance_notes: "Multi-destination 'cheapest gateways' lists serve a broad top-of-funnel intent and build Treverra's cluster authority, but the angle only pays off once several Mexican dossiers exist."
dependencies:
  - requires_additional_destination_dossiers
dossier_dependency: requires_additional_destination_dossiers
sibling_card_id: null
direction_status: skill_drafted
flagged_issues:
  - severity: info
    description: "Genuine multi-dossier work — supportable from this single dossier only as a stub. Needs at least MEX plus 1-2 other southern/central Mexican destination dossiers (and their cached fares) before it can be drafted without inventing the comparison."
    recommendation: "Hold until a MEX hub dossier and 1-2 sibling Mexican dossiers ship; per templates §1/§4 a multi-destination listicle requires the cached-snapshot caveat paragraph and a visible publication date."
```

**Rationale.** The MEX-as-cheap-entry-hub pattern (dossier §1, §11 promote angle 1) generalizes naturally to a multi-destination list, but honest execution needs more than one dossier's fares. Proposed as a flagged stub so the reviewer can see the cluster payoff of commissioning a MEX dossier without the planner over-claiming current support.

### Card 06: Mexico City vs. Oaxaca: Which Should You Fly Into?

```yaml
card_id: oaxaca-card-06
proposed_title: "Mexico City vs. Oaxaca: Which Should You Fly Into?"
proposed_slug: mexico-city-vs-oaxaca-which-to-fly-into
post_type: treverra-promote
sub_shape: comparative
thesis: "For a Oaxaca-bound traveler, flying into Mexico City and hopping the one-hour domestic leg usually beats chasing a direct OAX nonstop on price and frequency — unless you're in Dallas or Houston, where the math flips."
reader_outcome: "The reader can decide, based on their home airport, whether to book a nonstop to OAX or a cheap MEX fare plus a domestic hop, with the tradeoffs (price, connection risk, baggage, frequency) laid out symmetrically."
voice_anchor: "Symmetric and concrete; takes a real position (no vague 'it depends'); scoped to airports and routing, not a city-vs-city culture verdict."
gateway_thesis_seed: "Oaxaca has only a handful of US nonstops, so most travelers face a real choice: pay up for a direct flight, or fly cheap into Mexico City and connect."
dossier_sections_leaned_on: [0, 1, 2, 4, 7]
target_keywords_proposed:
  - "mexico city vs oaxaca"
  - "fly direct to oaxaca or connect"
  - "how to get to oaxaca from us"
length_floor_proposed: 1800
opportunity_estimate: null
commercial_relevance_notes: "Routing-decision comparatives match the published Orly-vs-CDG and Naples-vs-Rome promotes. The MEX cache gives one side real data; the routing question is a concrete, high-intent traveler decision."
dependencies: []
dossier_dependency: null
sibling_card_id: null
direction_status: skill_drafted
flagged_issues:
  - severity: warning
    description: "Scope discipline: this must stay an airport/routing comparison, not a Mexico-City-vs-Oaxaca destination verdict (the Paris orly-vs-cdg 5.5 failure mode — claims about one side not traceable to the dossier). The dossier carries MEX fares and the MEX→OAX hop but little MEX *city* material."
    recommendation: "Keep both sides argued from §1/§2/§4 (fares, hop logistics, nonstop coverage); do not assert MEX-city attractions the dossier doesn't support. Place one FlightCTA (to=OAX) after the recommendation per the promote precedent."
  - severity: info
    description: "OAX is uncached; the OAX side rests on search-summary fares while the MEX side is cached. Asymmetric source quality."
    recommendation: "Run kiwi-cache-enricher on OAX before commissioning so both sides cite cached data; until then hedge the OAX figures explicitly."
```

**Rationale.** This is dossier §11 promote angle 1 in its most shippable form — the routing decision is concrete, one side is cache-backed, and it follows two published comparative promotes (Orly-vs-CDG, Naples-vs-Rome). Distinct from Card 03 by being a symmetric logistics decision framework rather than an experiential case for the destination.

### Card 07: What Is Mezcal? A Traveler's Guide

```yaml
card_id: oaxaca-card-07
proposed_title: "What Is Mezcal? A Traveler's Guide"
proposed_slug: what-is-mezcal-travelers-guide
post_type: treverra-promote
sub_shape: definitional
thesis: "Mezcal is roasted-agave spirit with Oaxaca at its heart, and understanding it — how it differs from tequila, which agaves matter, palenque versus tourist bar — is what separates a traveler who drinks well in Oaxaca from one who overpays on Alcalá."
reader_outcome: "The reader can define mezcal, distinguish it from tequila, recognize the main agave varieties and the palenque-vs-bar experience, and buy and taste it well in Oaxaca without overpaying."
voice_anchor: "Definitional and authoritative; high citation density; calibrated buying guidance without snobbery; respects mezcal as living artisan culture, not a tourist product."
gateway_thesis_seed: "If you're flying into Oaxaca — mezcal's home region — knowing what mezcal actually is changes how you drink, buy, and budget for it."
dossier_sections_leaned_on: [0, 3, 4, 5, 6]
target_keywords_proposed:
  - "what is mezcal"
  - "mezcal vs tequila"
  - "how to buy mezcal in oaxaca"
length_floor_proposed: 1200
opportunity_estimate: null
commercial_relevance_notes: "'What is mezcal' and 'mezcal vs tequila' are evergreen, high-volume definitional searches with durable interest. Strong SEO depth play and a natural anchor for Treverra's Oaxaca cluster (dossier §10 q4)."
dependencies:
  - requires_concept_dossier_or_repurpose_acknowledgment
dossier_dependency: requires_concept_dossier_or_repurpose_acknowledgment
sibling_card_id: null
direction_status: reviewer_approved
flagged_issues:
  - severity: warning
    description: "Per locked decision #8, the strongest definitional promotes come from a dedicated concept dossier. This dossier seeds mezcal well across §3 (palenque vs. bar; named operators Cuish, Casa Chagoya, Mezcal Educational Tours), §4 (mezcal-vs-tequila, agave species), and §5 (buying), but the production-method narrative (agave → bottle) and regulatory classification (CRM certification; ancestral/artisanal/industrial) are thin (dossier §11 angle 2)."
    recommendation: "Either commission a dedicated mezcal concept dossier, or expand at brief/research time with ~6-10 queries on production method + CRM certification before drafting, to avoid forcing the drafter to invent the 'how it works' layer."
```

**Rationale.** Mezcal is the dossier's richest single concept, supported across three sections with named operators and concrete pricing — more than a single-paragraph mention, so it ships as a card rather than going to the appendix. It carries the standard destination-derived-promote dependency flag because the production/regulatory layer needs expansion. Distinct from every other card by being a concept post, not a destination post.

## Angles surfaced but not commission-ready

1. **Día de Muertos / Guelaguetza travel-timing guide** — does not map cleanly to the five post types (it would be seasonal/informational content, not a gateway, listicle, or promote shape). The dossier supports the *timing and pricing* facts well (§5 seasonal patterns: 89,000+ Día de Muertos visitors, 40–60% hotel premiums; Guelaguetza dates and ticketing via Superboletos) and §7 carries the essential editorial caution (do not sell Día de Muertos as a tourist performance; community access is being restricted). Unlock requires either a decision to add an informational/seasonal post type to the catalog, or folding the timing guidance into Cards 01–04 as a dated practical-notes/FAQ block rather than a standalone post. Flagged for reviewer-side planning, not as input to brief-builder.
