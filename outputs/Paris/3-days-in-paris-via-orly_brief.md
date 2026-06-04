# Brief: 3 Days in Paris: Arrive Smarter Through Orly

## Summary

A `gateway-primer-itinerary` (3-day, 1,800-word floor) for value-minded first-timers, built on the Paris/ORY dossier's distinctive airport-level thesis: fly into Orly (closer, cheaper, now the low-cost hub) rather than CDG, then spend the days timing the icons and reaching the local-grain Paris that most first trips miss. One entry FlightCTA (`to="ORY"`); the onward leg south is rail-primary (TGV from central Paris), so `flight_cta_onward: null` — a single CTA, mirroring the Dublin itinerary. Main flagged items carried forward from the dossier: the ETIAS fee is contested (€7 vs €20), the USD/EUR rate wasn't freshly pulled, and several load-bearing facts are recent and fast-moving (Air France's Orly exit, Line 14, Notre-Dame's reopening) — all to be framed "as of 2026."

## Editorial direction

**Status:** reviewer_approved  <!-- approved by Josh 2026-06-02 to proceed to drafter -->>

**Thesis:** A value-minded first-timer gets a better Paris by landing at Orly — closer to the city, cheaper, and since 2026 the low-cost hub — then spending the second day past the monument queues where Parisians actually go.

**Reader outcome:** The reader can book an Orly-in, 3-day Paris trip the same evening — knowing which famous sights to time-shift, which local neighborhoods to add, and how to keep an onward leg south cheap.

**Voice anchor:** Confident and specific; owned, not hedged. No gatekeeping — most readers will see the Eiffel Tower and queue at the Louvre, and that's completely fine; the post just makes the smarter, cheaper, second-day moves easy to find.

## Flagged issues

1. **[warning]** ETIAS fee is contested in the dossier (§4/§11): €7 (older/official) vs €20 (2025 increase). Recommendation: drafter should hedge ("a small fee — check the official ETIAS site close to travel") rather than commit to a figure, and the admin should verify before publish.
2. **[warning]** USD/EUR rate not freshly sourced (dossier §11 used ~€0.90/USD). Recommendation: confirm a current rate before any price-sensitive copy publishes; keep currency mentions light.
3. **[info]** Several load-bearing facts are recent and fast-moving — Air France's Orly exit (29 March 2026), Metro Line 14's Orly extension (June 2024), Notre-Dame's reopening (Dec 2024). Recommendation: frame "as of 2026" where the claim carries weight; these are multi-sourced but they date the post.
4. **[info]** All pricing (French Bee, Transavia, TGV/Ouigo, hotel deltas) is point-in-time (Apr–Jun 2026). Recommendation: drafter must preserve "from $X (recent low)" / dated-source framing per honest-pricing rules.
5. **[info]** Narrow-thesis guardrail (dossier §7/§10.1): the gateway claim is *airport-level* (Orly vs CDG), not "Paris is a cheap way into Europe." Recommendation: the hook must own the Orly framing, not imply Paris is a bargain city.
6. **[info]** Section 8 lists only planned/cluster posts (Porto, Dublin, concept posts) — none confirmed published. Recommendation: `internal_link_candidates` left empty; admin wires cross-links when sibling posts are live.

## Brief (YAML)

```yaml
post_type: gateway-primer-itinerary
sub_shape: standard
title: "3 Days in Paris: Arrive Smarter Through Orly"
slug: 3-days-in-paris-via-orly   # pending_uniqueness_check
destination_iata: ORY
destination_city: Paris
destination_country: France
destination_region: europe
related_destinations:
  - NCE
  - MRS
  - LYS
target_keywords:
  primary: "3 days in paris"
  secondary:
    - "paris itinerary"
    - "fly into orly paris"
    - "orly vs cdg"
length_floor: 1800
voice_notes_applied: true
sections:
  - hook
  - why_paris_through_orly
  - flight_cta_entry
  - day_1
  - day_2
  - day_3
  - onward_south_of_france
  - practical_notes
treverra_hook_required: true
flight_cta_onward: null   # onward leg is rail (TGV from central Paris); one entry CTA only
faqs_seed:
  - "Should I fly into Orly or Charles de Gaulle?"
  - "How do I get from Orly Airport into central Paris?"
  - "Is 3 days enough for Paris?"
  - "When is the best time to visit Paris?"
  - "Where do locals actually eat in Paris?"
  - "How do I avoid pickpockets and scams in Paris?"
  - "Will I need an ETIAS to visit Paris in 2026?"
hero_image_direction: "The Orly-to-Paris arrival: a Metro Line 14 train at the Aéroport d'Orly platform (or doors-open), clean, modern, automated, bright. Subject-first, no people identifiable. This carries the dossier's distinctive thesis — the close, easy, low-cost front door — and is the deliberate non-Eiffel hero. Avoid generic Eiffel-Tower openers."
meta_description: "Three days in Paris, done smart: fly into Orly (closer, cheaper), time the icons, eat where locals do, and head south cheap."
tags:
  - gateway
  - itinerary
  - europe
  - france
internal_link_candidates: []
multi_destination_caveat_required: false
publication_date_visible: false
```

## Day structure (anchor-to-section mapping)

**Day 1 — Land at Orly, ease into the core.** Open on the arrival itself (Line 14, Orly→Châtelet ~25 min) to fire the Orly gateway hook concretely. Then the walkable historic core at a traveler's pace: the **Seine quais + Île de la Cité** early (Notre-Dame reopened Dec 2024; **Sainte-Chapelle** as the under-sold jewel-box), a wander through **Le Marais** (the reliable Sunday-open quarter), and a **Rue des Martyrs** graze instead of the Champs-Élysées. Light first day to absorb a red-eye.

**Day 2 — The traveler's Paris.** Lead with **Musée d'Orsay over the Louvre** (or the Louvre in bite-sized pieces on its late-night), then the local-grain neighborhoods the dossier weights heavily: **Canal Saint-Martin** (apéro on the banks) and **Belleville** (cheap, multicultural market lunch). Close on a **view-with-the-tower-in-it** — Montparnasse Tower or Arc de Triomphe at sunset — rather than the Eiffel queue. **Promenade Plantée (12th)** as an optional morning leg-stretch.

**Day 3 — A day trip, then point south.** Either **Versailles** (RER C, ~€4–€5 each way, timed palace slot) as the headline day trip, or an early **Montmartre** (before the crowds/scammers) plus **Marmottan Monet**. Close the post on the onward leg: the same rail hub that bases you in Paris sends you cheap to the **south of France** (TGV from Gare de Lyon/Montparnasse — Lyon ~2h, Marseille ~3h20, Bordeaux ~2h; booked-ahead Ouigo from €19). Rail onward → no second FlightCTA.

**Anchors intentionally not in the 3-day frame:** the full Versailles/Giverny/Fontainebleau day-trip set is left as "pick one" (it belongs to Card 05, the day-trips listicle). The Orly Transavia onward-flight option is mentioned but de-emphasized vs. rail, per dossier §5 ("if you're already in the city, the train usually wins") — the deeper onward-south treatment is Card 02's job.

## Notes for drafter

- **Own the Orly framing in the first 150 words** — name the airport, the ~25-min Line 14 ride, and the closer/cheaper/low-cost-hub angle. Do NOT imply "Paris is a cheap way into Europe" (dossier §7/§10.1 explicitly guards against this).
- **Honest-pricing:** every fare carries a date + source and "from $X (recent low)" framing. French Bee EWR→ORY one-ways "from ~$233 (April 2026)"; Transavia/TGV onward fares "from €X" with dates. No "live"/"current"/"available now" near pricing.
- **Rule A:** keep pipeline vocabulary out of body prose and FAQ answers (no "gateway thesis," "day frame," etc.) — say "the case for Orly as the way in," "a single day," etc.
- **Rule B (cultural terms):** if the draft uses *apéro* or *service compris*, gloss inline on first use (e.g., "apéro — the early-evening drink-and-snack ritual") or seed a FAQ; don't leave them unexplained.
- **Tone coda (dossier §7):** no gatekeeping. Acknowledge that most readers will land at CDG and do the icons first; the post's job is the second-day and cheaper-onward moves, not scolding.
- **Myth hygiene (dossier §7):** don't repeat "Parisians are rude," "the Eiffel Tower has the best view," or "you must do the Louvre" — the post actively reframes all three.
- **ETIAS:** hedge the fee; point readers to the official site close to travel.
