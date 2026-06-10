# Brief: 10 Things to Do in Naples on a 3-Day Stopover

## Summary

A `gateway-primer-listicle` (single-destination, N=10, 1,400-word floor) commissioned from approved Card 03. Audience: travelers giving their Southern Italy trip its first 2–3 days in Naples and planning loosely rather than day-by-day. The angle: Naples as a destination with its own depth, not a transit point to the coast — ten specific items with real practical info, anti-"just-a-base" framing throughout. The dossier's 11 anchors fit N=10 by merging Pompeii + Herculaneum into one decision-framed item (the merge is itself the §7 editorial payload).

## Editorial direction

**Status:** reviewer_approved

**Thesis:** Naples rewards travelers who treat it as a destination rather than a transit point to the coast — ten specific places and plates that argue the city's own depth, from the Veiled Christ to the three tiers of pizza.

**Reader outcome:** The reader can build a personal shortlist for a 2–3 day Naples stay with real practical info (prices, hours, transit) per item, and knows the Herculaneum-over-Pompeii call.

**Voice anchor:** Specific beats general — named pizzerias and named neighborhoods, no generic superlatives. Rebut the safety reputation once, specifically, then move on.

## Flagged issues

1. **[info]** Item-count resolution: dossier §3 has 11 anchors for N=10. Resolution encoded below — Pompeii and Herculaneum merge into a single "the ruins decision" item, which carries §7's Herculaneum-over-Pompeii call as the item's substance. All 11 anchors survive in 10 items; no drop needed.
2. **[warning]** Dossier §11 flag 4: MANN and Castel dell'Ovo hours/prices are thin-sourced. Recommendation: drafter verifies against official sites before publish.
3. **[warning]** Cliché watch: dossier §3 uses "world-class" once (Sansevero item). Allowed at most once per post (templates §6) — drafter should prefer a plainer word and spend the allowance only if nothing plainer fits.
4. **[info]** Pricing inversion (planner flag 1) applies even here: if fares are mentioned at all, no claim that Naples is cheaper to fly into than Rome. The gateway hook is the stopover/routing frame, not fare.
5. **[info]** `internal_link_candidates` empty (first Italy post); planned cross-links noted in dossier §8.
6. **[info]** Target keywords carried from the planner card (no keyword CSV). Slug `pending_uniqueness_check`.

## Brief (YAML)

```yaml
post_type: gateway-primer-listicle
sub_shape: single-destination
title: "10 Things to Do in Naples on a 3-Day Stopover"
slug: 10-things-naples-3-day-stopover
destination_iata: NAP
destination_city: Naples
destination_country: Italy
destination_region: europe
related_destinations:
  - FCO
target_keywords:
  primary: "things to do in naples italy"
  secondary:
    - "naples italy 3 days"
    - "what to do in naples"
length_floor: 1400
voice_notes_applied: true
sections:
  - hook
  - flight_cta_entry
  - item_01_cappella_sansevero
  - item_02_spaccanapoli
  - item_03_mann
  - item_04_pompeii_or_herculaneum
  - item_05_quartieri_spagnoli
  - item_06_rione_sanita_catacombs
  - item_07_pizza_three_ways
  - item_08_street_food
  - item_09_castel_santelmo_certosa
  - item_10_plebiscito_castel_dellovo
  - practical_notes
treverra_hook_required: true
faqs_seed:
  - "Is Naples worth visiting — is it safe?"
  - "How many days do I need in Naples?"
  - "How do I get from Naples airport to the city center?"
  - "What's the best pizza in Naples — does it matter where I go?"
  - "What's the difference between Pompeii and Herculaneum — which should I visit?"
  - "When is the best time to visit Naples?"
hero_image_direction: "The Bay of Naples at golden hour from the Lungomare Caracciolo or Posillipo: Vesuvius dominant, Castel dell'Ovo in the middle distance, warm late light. Wide framing. Avoid: cruise ships, midday light, Positano drone shots, generic stock pizza, AI-generated images."
meta_description: "Ten things to do in Naples, Italy on a 3-day stopover: the Veiled Christ, three tiers of pizza, and the Pompeii-or-Herculaneum call — prices and transit included."
tags:
  - gateway
  - listicle
  - europe
  - italy
internal_link_candidates: []
multi_destination_caveat_required: false
publication_date_visible: false
direction_status: reviewer_approved
thesis: "Naples rewards travelers who treat it as a destination rather than a transit point to the coast — ten specific places and plates that argue the city's own depth."
reader_outcome: "The reader can build a personal shortlist for a 2–3 day Naples stay with real practical info per item, and knows the Herculaneum-over-Pompeii call."
voice_anchor: "Specific beats general — named pizzerias, named neighborhoods, no generic superlatives; rebut the safety reputation once and move on."
```

## Item structure (anchor-to-item mapping)

1. **Cappella Sansevero and the Veiled Christ** — the city's one non-negotiable; €8, book ahead, closed Tuesdays.
2. **Spaccanapoli** — the Greek-grid walk; free; weekday morning before 11.
3. **Naples National Archaeological Museum (MANN)** — framed per §7: see it BEFORE the ruins; €20, closed Tuesdays.
4. **Pompeii or Herculaneum — the ruins call** (merged item, carries the §7 decision: Herculaneum for most; Pompeii for scale; never both in one day; Circumvesuviana/Campania Express logistics).
5. **Quartieri Spagnoli** — Maradona mural, Pignasecca market, Da Attilio on the edge.
6. **Rione Sanità and the Catacombe di San Gennaro** — La Paranza cooperative tour (€9); the revival-neighborhood story.
7. **Neapolitan pizza, three ways** — Sorbillo (famous), 50 Kalò (technically best), Da Attilio (the local call); €8–15.
8. **Street food: sfogliatella, pizza fritta, cuoppo** — named stalls, €2–8, Rule B glosses required.
9. **Castel Sant'Elmo and the Certosa di San Martino** — funicular up; the overlooked museum; €5+€6.
10. **Piazza del Plebiscito and Castel dell'Ovo** — the free waterfront hour; egg legend; late-afternoon light.

Ordering logic: indoor singular masterpiece → the street → the museum-then-ruins arc → neighborhoods → food → the climb → the waterfront close. Items 1–4 are the can't-skip tier; the hook may say so.

## Notes for drafter

- Listicle shape: 30–40-word answer block per H3 item + 2–3 paragraphs each; one FlightCTA `to="NAP"` after the hook; item count must equal 10 exactly.
- The gateway hook frames the stopover ("the first three days of a Southern Italy trip") and reappears in practical notes or a body item (templates §5).
- Citation density: medium — every price/hours claim sourced inline with year.
- Rule B terms in this post: sfogliatella (riccia/frolla), pizza fritta, cuoppo, presepe, cornicione — gloss inline or via the FAQ slot.
- Safety: one specific sentence in practical notes (Circumvesuviana pickpockets, bag-snatching, licensed taxis), not a recurring theme.
