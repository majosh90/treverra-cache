# Brief: 7 Reasons to Build Your Mexico Trip Around Oaxaca

## Summary

A single-destination gateway-primer-listicle (Card 03) arguing that Oaxaca rarely wins the fare or convenience test and is still the most rewarding place to anchor a Mexico trip. The fare concession is owned in the hook (the Naples/Brussels inverted-listicle pattern); the seven reasons are experiential and positional — food, mezcal, ruins, the artisan valley, the walkable centro, the affordable-via-MEX routing, and the cultural calendar — not price claims. Floor 1,400. Reviewer should note the OAX-uncached fare-hedging requirement and the §7 tone discipline around overtourism and Día de Muertos.

## Editorial direction

**Status:** reviewer_approved

**Thesis:** Oaxaca rarely wins the fare search or the convenience test, and it is still the most rewarding place to anchor a Mexico trip — for the food, the mezcal, the Zapotec ruins, and the artisan valley, not the airfare.

**Reader outcome:** The reader can decide whether Oaxaca deserves to be the centerpiece of their Mexico trip, with the fare/convenience tradeoff stated honestly up front and seven concrete payoffs laid out.

**Voice anchor:** Owns the fare concession in the hook (no overselling the gateway); reasons are experiential and positional, not price claims; honest about boundaries.

## Flagged issues

1. **[info]** Adjacent thesis to the (un-commissioned) Card 06 MEX-vs-OAX comparative. Recommendation: keep this post experiential and positional — concede the fare/convenience point once in the hook and do NOT turn any reason into an airport-routing decision framework; that content belongs to Card 06 if it's ever commissioned.

2. **[warning]** OAX is uncached as of June 2026; any fare figure rests on WebSearch summaries, not Treverra cache data. Recommendation: hedge every fare claim ("search summaries showed fares from ~$X one-way, June 2026"; "fly cheap into Mexico City — the cache showed US→MEX from $126 one-way, June 2026") per honest-pricing rules; run kiwi-cache-enricher on OAX before publish.

3. **[warning]** §7 tone discipline. The dossier flags documented overtourism/gentrification and warns against a "discover it before it changes" framing, and warns against selling Día de Muertos as a tourist performance. Recommendation: the cultural-calendar reason (and any festival mention) must be framed as travel-timing context with the community-impact honesty from §7 — not as a product to consume.

4. **[info]** Rule B cultural terms will appear heavily (mezcal, tlayuda, tasajo, cecina, mole negro, palenque, tianguis, Guelaguetza, ofrenda). Recommendation: drafter glosses each on first use inline OR seeds a cultural FAQ; mezcal and Guelaguetza are already in faqs_seed.

5. **[info]** "Best food in Mexico" is a contested claim (§7). Recommendation: land the food reason on Oaxacan cuisine as exceptional and distinct, not on a ranking that invites argument.

## Brief (YAML)

```yaml
post_type: gateway-primer-listicle
sub_shape: single-destination
title: "7 Reasons to Build Your Mexico Trip Around Oaxaca"
slug: 7-reasons-build-mexico-trip-around-oaxaca  # pending_uniqueness_check
destination_iata: OAX
destination_city: Oaxaca
destination_country: Mexico
destination_region: north-america
related_destinations:
  - MEX
target_keywords:
  primary: "why visit oaxaca"
  secondary:
    - "is oaxaca worth visiting"
    - "reasons to visit oaxaca"
    - "is oaxaca worth it"
length_floor: 1400
voice_notes_applied: true
sections:
  - hook                      # fare concession owned here; gateway/connection reference in first 150 words
  - flight_cta_entry          # one FlightCTA after the hook, to="OAX"
  - reason_1_the_food         # Mercado 20 de Noviembre Pasillo de Humo + seven moles (§3, §4)
  - reason_2_mezcal_at_source # palenque vs. tourist-bar; Cuish/Casa Chagoya (§3)
  - reason_3_monte_alban      # Zapotec mountaintop city, UNESCO (§3, §4)
  - reason_4_artisan_valley   # Teotitlán weaving + natural dyes (§3)
  - reason_5_the_centro       # walkable colonial core, Santo Domingo, Jalatlaco/Xochimilco (§3)
  - reason_6_reachable        # affordable via MEX even without a nonstop — gateway hook reappears here (§1)
  - reason_7_cultural_calendar # Guelaguetza / Día de Muertos, framed per §7 honesty
  - practical_notes
treverra_hook_required: true
faqs_seed:
  - "Is 3 days enough for Oaxaca City?"
  - "How do I get to Oaxaca from the US?"
  - "What is mezcal, and how is it different from tequila?"
  - "When is the best time to visit Oaxaca?"
  - "Is Oaxaca safe for tourists in 2026?"
hero_image_direction: "The Mercado 20 de Noviembre Pasillo de Humo (smoke corridor) at peak lunch — charcoal grills, meat on racks, smoke hanging in the air, a comedor worker at the grill, chiaroscuro light from the covered-market ceiling. Shoot from inside the alley looking toward the grill stations; avoid the tourist-entrance angle. Carries the food-first case that opens this post. (Alternative hero if a cleaner image is needed: the Santo Domingo limestone facade at golden hour from the north end of Alcalá.)"
meta_description: "Why visit Oaxaca? Seven reasons it's worth anchoring your Mexico trip — food, mezcal, Monte Albán, and the artisan valley — even when it's not the cheapest city to reach."
tags:
  - gateway
  - listicle
  - north-america
  - mexico
internal_link_candidates: []
multi_destination_caveat_required: false
publication_date_visible: false
direction_status: reviewer_approved
thesis: "Oaxaca rarely wins the fare search or the convenience test, and it is still the most rewarding place to anchor a Mexico trip — for the food, the mezcal, the Zapotec ruins, and the artisan valley, not the airfare."
reader_outcome: "The reader can decide whether Oaxaca deserves to be the centerpiece of their Mexico trip, with the fare/convenience tradeoff stated honestly up front and seven concrete payoffs laid out."
voice_anchor: "Owns the fare concession in the hook; reasons are experiential and positional, not price claims; honest about boundaries."
```

## Notes for drafter

- **Own the concession in the hook, once.** Within the first 150 words: state plainly that Oaxaca usually doesn't win the cheapest-flight search and that most travelers connect through Mexico City — then pivot to why it's worth it anyway. This is the gateway/connection reference required by templates §5; it must reappear in the body (Reason 6 is where it lands).
- **Item count is exactly 7.** Seven H3 reasons, each opening with a 30–40 word answer block.
- **Reason 6 carries the routing case** (fly cheap into MEX, ~1h15 domestic hop on Volaris/VivaAerobús/Aeroméxico), but keep it a *reason it's reachable*, not a fare-comparison table — that's Card 06's job (flag 1).
- **Honest-pricing:** every fare figure dated + hedged; MEX cache figure ($126 one-way, June 2026) is the only cache-backed number — OAX figures are search summaries.
- **§7 discipline:** no "before it changes" framing; Día de Muertos and Guelaguetza are timing context, not products; "best food in Mexico" → "exceptional and distinct."
- **Rule A:** no pipeline vocabulary in body prose or FAQ answers.
