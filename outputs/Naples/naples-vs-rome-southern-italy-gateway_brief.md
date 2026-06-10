# Brief: Naples vs. Rome: Which Gateway for Your Southern Italy Trip?

## Summary

A `treverra-promote` (comparative, 1,800-word floor) commissioned from approved Card 07, **scoped to the airport/routing decision** (card flag option a — no Rome city-side destination content; the Rome dossier doesn't exist yet). The post runs the symmetric comparison: Rome/FCO wins fares and outbound inventory; Naples/NAP wins position for a southward trip — and resolves to a concrete framework keyed to trip shape, with open-jaw (in NAP, out FCO) as the recommendation for the core Southern Italy reader. High citation density per the promote rule; the cache's NAP and FCO rows are the post's data spine.

## Editorial direction

**Status:** reviewer_approved

**Thesis:** Rome wins fares and outbound inventory; Naples wins position for a southward trip — the honest answer is a decision framework keyed to trip shape, and for many Southern Italy travelers it resolves to open-jaw: in through Naples, out through Rome.

**Reader outcome:** The reader can run their own trip through the framework (trip anchor, nights, booking window, fare spread) and come out with a concrete airport decision rather than "it depends."

**Voice anchor:** Symmetric and concrete: the recommendation takes a position, including sending Rome-anchored readers to Rome without apology.

## Flagged issues

1. **[warning]** Scope constraint is binding: the comparison is airport/routing-level (fares, direct-flight landscape, ground position, rail link, open-jaw mechanics). The post must NOT make Rome city-side destination claims (sights, neighborhoods, hotels) — none are dossier-sourced. The Paris Card-07 QA precedent (5.5 warnings on non-dossier CDG facts) is the failure mode to avoid. Recommendation: every Rome-side claim traces to dossier §1/§2/§4/§7 or the cache.
2. **[warning]** Honest-pricing is load-bearing here: all fare figures from the Treverra search_cache (NAP min $528/median $613; FCO min $194/median $339, one-way US-origin, June 2026) cited as "(Treverra search data, June 2026)" with recent-low/median framing; cache stores one-way fares — cite as one-way explicitly. No "current price"/"live price" language.
3. **[info]** FlightCTA: one paired `<FlightCTA to="NAP"></FlightCTA>` after "What we recommend" (the Paris comparative precedent; promote CTA placement isn't fixed in templates — note in sidecar for QA tolerance).
4. **[info]** The recommendation must take a concrete position (templates §1 Type 3): open-jaw in-NAP/out-FCO for Southern-Italy-anchored trips of 7+ nights; straight FCO round-trip for Rome-and-north trips, short trips, and when the fare spread exceeds ~$300; straight NAP round-trip is the rare case (booking 4–8 weeks out with a small spread).
5. **[info]** Card 04 (5-reasons listicle) remains unapproved but adjacent (planner flag 2): this post owns the symmetric framework and the open-jaw mechanics; if 04 is later commissioned, it owns the positional reasons with the fare concession in its hook.
6. **[info]** `internal_link_candidates` empty (first Italy post). A Rome dossier later unlocks the full destination-level comparison; this post's scoping makes that a clean future companion, not a rewrite.
7. **[info]** ETIAS hedge per evergreen-facts (€20, expected late 2026; check official site). Target keywords carried from the planner card. Slug `pending_uniqueness_check`.

## Brief (YAML)

```yaml
post_type: treverra-promote
sub_shape: comparative
title: "Naples vs. Rome: Which Gateway for Your Southern Italy Trip?"
slug: naples-vs-rome-southern-italy-gateway
destination_iata: NAP
destination_city: Naples
destination_country: Italy
destination_region: europe
related_destinations:
  - FCO
target_keywords:
  primary: "naples vs rome"
  secondary:
    - "fly into naples or rome"
    - "open jaw italy"
length_floor: 1800
voice_notes_applied: true
sections:
  - hook
  - the_two_airports
  - case_for_rome_fco
  - case_for_naples_nap
  - direct_comparison
  - what_we_recommend
  - flight_cta
  - practical_notes
treverra_hook_required: true
faqs_seed:
  - "Is it cheaper to fly into Naples or Rome?"
  - "Can I fly into Naples and out of Rome on one ticket?"
  - "Are there direct flights from the US to Naples?"
  - "How do I get from Rome to Naples — is the train easy?"
  - "Which airport is better for the Amalfi Coast and Pompeii?"
  - "Is flying into Naples worth the extra cost?"
hero_image_direction: "The Bay of Naples at golden hour with Vesuvius dominant — or an aviation/transit frame that reads as a decision (departure board, aircraft at gate) if the bay shot reads too destination-specific for a comparison post. Avoid: Positano drone shots, cruise ships, AI-generated images."
meta_description: "Naples vs. Rome as your Italy gateway: Rome wins fares, Naples wins position for the south — how to decide, and when an open-jaw ticket beats both."
tags:
  - gateway
  - value-prop
  - europe
  - italy
  - airport-choice
internal_link_candidates: []
multi_destination_caveat_required: false
publication_date_visible: false
direction_status: reviewer_approved
thesis: "Rome wins fares and outbound inventory; Naples wins position for a southward trip — the honest answer is a decision framework keyed to trip shape, often resolving to open-jaw: in through Naples, out through Rome."
reader_outcome: "The reader can run their own trip through the framework and come out with a concrete airport decision rather than an it-depends answer."
voice_anchor: "Symmetric and concrete; send Rome-anchored readers to Rome without apology."
```

## Notes for drafter

- **Symmetry discipline:** the case_for_rome section is a real case (fares from $194 one-way recent low, deeper seat inventory — 176 vs. 23 cache rows, more daily transatlantic services, better last-minute resilience), not a strawman. The case_for_naples section: position (land at the trip's center of gravity; Pompeii 35 min away), the 2019–2024 US direct-flight wave (Delta JFK May 2024, AA PHL June 2024, United EWR May 2019; 43 weekly NA flights, Naples Airport official 2026), Frecciarossa as the connective tissue (1h08, ~44/day, from ~€19).
- **The decision framework (direct_comparison):** trip anchor (south vs. Rome-and-north), nights (7+ vs. fewer), booking window (4–8 weeks out vs. inside two weeks — NAP's thin inventory punishes late bookers, §7), fare spread on the reader's dates (within ~$150 → Naples logic takes over; $300+ → Rome wins, §1).
- **Open-jaw mechanics (what_we_recommend):** book as one open-jaw ticket or two one-ways at purchase time; adding a Rome return later is almost always significantly more expensive (§5). The recommendation paragraph takes the position; no "it depends" close.
- **Citation density: high** (promote rule) — every non-trivial claim sourced inline with year. Fare claims: cache only, dated, one-way-labeled.
- Rule A: "gateway" alone is fine; never "gateway thesis"/"the dossier" in body prose.
- No anecdotal opening; promote posts skip the inspire-before-instruct requirement (templates §5) — lead with the decision.
