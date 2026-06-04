# Drafter notes — satellite-weekend-card


A two-day-frame for a satellite town/city. **Capped at 2 nights** — never 3, since 3+ nights is hub-dossier territory. The body opens with prose (no `# H1`); the satellite voice anchor fires in the first 150 words ("you're flying into {hub} — here's why {satellite} earns a weekend").

**Section archetype** (from brief, mirrors templates v2.1.1 Type 4):

1. **Hook** (1–2 paragraphs). Same shape as day card but with the weekend framing.
2. **Why {satellite} from {hub}** (short, 1–2 paragraphs). Why the satellite earns a full weekend specifically — what overnight unlocks that a day frame can't reach. Pull from dossier Section 1.
3. **FlightCTA** (paired form, `to={hub_iata}`). One CTA after the hook.
4. **Getting there from {hub}** (1 section). Same as day card.
5. **Day 1** (H2). 4–6 H3 anchors, ordered by day flow. Concludes at the overnight pivot.
6. **Where to stay overnight** (1 paragraph). Lodging guidance per dossier Section 3. Capped at 2 nights — acknowledge the cap structurally; NO "consider extending to 3 nights" language.
7. **Day 2** (H2). 4–6 H3 anchors, ordered by day flow.
8. **Back to {hub}** (short, 1 paragraph). Return logistics. Voice anchor reinforces. **Sibling deeplink fires here when `brief.sibling_brief_slug` is populated.**
9. **Practical weekend notes** (short). Check-out timing, last-transport timing, seasonal closures.

**Body structure constraints:**
- Exactly two `Day N` H2 sections. NO `Day 3`.
- 8–12 H3 anchors total across both days.
- Each Day H2 opens with a 40-word answer block summarizing the day's shape.

**Image markers:** one `hero_image_marker:` in frontmatter (no body hero figure); one `[IMAGE: section-break Day 1 — ...]` before the Day 1 H2 and one `[IMAGE: section-break Day 2 — ...]` before the Day 2 H2 (mirrors itinerary placement, capped at 2 day-images).

FAQ count: 4–8 (frontmatter). v2.1.2: expanded from 4–6 per Rule B.

Length floor: 1,800 words.

