# Brief: 5 Days in Naples: The Full Campania Arc

## Summary

A `gateway-primer-itinerary` (5-day frame, 1,800-word floor) commissioned from approved Card 02 of the Naples cards. Audience: US travelers building a Southern-Italy-anchored trip of 7+ nights. The editorial angle: Naples as the base of a complete Campania arc — city depth, ONE ruins site per day, the coast done with eyes open, and a high-speed open-jaw exit through Rome. Binding constraint: the post must concede that Rome is cheaper to fly into (cache-confirmed) — the case is routing position plus the new US direct flights, never fare arbitrage.

## Editorial direction

**Status:** reviewer_approved

**Thesis:** With five days, Naples stops being a stopover and becomes the base of a complete Campania arc — Pompeii AND Herculaneum without rushing, a properly-planned coast day, and a high-speed exit through Rome that turns the fare inversion into an open-jaw advantage.

**Reader outcome:** The reader can structure a 5-day Campania-anchored trip — city days, both ruins, the coast done right (shoulder-season-aware), and the open-jaw booking mechanics for the Rome exit.

**Voice anchor:** Amalfi overtourism lands as information, not apology; honest about what five days can and cannot hold. Name Naples' real safety risks once, specifically, and move on — no defensive reassurance register (dossier §7 tone coda).

## Flagged issues

1. **[warning]** Pricing inversion is binding (planner flag 1): the search_cache shows FCO materially cheaper than NAP from US hubs (min $194/median $339 vs. min $528/median $613 one-way, June 2026). The post must state the fare concession honestly and argue position + direct-flight availability; the open-jaw exit (in NAP, out FCO) is the structural answer. Recommendation: drafter sources fare mentions to "(Treverra search data, June 2026)" with honest-pricing framings only.
2. **[warning]** Days 3–4 lean on §2/§5 transport-and-logistics material more than §3 anchors — the coast day has no dossier anchor items of its own. Recommendation: scope the coast day to one or two towns via the Salerno-ferry route per §2/§7; do NOT endorse the three-town all-day tour (§7 names it overhyped).
3. **[warning]** Dossier §11 flag 4: MANN and Castel dell'Ovo hours/prices are thin-sourced (Lonely Planet-tier). Recommendation: drafter verifies hours/prices against official sites before publish; carry as open item to QA.
4. **[info]** Onward leg is rail (Frecciarossa to Rome, ~44 trains/day) → `flight_cta_onward: null`; single entry FlightCTA `to="NAP"` (templates §10).
5. **[info]** ETIAS: hedge as "expected in late 2026; check the official site before your trip" — €20 fee per evergreen-facts (refreshed 2026-06-07); never quote a hard launch date.
6. **[info]** Section 8 lists only planned posts (first Italy dossier) — `internal_link_candidates` empty; a Rome dossier/post is the natural future cross-link for the open-jaw exit.
7. **[info]** Target keywords carried from the planner card (no keyword CSV supplied); reviewer may refine. Slug `pending_uniqueness_check` (importer enforces).
8. **[info]** Amalfi seasonal honesty: if the reader's dates are July–August, the post says so plainly (Positano at ~4× residential population; ferries strained) and recommends late September–October as materially better (§5/§7).

## Brief (YAML)

```yaml
post_type: gateway-primer-itinerary
sub_shape: standard
title: "5 Days in Naples: The Full Campania Arc"
slug: 5-days-naples-campania-arc
destination_iata: NAP
destination_city: Naples
destination_country: Italy
destination_region: europe
related_destinations:
  - FCO
target_keywords:
  primary: "5 days in naples"
  secondary:
    - "naples and amalfi coast itinerary"
    - "campania itinerary"
    - "naples itinerary 5 days"
length_floor: 1800
voice_notes_applied: true
sections:
  - hook
  - why_naples_as_gateway
  - flight_cta_entry
  - day_1
  - day_2
  - day_3
  - day_4
  - day_5
  - onward_to_rome
  - practical_notes
flight_cta_onward: null
treverra_hook_required: true
faqs_seed:
  - "Is it cheaper to fly into Naples or Rome for a Southern Italy trip?"
  - "How many days do I need in Naples?"
  - "What's the best way to get from Naples to the Amalfi Coast?"
  - "What's the difference between Pompeii and Herculaneum — which should I visit?"
  - "How do I get from Naples airport to the city center?"
  - "How do I get from Naples to Rome?"
  - "Is Naples safe for solo travelers?"
hero_image_direction: "The Bay of Naples at golden hour from the Lungomare Caracciolo or the Posillipo terrazza: Vesuvius dominant on the horizon, Castel dell'Ovo in the middle distance, warm late light on still water. Wide framing; only worth making in the last two hours of daylight. Avoid: cruise ships in frame, midday harsh light, Positano drone shots (this is a Naples post), AI-generated images."
meta_description: "Plan 5 days in Naples and Campania: the city in depth, Pompeii or Herculaneum done right, the Amalfi Coast with eyes open, and a high-speed exit to Rome."
tags:
  - gateway
  - itinerary
  - europe
  - italy
internal_link_candidates: []
multi_destination_caveat_required: false
publication_date_visible: false
direction_status: reviewer_approved
thesis: "With five days, Naples stops being a stopover and becomes the base of a complete Campania arc — Pompeii AND Herculaneum without rushing, a properly-planned coast day, and a high-speed exit through Rome that turns the fare inversion into an open-jaw advantage."
reader_outcome: "The reader can structure a 5-day Campania-anchored trip — city days, both ruins, the coast done right, and the open-jaw booking mechanics for the Rome exit."
voice_anchor: "Honest about crowds and costs; name the real risks once and move on; the coast caveats land as information, not apology."
```

## Day structure (anchor-to-section mapping)

**Day 1 — Arrival and the historic spine.** Alibus from Capodichino (€5, ~15 min to Garibaldi, §4). Spaccanapoli walked east-to-west while the morning crowd is thin, Cappella Sansevero (book ahead; the Veiled Christ is the city's one non-negotiable), street-food first contact (sfogliatella at Attanasio near Centrale — gloss the term per Rule B). Evening: pizza, first tier — Sorbillo at opening or Da Attilio in the Quartieri.

**Day 2 — MANN and the vertical city.** MANN in the morning (2–3 hours; the dossier's underhyped call: the museum BEFORE the ruins makes Pompeii/Herculaneum legible — this framing leads the day). Pignasecca market and Quartieri Spagnoli for lunch (Maradona mural, working-class food at local prices). Funicular to Vomero late afternoon: Castel Sant'Elmo views + Certosa di San Martino (the overlooked one, §3).

**Day 3 — The coast, with eyes open.** Salerno by Trenitalia (~34 min, ~€7), ferry along the coast to Amalfi and optionally one more town — not three (§7: the all-day three-town tour is rushed; say so). Seasonal honesty up front: July–August needs pre-booked ferries and tolerance for crowds; late September–October is materially better. Per §5 the coast day sits mid-trip, never against the arrival or the onward leg.

**Day 4 — The ruins call.** Pompeii OR Herculaneum, framed as the dossier's calibrated decision: Herculaneum for most travelers (shadier, intact roofs, 1.5–3 hours, a fraction of the crowds); Pompeii if scale and the famous landmarks are the point — first train, southeast quadrant strategy. Never both in one day (§7). Circumvesuviana logistics with the honest caveats (crowding, pickpockets) + Campania Express alternative. Evening: Piazza del Plebiscito → Castel dell'Ovo waterfront at Vesuvius-silhouette light.

**Day 5 — Sanità morning, then the open-jaw exit.** Rione Sanità: Catacombe di San Gennaro via the La Paranza cooperative tour (€9, the most distinctly Neapolitan cultural experience, §7 underhyped), Palazzo dello Spagnolo. Afternoon Frecciarossa to Rome (1h08, from ~€19 booked ahead, ~44/day) — the onward section owns the open-jaw mechanics: book in-NAP/out-FCO as one open-jaw or two one-ways at purchase time; adding the Rome return later is almost always more expensive (§5).

**Anchors intentionally not in the day structure:** Procida/islands (§7 staleness caveat — not endorsed in this post); the three-town Amalfi day tour (named as the thing to avoid, not to do).

## Notes for drafter

- The fare concession appears early (the "why Naples" section): Rome is cheaper to fly into, full stop — then the routing case (position, 43 weekly US nonstops since 2024, day-one Pompeii access) and the open-jaw resolution. Do not soften the concession.
- Safety: one specific pass (Circumvesuviana pickpockets, motorbike bag-snatching, licensed white taxis only), then done. No dwelling (§7 tone coda, dossier §10 item 3).
- Rule B watch-list for this post: sfogliatella, cuoppo, pizza fritta, coperto, presepe, Circumvesuviana — inline gloss on first use or a dedicated FAQ.
- Quick-reference block at the end of each Day H2 (excluded from word count); 30–40-word answer block opening every H2 (25-word QA floor).
- Citation density: light (itinerary) — but every price/fare/hours claim carries source + year per §4.
