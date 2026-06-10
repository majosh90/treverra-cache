# Editorial planner cards: Ripoll (satellite of Barcelona)

## Summary

1 card produced — a single `satellite-day-card` for Ripoll orbiting Barcelona (BCN). `recommended_card_types: [day_trip]` authorizes the day frame only; the weekend frame is explicitly deferred in Section 0.5 pending R3 restoration and editorial traction on the Ripoll–Vic Romanesque-route pairing. The card's draw is specific and narrow: Santa Maria de Ripoll's 12th-century "Bible in stone" portal and Catalan founding-history context, positioned for the history-engaged traveler who has already experienced Barcelona's MNAC Romanesque hall and wants the upstream source. Two load-bearing operational flags carry from dossier Section 11: the R3 Rodalies line is suspended until ~January 2027 (primary transport is the direct Teisa bus, 3×/day), and the exact last-return time from Ripoll is not confirmed in the dossier and must be pulled from teisa-bus.com before drafting.

---

## Planner-level flagged issues

1. **[warning]** R3 Rodalies suspension (until ~January 2027) makes the Teisa bus the operative primary transport. The card's transport framing must be dated ("as of [month/year]"), bus-first, and include an explicit post-January 2027 revisit flag noting that rail restoration may warrant reclassification to `[day_trip, weekend_trip]` and a new planner run. Recommendation: brief-builder must pull the confirmed Teisa morning departure and last-return time from teisa-bus.com before drafting; drafter must include the exact last-return time in the post's practical notes as a hard constraint — missing the last bus strands the traveler in a small town with no reliable fallback.

2. **[warning]** Last-return time from Ripoll is not confirmed in the dossier (Section 0.5 transport_modes explicitly flags this). The exact evening departure time from Ripoll changes seasonally and is load-bearing for the day frame. Recommendation: do not commission the brief until the confirmed Teisa timetable has been reviewed; include the current last-return time verbatim in the brief's transport_primary_mode block.

3. **[info]** Off-radar score 8/10 and thin English-language coverage mean the post's SEO competition will be low but so will baseline search demand. Differentiation must come from precise draw-naming (the "Bible in stone" portal, Catalan founding-history) rather than novelty framing. Recommendation: the card's thesis and post opening should name the specific Romanesque draw — not lead with "off the beaten path" framing — and state the audience boundary explicitly once (Romanesque / Catalan-history interest) without apologizing for it.

4. **[info]** Borderline draw-for-distance acknowledged in dossier §11. The portal and monastery can be fully visited in 2–3 hours; the round-trip transit (Teisa bus) adds ~3 hours. The Section 7 honest-framing makes the case that this is proportionate for the intended audience (comparable to Paris–Chartres for cathedral-goers), and that case is the card's editorial spine. Recommendation: reviewer should confirm the audience framing is explicit enough in the brief's thesis before commissioning.

5. **[info]** No Barcelona hub dossier exists yet. The satellite voice anchor ("you're flying into Barcelona") references a hub with no existing Treverra hub post. The FlightCTA `to=BCN` and Section 8's internal-link candidates (Vic, Girona) are the available links at commission time. Recommendation: note in brief-builder run that `barcelona_hub_brief_slug` is null; Vic card (same dossier batch) is the most natural internal sibling link once commissioned.

---

## Cards

### Card 01: A Day Trip to Ripoll from Barcelona: the "Bible in Stone" Portal and the Origins of Catalonia

```yaml
card_id: ripoll_satellite-card-01
proposed_title: "A Day Trip to Ripoll from Barcelona: the \"Bible in Stone\" Portal and the Origins of Catalonia"
proposed_slug: day-trip-ripoll-from-barcelona-romanesque-portal
post_type: satellite-day-card
sub_shape: null
thesis: "Santa Maria de Ripoll's 12th-century carved portal — the \"Bible in stone\" — is one of the great works of European Romanesque sculpture and the founding burial site of the Catalan nation, standing 90 minutes from Barcelona on a direct bus with no equivalent anywhere in the city."
reader_outcome: "The reader can decide whether Ripoll earns a day from their Barcelona itinerary, understand the one reliable transport option (Teisa bus, 3×/day, ~1h30), plan a timed programme around the monastery's midday closure, and know exactly which audience this trip is built for."
voice_anchor: "you're flying into Barcelona — here's why Ripoll earns a day"
gateway_thesis_seed: "you're flying into Barcelona — here's why Ripoll earns a day for the history-engaged traveler who wants the origin site behind the MNAC's Romanesque collection, standing in carved stone 90 minutes from the city"
dossier_sections_leaned_on: [0, 0.5, 1, 2, 3, 4, 6]
target_keywords_proposed:
  - "day trip to Ripoll from Barcelona"
  - "Santa Maria de Ripoll monastery"
  - "Ripoll Romanesque portal"
length_floor_proposed: 1400
opportunity_estimate: null
commercial_relevance_notes: "Search demand for this specific keyword cluster is likely low — Ripoll is materially underrepresented in English-language travel media (off-radar score 8/10), and the primary draw (Romanesque architecture, Catalan history) is a narrow interest category. The upside is minimal SEO competition; the strategic value to Treverra is cluster-building in the Catalonia-beyond-Barcelona satellite set and authentic positioning for a history-engaged audience that trusts specific over popular."
dependencies: []
dossier_dependency: null
sibling_card_id: null
direction_status: reviewer_approved
flagged_issues:
  - severity: blocker
    description: "Exact Teisa bus last-return time from Ripoll not confirmed in the dossier. The 3-per-day schedule makes the last departure from Ripoll the single most operationally critical piece of information in the post. Publishing without a confirmed, dated time risks stranding readers."
    recommendation: "Pull the confirmed current Teisa timetable from teisa-bus.com (or +34 972 201 896) before brief-building and include the exact last-return time in the brief's transport_primary_mode block. Drafter must include it verbatim in practical notes with an explicit 'as of [month, year]' date."
  - severity: warning
    description: "R3 Rodalies suspension until ~January 2027 means the transport section is a point-in-time framing that will be materially wrong if the post is drafted after restoration. The Teisa bus must be framed as the current primary option with explicit dating and a revisit note."
    recommendation: "Add 'Transport accurate as of [month, year]; check rodalies.gencat.cat for R3 restoration updates — if the line has restored, rail becomes the primary option and this section should be updated' to the post's practical notes or Getting There section. Brief-builder should flag this in the brief's open_questions block."
  - severity: warning
    description: "Teisa bus pricing (€18–23 one way) is from Rome2Rio aggregation (June 2026), not a direct Teisa operator source. Honest-pricing rules (templates §4) require a directly sourced price with explicit date."
    recommendation: "Drafter must replace the Rome2Rio estimate with a direct Teisa price pulled from teisa-bus.com at draft time, cited as '(Teisa, [month year])' per honest-pricing conventions."
  - severity: info
    description: "Monastery midday closure (13:30–15:30 weekdays; Sunday open 10:00–14:00 only) requires the post's day-plan to be timed explicitly — arriving after 11:30 on a weekday risks losing the morning window."
    recommendation: "Day-plan section must include the midday closure logic: arrive by 10:30 for full pre-closure monastery visit, lunch in town during 13:30–15:30 break, Farga Palau / Ethnographic Museum in the afternoon. Sunday logistics caveat should note the compressed 4-hour window."
  - severity: info
    description: "Teisa bus pricing and exact timetable should be re-verified at brief-builder time regardless of what the dossier carries — these are seasonally variable and the post will be read by travelers planning real trips."
    recommendation: "Flag in brief open_questions: 'Verify current Teisa departure times (morning from Barcelona, last return from Ripoll) and current one-way price at teisa-bus.com before drafting.'"
  - severity: info
    description: "No Barcelona hub dossier exists yet. Internal linking to the hub is limited to the FlightCTA (to=BCN) and sibling satellites (Vic, Girona). Vic satellite dossier produced in the same batch — natural link candidate once a Vic card is commissioned."
    recommendation: "Brief-builder should note sibling_brief_slug will be null at commission time; include Vic as an internal_link_candidate (planned, not published) if the Vic card is approved in the same commissioning batch."
```

**Rationale.** The card is built on a specific and unambiguous draw: Santa Maria de Ripoll's 12th-century carved portal ("the Bible in stone") is one of the major works of European Romanesque sculpture and the founding burial site of the Catalan comital line — two anchors with no equivalent anywhere in Barcelona. Dossier Section 1 ("The satellite story") establishes the case in precise historical terms; Section 3's seven anchors support a full day programme (monastery portalada + cloister + countal tombs → midday break → Farga Palau + Ethnographic Museum, with the Mercadal del Comte Guifré as a seasonal enhancement in early August). Section 7's honest counter-framing — "this is for the traveler whose interest in Romanesque architecture goes beyond the MNAC" — gives the card its tone spine: name the audience specifically, state the transit cost honestly, and don't apologize. The card's single load-bearing operational constraint is the Teisa bus's 3-per-day schedule and the unconfirmed last-return time; both are flagged as blockers that must be resolved at brief-builder time before commissioning.

---

## Angles surfaced but not commission-ready

None — the dossier is satellite-scoped and the single authorized card type (`day_trip`) is produced above. No treverra-promote angles surfaced with sufficient dossier support. The weekend-frame angle is documented in Section 0.5 `recommended_card_types.rationale` as a revisit candidate post-R3 restoration (target: January 2027 or later); it is not commission-ready under current conditions.
