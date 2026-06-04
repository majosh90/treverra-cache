# Brief: 3 days in Dublin — a gateway itinerary for Ireland

## Summary

A `gateway-primer-itinerary` (1,800-word floor) aimed at flexible North American travelers who want Ireland and are deciding how to spend their Dublin days. The brief encodes a focused 3-day plan that treats Dublin as the country's front door — two-to-three honest days in the city, then an onward train deeper into Ireland — and steers hard around the dossier's audited caveats (skip Temple Bar's €10 pints, do Guinness once but drink the real pint in a pub, retire the "underrated"/"hidden Dublin" framing). The onward leg is rail, so there is no second FlightCTA. Main things for the reviewer to weigh: several dossier §11 figures still need verification before publish, and the dossier's Section 10 open questions (how prominently to handle ETIAS given Ireland's exemption; how hard to push "move on from Dublin") are editorial calls left for review.

## Editorial direction

**Status:** skill_drafted

**Thesis:** Dublin is the cheapest, lowest-friction way into Ireland from North America — but it rewards travelers who give it a focused two-to-three days and then head onward by train, not those who try to stretch a small capital into a week.

**Reader outcome:** The reader can plan a focused 3-day Dublin trip the same evening — what to pre-book (Kilmainham Gaol, the Book of Kells), where to eat and drink beyond Temple Bar, and how to set up the onward train into the rest of Ireland.

**Voice anchor:** Honest and unpretentious; owned, not hedged. No gatekeeping — most readers will see Temple Bar and the Guinness Storehouse before they find Stoneybatter and a proper pub, and that's fine; the post just makes the better second day easy to find. Avoid the opposite trap too: Dublin earns its days, so no "it's only a stopover, skip it" condescension.

## Flagged issues

1. **[info]** The onward leg for this Ireland-focused itinerary is by rail (Galway/Cork/Belfast), not a flight. Per templates §1/§10, `flight_cta_onward` is `null` and there is no second FlightCTA. Recommendation: drafter emits one entry FlightCTA (`to="DUB"`) only and omits the onward CTA cleanly.
2. **[warning]** Dossier §11 carries unresolved verification items: USD→EUR rate, Dublin city-proper population, and several attraction prices (Book of Kells ~€18–26; Guinness Storehouse €26–36 dynamic). Recommendation: drafter uses honest-pricing hedging ("from €X", "around €X") and the admin verifies before publish rather than stating aging figures as fixed.
3. **[warning]** Section 7 retires the "underrated"/"hidden Dublin" framing and warns against both gatekeeping and "just a stopover" condescension; Temple Bar must be framed as the place to skip drinking in (not endorsed), and the Guinness Storehouse handled per the dossier's calibrated note (do it once for the view, but drink the real pint in a traditional pub). Recommendation: drafter follows Section 7 framing verbatim where it sharpens Section 1.
4. **[warning]** The "low-friction gateway" claim has an asterisk: there is no rail link from Dublin Airport (Airlink bus or taxi only). Recommendation: drafter states the airport transfer honestly in the why-gateway and practical-notes sections rather than implying a train.
5. **[info]** Cultural terms a first-timer may not know appear in the anchors (e.g., "trad session," "craic"). Per Rule B, drafter handles each with an inline parenthetical on first use OR a dedicated FAQ. A "What is a trad session?" cultural FAQ is a candidate if it doesn't crowd the logistics FAQs.
6. **[info]** Section 8 lists only planned posts (first in the Ireland cluster), so `internal_link_candidates` is empty. Planned future cross-links to wire when live: a Galway/Cork onward primer, a "what is gateway flying?" concept post, and an ETIAS-for-North-Americans explainer (noting Ireland's exemption).
7. **[info]** Dossier Section 10 open questions (ETIAS prominence given Ireland is non-Schengen; how hard to push the "move on from Dublin" thesis; the flexible-booker audience boundary) are reviewer calls — surfaced, not resolved here.

## Brief (YAML)

```yaml
post_type: gateway-primer-itinerary
sub_shape: null
title: "3 days in Dublin: a gateway itinerary for Ireland"
slug: 3-days-in-dublin-gateway-itinerary  # pending_uniqueness_check
destination_iata: DUB
destination_city: Dublin
destination_country: Ireland
destination_region: europe
related_destinations: []   # onward leg is rail to Galway/Cork/Belfast; no flight IATAs
target_keywords:
  primary: "3 days in dublin"
  secondary:
    - "dublin itinerary"
    - "dublin 3 day itinerary"
    - "dublin stopover"
length_floor: 1800
voice_notes_applied: true
sections:
  - hook
  - why_dublin_as_gateway
  - flight_cta_entry
  - day_1
  - day_2
  - day_3
  - onward_to_galway        # lead example for "the rest of Ireland"; rail leg
  - practical_notes
treverra_hook_required: true
flight_cta_onward: null     # onward leg is rail — no second CTA per templates §1/§10
faqs_seed:
  - "How many days do you need in Dublin?"
  - "How do I get from Dublin Airport to the city centre?"
  - "Is Temple Bar worth it?"
  - "Do US citizens need a visa or ETIAS to visit Ireland in 2026?"
  - "What's the best day trip from Dublin without a car?"
  - "Is the Guinness Storehouse worth the ticket?"
hero_image_direction: >
  The Trinity College Long Room: the two-story barrel-vaulted oak library with
  marble busts receding down the hall, warm low raking light, no visible crowds.
  Subject-first and unmistakably Dublin. Alternative hero if the Long Room isn't
  available: the Ha'penny Bridge over the Liffey at dusk. Avoid Temple Bar's red
  facade/neon, leprechaun kitsch, generic green-hills stock, and AI-generated images.
meta_description: "Plan a focused 3-day Dublin itinerary: Trinity and the Book of Kells, Kilmainham Gaol, a proper pint beyond Temple Bar, and the onward train into Ireland."
tags:
  - gateway
  - itinerary
  - europe
  - ireland
internal_link_candidates: []
multi_destination_caveat_required: false
publication_date_visible: false
```

## Day structure (anchor-to-section mapping)

**Day 1 — The old city and the literary core.** Start at **Trinity College** with a pre-booked timed slot for the **Book of Kells and the Long Room** (go early; manage expectations on the Book itself, let the Long Room be the payoff). Walk to the **National Museum of Ireland – Archaeology** on Kildare Street (free; the bog bodies and the Ór gold hoard) and wander the Georgian core (Merrion Square's painted doors). Evening: a **trad session at a traditional pub** — O'Donoghue's on Merrion Row or Kehoe's — explicitly not Temple Bar. **EPIC The Irish Emigration Museum** (Docklands) is an optional late-afternoon add if the reader has the diaspora interest.

**Day 2 — Revolution, stout, and the real northside.** Morning: **Kilmainham Gaol** (pre-booked — releases 28 days out and sells out), paired with adjacent **Phoenix Park** (the deer herd, a walk or bike). Afternoon: the **Guinness Storehouse** at nearby St James's Gate for the Gravity Bar view — framed per the dossier's calibrated note (worth doing once, but the better pint is in a real pub). Evening: cross to **Stoneybatter and Smithfield** for The Cobblestone's session and a creamier, cheaper pint among locals.

**Day 3 — Escape the city, then move on.** A coastal half-day to **Howth** by DART (the cliff-path loop and a seafood lunch) is the lead option; **Glendalough and the Wicklow Mountains** (St Kevin's Bus / day tour) is the full-day alternative for readers who'd rather have mountains than coast. The day resolves into the onward leg.

**Onward to the rest of Ireland (`onward_to_galway`).** Hand the reader off by rail — Galway (~2h30, Wild Atlantic Way and the jumping-off point for the Cliffs of Moher) as the lead example, with Cork (~2h36) and Belfast (~2h08; note the currency switch to £) as alternatives. This is the trip-leg close; no FlightCTA here.

*Light-touch Europe aside (within this section, 2–4 sentences max).* After the rail handoff, add a brief aside that Dublin doubles as one of the cheapest hops into the rest of Europe — Aer Lingus and Ryanair fly onward to dozens of European cities, and you clear US customs in Dublin on the way home. Keep it qualitative (no specific fares/times — the dossier doesn't support that depth for European routes; see drafter notes) and frame it as "if Ireland is one stop on a bigger Europe trip, Dublin works for that too." Do NOT expand it into a second onward leg or fire a second FlightCTA; this stays an aside that points toward the fuller Europe-hub story (future Card 05).

**Anchors intentionally not placed in a day:** **Portobello and the Grand Canal** is handled as a "where to base yourself / spend a relaxed evening" aside rather than a stop, since it's a neighborhood-to-stay more than a sight. **Temple Bar** appears only as the thing to skip drinking in (Section 7), not as an anchor. The Howth/Glendalough choice on Day 3 means one of the two day-trip anchors runs as the named alternative rather than the primary.

## Notes for drafter

- Fire the gateway hook in the first 150 words and reprise it in the onward section — the owned line is "Dublin is one of the cheapest, lowest-friction front doors to Ireland from North America." Don't hedge it.
- Pre-booking is load-bearing for this trip: Kilmainham Gaol and the Book of Kells both need timed tickets booked ahead. Put booking cues in the day prose and the per-day Quick reference blocks.
- Honest-pricing language only on every fare/ticket figure (no "live"/"current"/"available now"); attach a month to snapshots and lean on the §11-flagged numbers loosely until verified.
- Rule A: keep pipeline vocabulary out of the body and FAQ answers (no "gateway thesis," "hinge," etc. — "gateway" alone is fine). Rule B: gloss "trad session" and "craic" on first use or via a cultural FAQ.
- Reinforce the no-gatekeeping tone from Section 7: the better neighborhoods and pubs are presented as an easy upgrade, not a test the reader has failed.
- Europe aside (onward section): the dossier supports only a qualitative mention — carrier names (Aer Lingus, Ryanair), the breadth of onward European cities, and the US-preclearance-on-return advantage. Do NOT state specific European onward fares, times, or frequencies (the dossier has route breadth, not route depth). Keep it to 2–4 sentences, on-thesis-adjacent, and let the full Europe-hub case live in the planned Card 05 post.
