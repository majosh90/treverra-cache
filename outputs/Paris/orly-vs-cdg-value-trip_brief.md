# Brief: Orly vs. Charles de Gaulle: Which Paris Airport for a Value Trip?

## Summary

A `treverra-promote` **comparative** (1,800-word floor) that takes the dossier's §10.5 suggestion head-on: a symmetric, honest comparison of Paris's two main airports for a flexible, value-minded traveler, landing a concrete recommendation (Orly, with the CDG exception stated plainly). Unusually self-contained — the dossier supports *both* sides (§1/§4 for Orly's proximity, transit, low-cost shift; §7 for CDG's genuine route-choice advantage), so no peer dossier is needed. The comparison turns on three axes the dossier covers well: price, transit-to-city, and onward routing. Carries forward the dossier's contested-ETIAS and unsourced-currency warnings, and the guardrail that the gateway argument here is airport-level, not "Paris is cheap."

## Editorial direction

**Status:** reviewer_approved  <!-- approved by Josh 2026-06-02 to proceed to drafter -->

**Thesis:** For a flexible traveler willing to trade route choice for proximity and cheap onward seats, Orly is the better Paris airport — and this comparison says so plainly instead of hiding behind "it depends," while being honest that Charles de Gaulle wins when you need long-haul route choice.

**Reader outcome:** The reader can decide, before booking, which Paris airport fits their specific trip — and knows exactly what they trade away with either choice.

**Voice anchor:** Symmetric and fair to both airports, citation-dense, but it lands a real recommendation. No hedging, no gatekeeping; honest that CDG's wider network is a legitimate reason to choose it.

## Flagged issues

1. **[warning]** ETIAS fee contested (dossier §4/§11: €7 vs €20). Recommendation: if ETIAS comes up, hedge and point to the official EU site; don't commit to a figure.
2. **[warning]** USD/EUR rate not freshly sourced (dossier §11). Recommendation: keep currency mentions to as-searched fares; avoid conversion math.
3. **[info]** Fast-moving facts (Air France's 29 March 2026 Orly exit; Line 14's June 2024 extension) are load-bearing for the Orly case — frame "as of 2026."
4. **[info]** Pricing is point-in-time (French Bee, Transavia, fare bands, Apr–Jun 2026). Recommendation: high citation density per the treverra-promote rule; every fare dated and sourced.
5. **[info]** Comparative needs no peer dossier — both sides argued within the Paris/ORY dossier. The recommendation must still weigh CDG fairly (dossier §7 gives the material).
6. **[info]** A single paired FlightCTA (`to="ORY"`) is proposed in the "What we recommend" section since the recommendation lands on Orly; treverra-promote CTA placement isn't fixed in templates, so flag for QA tolerance.

## Brief (YAML)

```yaml
post_type: treverra-promote
sub_shape: comparative
title: "Orly vs. Charles de Gaulle: Which Paris Airport for a Value Trip?"
slug: orly-vs-cdg-value-trip   # pending_uniqueness_check
destination_iata: ORY          # primary comparison subject
destination_city: Paris
destination_country: France
destination_region: europe
related_destinations:
  - CDG
target_keywords:
  primary: "orly vs cdg"
  secondary:
    - "which paris airport to fly into"
    - "best paris airport"
    - "paris orly or charles de gaulle"
length_floor: 1800
voice_notes_applied: true
sections:
  - hook
  - the_two_paris_airports
  - the_case_for_orly
  - the_case_for_cdg
  - head_to_head
  - what_we_recommend
  - flight_cta_recommend   # paired <FlightCTA to="ORY"></FlightCTA> after the recommendation
  - practical_notes
treverra_hook_required: true
faqs_seed:
  - "Should I fly into Orly or Charles de Gaulle?"
  - "Is Orly closer to central Paris than CDG?"
  - "Can you fly direct from the US to Orly?"
  - "How do I get from Orly into central Paris?"
  - "Which Paris airport is cheaper?"
  - "Which airport is better for connecting onward in France or Europe?"
hero_image_direction: "A split-sensibility airport image that reads 'choice between two Paris airports' — e.g., a Metro Line 14 train at the Aéroport d'Orly platform (clean, modern, automated), the visual shorthand for the close, low-cost front door the post recommends. Subject-first, no identifiable individuals. Avoid generic Eiffel-Tower stock. NO AI-generated images."
meta_description: "Orly vs CDG: which Paris airport should you fly into? An honest comparison on price, transit time, and onward routes — with a clear recommendation."
tags:
  - gateway
  - value-prop
  - paris-airports
internal_link_candidates: []
multi_destination_caveat_required: false
publication_date_visible: false
```

## Notes for drafter

- **This is a concept/comparative post, not a destination post.** The "inspire before you instruct" rule does NOT apply — open by defining the choice, not by painting a scene. Use a definition-lead 30–40 word opener (no anecdote, no "picture this").
- **Be genuinely symmetric.** Give CDG its real due (more long-haul routes, more nonstops from more US cities, better for complex onward connections) before landing on Orly. A reader who flies from a city Orly doesn't serve should feel the post saw them.
- **Land a concrete recommendation** per the comparative spec — no "it depends" cop-out. The position: for a flexible value traveler whose flight serves Orly, Orly wins on proximity, transit simplicity, and cheap onward seats; CDG wins when route choice or a specific nonstop matters.
- **High citation density** (treverra-promote rule): every fare, transit time, distance, and the Air France/Transavia shift gets a dated parenthetical source.
- **Honest-pricing framing** throughout: "from $X (recent low)," dated snapshots; no "live"/"current"/"fly for $X."
- **Rule A:** no pipeline vocabulary in body or FAQ answers ("gateway thesis," "the brief," etc.). Say "the case for Orly," not "the gateway thesis."
- **Gateway hook** (required for promote): fire the gateway-flying framing in the first 150 words and reinforce in "What we recommend."
- **ETIAS:** hedge the fee; point to the official site.
