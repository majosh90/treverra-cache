# Brief: 4 Countries Under 2 Hours from Brussels by Train

## Summary

Single-destination gateway-primer-listicle (1,400 floor), N=4 exactly: Paris, Amsterdam, London, Cologne — one item per country (France, Netherlands, UK, Germany), each landing on operator, journey time, fare band, frequency, and booking caveat from dossier §2. This is the most distinctively Brussels post in the cluster: it converts the dossier's strongest section (the onward rail table) directly into the gateway argument. Hard constraint: the London item carries the UK ETA or the post cannot publish.

## Editorial direction

**Status:** reviewer_approved *(direction verbatim from reviewer-approved card `brussels-card-04`, Josh 2026-06-07)*

**Thesis:** No other Western European entry point puts four countries — France, the Netherlands, the UK, and Germany — inside a two-hour direct train ring; Brussels' real gateway payoff is measured in onward legs, not airfare.

**Reader outcome:** The reader can pick their onward country and book the specific Eurostar/ICE leg tonight — operator, journey time, fare band, frequency, and the booking caveat for each of the four.

**Voice anchor:** Concrete beats abstract — every item lands on operator, minutes, and euros, not vibes.

## Flagged issues

1. **[warning]** **UK ETA is publish-blocking content:** the London item must state inline that US (and other visa-exempt) travelers need a UK ETA (£20, valid 2 years, required since 25 Feb 2026, separate from EU ETIAS) and are refused boarding at Midi without it. Also seeded as an FAQ. Recommendation: QA verifies both placements.
2. **[warning]** Dossier flag 4 applies: the hook may not claim Brussels is the cheapest city to fly into — the rail ring IS the argument. Fare context, if used, is the §1 banded version, dated.
3. **[info]** Item count = title number = 4, fixed: Paris, Amsterdam, London, Cologne (one per country — the country count is the hook; Cologne is not a capital, so avoid "four capitals" phrasing).
4. **[info]** The Amsterdam item must carry §2's corridor caveat (periodic Belgian-Dutch engineering works have forced transfers; check SNCB before relying on a specific departure). The Cologne item carries the ICE punctuality caveat.
5. **[info]** All four fare bands are June-2026 snapshots and rail fares are bucket-priced (cheap tiers sell out weekends/holidays) — every fare framed "from €X (operator, June 2026)."
6. **[info]** §9 has no rail-specific hero; this brief uses §9 #1 (Grand Place golden hour) as the hero. Reviewer may prefer a Eurostar-at-Midi platform image at image-sourcing time — license-clear rail imagery permitting.
7. **[info]** §8 planned-only → `internal_link_candidates: []`; two Paris drafts exist in dev for future cross-linking. Slug `pending_uniqueness_check`. Keywords from the approved card.

## Brief (YAML)

```yaml
post_type: gateway-primer-listicle
sub_shape: single-destination
title: "4 Countries Under 2 Hours from Brussels by Train"
slug: 4-countries-2-hours-brussels-train
destination_iata: BRU
destination_city: Brussels
destination_country: Belgium
destination_region: europe
related_destinations:
  - CDG
  - AMS
  - LHR
  - CGN
target_keywords:
  primary: "day trips from brussels by train"
  secondary:
    - "brussels to paris train"
    - "eurostar from brussels"
length_floor: 1400
voice_notes_applied: true
sections:
  - hook
  - flight_cta_entry
  - item_1_paris_france
  - item_2_amsterdam_netherlands
  - item_3_london_uk
  - item_4_cologne_germany
  - practical_notes
treverra_hook_required: true
faqs_seed:
  - "How do I get from Brussels to Paris by train, and how much does it cost?"
  - "Do I need a UK ETA to take the Eurostar from Brussels to London?"
  - "Is Brussels-Midi station safe?"
  - "How do I get from Brussels Airport to the city centre?"
  - "Is it cheaper to fly into Brussels than Paris or Amsterdam from the US?"
hero_image_direction: "The Grand Place at golden hour per dossier §9 #1 (hero default) — though a Eurostar-at-Brussels-Midi platform image would serve this rail-led post better if a license-clear option surfaces at image-sourcing; flag for reviewer choice. Avoid: AI-generated images, grey EU-institution stock."
meta_description: "Day trips from Brussels by train go international: Paris, Amsterdam, London, and Cologne — four countries under 2 hours, with fares, times, and booking tips."
tags:
  - gateway
  - listicle
  - europe
  - belgium
internal_link_candidates: []
multi_destination_caveat_required: false
publication_date_visible: false
direction_status: reviewer_approved
thesis: "No other Western European entry point puts four countries — France, the Netherlands, the UK, and Germany — inside a two-hour direct train ring; Brussels' real gateway payoff is measured in onward legs, not airfare."
reader_outcome: "The reader can pick their onward country and book the specific Eurostar/ICE leg tonight — operator, journey time, fare band, frequency, and the booking caveat for each of the four."
voice_anchor: "Concrete beats abstract — every item lands on operator, minutes, and euros, not vibes."
```

## Notes for drafter

- **Item data, all from dossier §2 (June 2026, cite operators + date):** Paris — Eurostar, ~1h22, from €29, ~22–23/day, cheap buckets sell out Fri/Sun + French holidays. Amsterdam — Eurostar high-speed ~1h52 from €25–34 (advance as low as ~£13.79) plus cheaper walk-up IC alternative; corridor-works caveat. London — Eurostar ~1h52, from ~$42.50, UK exit/Belgian entry checks at Midi, ~90 min arrival buffer, **UK ETA inline**. Cologne — Eurostar/DB ICE ~1h50, from €12 (DB advance) to ~€22, ~6/day, pivot onward to Frankfurt/Düsseldorf; punctuality caveat.
- Each H3 item opens with a 30–40 word answer block (templates §5) carrying the time + from-fare; the gateway hook fires in the first 150 words and re-fires in practical notes.
- Practical notes carry the §5 Midi station guidance (all four legs depart from the pickpocket hotspot — buffer, don't linger, luggage hop to Central) and the book-onward-when-you-book-the-flight rule.
- The fifth FAQ ("cheaper to fly into Brussels?") must be answered honestly per flag 4: often no — the ring is the reason.
