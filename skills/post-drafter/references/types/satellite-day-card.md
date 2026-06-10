# Drafter notes — satellite-day-card


A single-day frame for a satellite town/city orbiting a hub airport. The body opens with prose (no `# H1`); the satellite voice anchor fires in the first 150 words ("you're flying into {hub} — here's why {satellite} earns a day").

**Section archetype** (from brief, mirrors templates v2.1.1 Type 4):

1. **Hook** (1–2 paragraphs). Definition-lead. Sensory anchor + voice anchor in the opening sentence pair. Atmospheric AND definitional per the Inspire-before-you-instruct rule.
2. **Why {satellite} from {hub}** (short, 1–2 paragraphs). The earning-the-trip rationale from dossier Section 1 — specifically, what the satellite offers that the hub doesn't. Pull from `dossier §0.5` hub-uniqueness analysis when available.
3. **FlightCTA** (paired form, `to={hub_iata}`). One CTA, immediately after the hook. NOT pointed at the satellite IATA.
4. **Getting there from {hub}** (1 section). Primary transport mode (from `brief.transport_primary_mode`): operator, duration, frequency, cost band with date, booking notes. Alternative modes mentioned briefly. The dossier's `transport_modes[0]` is the entry to lean on.
5. **The day plan** (the bulk of the post, single H2). 4–7 H3 anchors in natural day-flow ordering: morning → mid-day meal → afternoon → evening departure prep. Each H3 opens with a 40-word answer block, then 2–3 paragraphs of detail. **NO `Day 1` / `Day 2` H2 split** — day cards use a single day-plan H2.
6. **Back to {hub}** (short, 1 paragraph). Return logistics — last transport, timing margin. The voice anchor reinforces here. **Sibling deeplink fires here when `brief.sibling_brief_slug` is populated.**
7. **Practical day-frame notes** (short). Last-transport-back timing, meal pacing, what to bring, weather windows from `brief.season_windows`.

**Frontmatter additions** (beyond the standard contract): `hub_anchor` (passed through from brief), `card_frame: day` (passed through), `sibling_slug` (= `brief.sibling_brief_slug`, may be null).

**Image markers (v1.2.1 — raised density; satellite posts sell an excursion, so visuals carry the inspiration):** one `hero_image_marker:` in frontmatter (no body hero figure per Phase G). Target **3–5 images total per post including the hero** → **2–4 body `[IMAGE: item N — ...]` markers** (minimum 2) placed under the strongest day-plan anchor H3s. No `[IMAGE: section-break Day N — ...]` markers since there are no Day N sections — use `item N` descriptors. Choose landmark/activity anchors with abundant license-clear stock on Unsplash/Pexels (monuments, old-town streetscapes, markets, signature dishes, castles); skip niche interiors, small museums, and specific named venues where stock is thin. Pull depictions from dossier §9 (required + recommended images) and honor the §9 avoid-list.

FAQ count: 3–7 (frontmatter). v2.1.2: expanded from 3–5 per Rule B.

Length floor: 1,400 words.
