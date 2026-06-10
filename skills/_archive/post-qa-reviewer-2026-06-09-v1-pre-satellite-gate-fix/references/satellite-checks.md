# Satellite-specific check context (judgment-side)

Read this only when `frontmatter.post_type` is `satellite-day-card` or `satellite-weekend-card`. The programmatic script (Step 4) enforces all rules below; this file gives you human-readable context to phrase audit findings well.

## 4.2-sat — Satellite voice anchor in first 150 words

The satellite voice anchor reads roughly: *"you're flying into {hub} — here's why {satellite} earns a day"* (day card) or *"…earns a weekend"* (weekend card). Required vocabulary: a hub-flying framing token (`flying into`, `from {hub}`, `out of {hub}`) AND an earning-the-trip token (`earns a day`, `earns a weekend`, `worth a day`, `worth a weekend`, `day trip`, `weekend`). Both must fire inside the first 150 body words.

Failure framing: "The opening 150 words do not establish the hub-to-satellite frame. The satellite voice anchor expects both a hub-flying token (e.g. 'flying into Lisbon') and an earning-the-trip token (e.g. 'earns a day')."

## 4.3-sat — Satellite voice anchor reinforcement

The voice anchor should reappear at least once after the opening — typically in the "Back to {hub}" section or the closing paragraph. Warning (not fail) if absent.

## 4.5 — Cliché filter (stricter for satellite)

Satellite posts inherit the base cliché list and add: `hidden gem`, `tucked away`, `off the beaten path`, `quaint`. These read as travel-magazine padding and undercut the Treverra voice. Fail if any appear.

## 4.9 — FlightCTA-to-hub

The single FlightCTA in a satellite post points at the hub IATA (`to={hub_iata}`), NOT the satellite IATA. Travelers fly into the hub and travel onward by ground; pointing the CTA at the satellite IATA breaks the booking path.

## 4.10 — Image markers (satellite mode)

Day cards typically run hero-only or hero + 1–2 anchors. No `[IMAGE: section-break Day N — ...]` markers, because day cards have no Day-N H2s. Weekend cards run hero + exactly two section-break markers (one before each Day H2).

## 4.13 — Anchor count

- Day card: 4–7 H3 anchors total (single day-plan H2 section).
- Weekend card: 8–12 H3 anchors total, split across two Day-N H2s.

## 4.14 — Day-N H2 cap

- Day card: zero `Day 1` / `Day 2` H2s. The day flows under a single day-plan H2.
- Weekend card: exactly two Day-N H2s (`Day 1` + `Day 2`). NEVER `Day 3` — satellites cap at 2 nights; longer frames belong to the hub dossier.

## 4.15 — Sibling deeplink

If `brief.sibling_brief_slug` is populated, the draft must include an internal deeplink to that sibling slug, typically in the "Back to {hub}" section. Grading depends on `brief.sibling_status`:

- `published`: deeplink must be present and resolve. Fail if missing.
- `planned`: deeplink optional but encouraged. Warning if missing.
- `null`: no expectation. Skip.
