# Destination Research Dossier — Template

> **Purpose:** This is the input format that `post-brief-builder` consumes when constructing a brief for any post type involving a specific destination. One dossier per destination (or per concept, for `treverra-promote` posts). Brief-builder cherry-picks sections based on the requested post type — a single dossier feeds all three post types for the same destination.
>
> **How to use:** Fill in the fields below for the destination you're researching. Mark fields N/A when they genuinely don't apply (e.g., onward connections section for a destination that's almost always a final-leg destination, not a gateway). Don't pad — empty is honest, padded is misleading. Brief-builder will surface gaps.
>
> **Format:** Markdown. Keep it scannable — sub-headings for each section, short paragraphs or compact bullets where appropriate. Aim for substance over length; 1,500–2,500 words is typical for a destination dossier.
>
> **Sources:** Cite parenthetically inline `(Source name, year)` whenever a factual claim could be challenged. The dossier itself doesn't get published — it feeds the brief, which feeds the post — but inheritability of citations through the pipeline depends on you anchoring them here.

---

## 0. Metadata

- **Destination name:** _[city or concept name]_
- **IATA code:** _[primary airport, e.g., OPO. For multi-airport cities, list all and mark which is the gateway-relevant one]_
- **Country:** _[country, or N/A for concept dossiers]_
- **Region:** _[europe | north-america | south-america | asia | oceania | africa | middle-east | central-america | caribbean | central-asia]_
- **Dossier author:** _[your name or "Treverra editorial"]_
- **Dossier date:** _[YYYY-MM-DD when you wrote/last updated it]_
- **Sources reviewed:** _[short list of the 3–8 main sources you pulled from — official tourism sites, recent travel guides, transit operators, etc. This is for reviewer context, not citation.]_

---

## 1. Gateway story (required for destination dossiers)

The single most important section. This is what makes the destination a *gateway* in Treverra terms — a credible entry point to a wider trip, not a standalone destination. If you can't write a substantive gateway story for this place, the destination probably shouldn't be a gateway-primer post at all (it might still work as a `treverra-promote` example, or not at all).

**What to cover:**

- **The framing in one sentence.** "Porto is one of the cheapest ways into Portugal from North America." Or "Tallinn is the natural opening leg for a Baltic capitals trip." Or "Krakow is the value entry point to Central Europe for travelers who'd otherwise default to Vienna or Prague."
- **Why this city, not the obvious alternative.** What makes it a gateway *instead of* the more famous nearby city? Pricing? Airport accessibility? Onward-connection quality? Be specific. "Porto vs. Lisbon" isn't enough — it has to be "Porto's flights from US Tier-1 hubs run consistently $150–$300 lower than Lisbon's, and the Alfa Pendular train to Lisbon is 3 hours for ~€25–€40."
- **The trip shape it enables.** What is the typical "Porto-as-gateway" trip? "Fly in, 2–4 days in Porto, then onward to Lisbon and/or the Algarve." If there are multiple credible trip shapes, list them.
- **Who this is for.** "Flexible travelers booking 3+ weeks out, willing to take a train for the first onward leg." Honest about the audience boundary.
- **Pricing context.** What's the typical fare range from major NA hubs? What counts as a "recent low" vs. a "normal" price? Don't make up numbers — use what you know from Treverra's own data (search the product) or note ranges from public Google Flights/Skyscanner explorations. Cite where the numbers come from.

_[Write 250–500 words here.]_

---

## 2. Onward connections (required for itineraries; optional for listicles and treverra-promote)

The gateway payoff. How does someone go *from* this city to the next leg of their trip? Brief-builder pulls from this section to populate the "Onward connection" section in itinerary posts and to justify the gateway framing in listicles.

**For each plausible onward destination, cover:**

- **Mode** (train, bus, regional flight, ferry)
- **Route specifics** (operator name, route name where applicable)
- **Time** (typical journey duration)
- **Cost** (typical fare range, with source — operator's own pricing page is best)
- **Frequency** (departures per day, peak vs. off-peak)
- **Booking notes** (advance booking required? walk-up okay? specific platforms?)
- **Honest caveats** (slow days, strikes, seasonal disruptions, anything that meaningfully affects reliability)

List the 2–4 most relevant onward destinations, ranked by how often a flexible traveler would actually take that leg.

**Example structure:**

### Onward to {City A}
- Mode: ...
- Operator/route: ...
- Time: ...
- Cost: ... (Source, year)
- Frequency: ...
- Booking: ...
- Caveats: ...

### Onward to {City B}
_[same structure]_

_[Aim for 200–400 words across all onward connections.]_

---

## 3. Anchor recommendations (required for itineraries and single-destination listicles)

Specific things to do, places to eat, and neighborhoods to spend time in. These feed the day-by-day sections in itineraries and the list items in listicles.

**Format per item:**

- **Name** (the actual place / activity, named precisely)
- **Type** (sight, food, neighborhood, activity, day trip)
- **What it is, in one sentence**
- **Why it earns the spot** (what makes this worth the recommendation — be specific, not "it's a must-see")
- **Practical info** (rough cost, time required, hours if relevant, how to get there)
- **Source(s)** for any factual claim (price, hours, "the second-largest port wine cellar in the world," etc.)

**Aim for 8–12 items total**, distributed across the categories you'd expect a 3-day visit to cover:
- 3–4 sights/landmarks
- 2–3 food/drink experiences
- 1–2 neighborhoods worth wandering
- 1–2 activities (boat tour, cooking class, day hike, etc.)
- 1–2 day trips from this city

This gives brief-builder enough to populate a 3-day itinerary OR a "Top 10" listicle without inventing anything. Listicles can ask for additional items if N is large; brief-builder will flag the gap.

**Example structure (one item):**

### Item: {Name}
- Type: ...
- What: ...
- Why: ...
- Practical: ...
- Sources: ...

_[Aim for 600–900 words across all items.]_

---

## 4. Factual anchors (required for all destination dossiers)

The hard facts brief-builder and drafter will cite. These are things that aren't editorial — they're either true or false, and a reader could check them.

Cover at minimum:

- **Population** (year, source)
- **Currency + rough conversion to USD** (year, source)
- **Primary language(s)**
- **Time zone**
- **Best months to visit** (with source — usually a tourism board or weather data)
- **Airport-to-city transit** (mode, time, cost — with source)
- **Visa context for US/EU travelers** (with source — official government page where possible)
- **Any other factual claims you anticipate the post will make** (e.g., "second-largest port wine producer in the world" — anchor with a source here so drafter can cite it)

**Format:**

```
- Population: ~237,000 (2021 census, INE Portugal)
- Currency: Euro (€). 1 USD ≈ €0.92 (April 2026, XE.com)
- Languages: Portuguese (primary); English widely spoken in tourism contexts
- Time zone: WET (UTC+0) / WEST (UTC+1) summer
- Best months: May–June, September–October (Visit Porto official, 2025)
- Airport-to-city: Metro line E, ~30 minutes, €2.60 (Metro do Porto, 2026)
- Visa: US passport holders enter visa-free for stays up to 90 days under Schengen rules (US State Department, 2025)
- Other: Vila Nova de Gaia (across the Douro from Porto) holds the world's largest concentration of port wine cellars (Instituto dos Vinhos do Douro e Porto, 2024)
```

_[Aim for 200–400 words.]_

---

## 5. Practical notes (recommended; feeds the "Practical notes" section)

The applies-to-everything tips that don't fit elsewhere. Brief-builder pulls a subset of these into the post's practical notes section.

**Cover what's actually useful, not what's generic.** Don't write "be respectful of local culture" — write "tipping: round up at cafés, 5–10% at sit-down restaurants, not expected for taxis." Don't write "pack for the weather" — write "summers are hot but breezy near the water; winters are mild but rain regularly from October through March."

**Categories to consider:**
- Money (tipping norms, card vs cash, ATM availability)
- Getting around within the city
- Safety and scams (specific, not paranoid)
- Cultural notes that actually affect a traveler's day
- Language: useful phrases or "everyone in tourism speaks English"
- Seasonal patterns (festivals, closures, weather)
- Anything that specifically benefits a *gateway-style* visitor (e.g., "leave a buffer day before your onward leg if you're train-connecting — the Alfa Pendular sells out in summer")

_[Aim for 200–400 words.]_

---

## 6. FAQ-worthy questions (required)

Literal Google queries a planner would type when researching this destination. Brief-builder uses these to seed the FAQ list — drafter then polishes the wording and writes 40–80 word answers.

**Format:** A flat list of questions. Aim for 8–12 candidate questions; brief-builder picks 3–7 depending on post type.

**Quality bar:** Each question should be one a real planner would ask. Generic questions ("Is Porto worth visiting?") are less useful than specific ones ("Is 3 days enough for Porto?" or "How do I get from Porto to Lisbon by train?"). Mix general framing questions with specific logistical ones.

**Example:**

- Is 3 days enough for Porto?
- How do I get from Porto to Lisbon?
- When is the best time to visit Porto?
- Is Porto cheaper than Lisbon?
- Is Porto airport easy to navigate?
- Do I need to speak Portuguese in Porto?
- Is Porto safe for solo travelers?
- What's the best neighborhood to stay in Porto?
- Can I do a day trip to the Douro Valley from Porto?
- How much does a 3-day trip to Porto cost?

_[List 8–12 questions.]_

---

## 7. Honest caveats and counter-framing (recommended)

What might a skeptical reader push back on? What's the honest version of any claim you're making? Brief-builder uses this section to keep posts out of cliché territory and to inform comparative framing in `treverra-promote` posts.

**Cover things like:**
- Where is the gateway framing weakest? (E.g., "Porto-as-gateway works well for Portugal trips but not for broader Iberian Peninsula trips, where Madrid is usually the better entry.")
- What do tourists commonly get wrong about this destination? (E.g., "Porto is often described as 'underrated,' but it's been mainstream for ~10 years now. The framing is dated.")
- What's seasonal or time-sensitive? (E.g., "Pricing window is May–early October. Off-season is genuinely cheaper but weather is hit-or-miss.")
- What's overhyped that the post should avoid endorsing? (E.g., "The Livraria Lello bookshop is a Harry Potter pilgrimage site that charges entry and has lines around the block. Worth mentioning but not recommending without that context.")
- What's underhyped? (E.g., "Matosinhos for seafood is barely covered in English-language guides but is where locals actually eat.")

_[Aim for 200–400 words.]_

---

## 8. Internal linking candidates (optional)

If you know of existing Treverra posts (or planned posts in the editorial pipeline) that this destination's posts should link to, list them here. Brief-builder flags these for the admin reviewer to add during review.

Format: post slug + one-sentence reason for the link.

**Example:**
- `lisbon-3-day-itinerary` — natural onward link from any Porto post that covers Lisbon as the next leg
- `what-is-gateway-flying` — concept post that any gateway-primer should link to as background for skeptical readers
- `top-10-things-porto-stopover` — sibling listicle if writing the itinerary version (or vice versa)

If no candidates exist yet, leave blank or note "no current candidates — first post in this destination cluster."

---

## 9. Image direction notes (optional)

Brief-builder will write the formal `hero_image_direction` field. This section is for any specific imagery thoughts you want to surface — particular landmarks that photograph well, lighting/mood preferences, things to *avoid* (cliché shots: the Eiffel Tower with macarons, the Big Ben with red phone box, etc.).

_[Short — a few bullets is fine.]_

---

## 10. Open questions for editorial review

Anything you're unsure about and want flagged for the admin reviewer to resolve before publish. Brief-builder will surface these in the brief.

**Examples:**
- "I've seen the Alfa Pendular train priced anywhere from €25 to €45 depending on booking window. Is the range honest, or should we cite the upper end to avoid disappointment?"
- "Porto has had multiple recent changes to airport-to-city transit pricing. Verify before publish."
- "Worth checking whether Vila Nova de Gaia is treated as part of Porto for the post or as a day trip — affects how it appears in the itinerary."

---

## 11. Flagged issues (from destination-researcher)

This section is populated by the `destination-researcher` skill when it produces the dossier programmatically. Hand-authored dossiers may leave this section empty, fill it with the author's own concerns, or omit it entirely.

When skill-produced, this section surfaces three kinds of issues for downstream consumers (`editorial-planner`, `post-brief-builder`, the human reviewer) to factor in:

- **`blocker`** — required-section content is missing or template-placeholder-only. The dossier is not safe to ship to brief-builder until resolved. Should be rare under the locked construction workflow; the gate exists for safety.
- **`warning`** — quality concern that affects downstream pipeline behavior. Examples: thin Section 7 (likely will not support `treverra-promote` cards), tier mismatches on required-section claims, single-source claims on high-stakes facts, stale sources on time-sensitive content.
- **`info`** — observations the reviewer should know about but that don't block or warn. Examples: conflict reconciliations surfaced inline, Section 8 populated with planned-not-existing posts (first dossier in cluster), `research_seed` not supplied on a destination with thin English-language coverage.

A dedicated `### Treverra-promote-eligible angles surfaced` subsection inside this section enumerates gateway-related programs, mechanics, or patterns the skill identified during research that don't currently meet the dossier-support bar for `treverra-promote` cards. Each angle ships with its current dossier substance, sources cited, and a one-line note on what dossier expansion would unlock it.

**Format:**

```
1. **[severity]** {Issue description, with section reference.}
2. ...
```

If empty: `None — research output is clean.`

---

## Sub-shape notes (for non-destination dossiers)

This template is structured around destination dossiers. **For `treverra-promote` concept dossiers** (e.g., "What is gateway flying?"), the structure shifts:

- Section 1 (Gateway story) → becomes "Concept definition" — what is the concept, who coined it (if anyone), what makes it controversial or non-obvious
- Section 2 (Onward connections) → N/A
- Section 3 (Anchor recommendations) → becomes "Concrete examples" — real corridors with real numbers that illustrate the concept (e.g., "Porto vs. Lisbon at $180 vs. $400 from JFK")
- Section 4 (Factual anchors) → claims about how flight pricing works, industry stats, traveler savings data
- Section 5 (Practical notes) → "When this concept applies / when it doesn't"
- Section 6 (FAQ-worthy questions) → still required, framed around the concept
- Section 7 (Honest caveats) → critical for treverra-promote — what are the legitimate counter-arguments?
- Sections 8–10 → same as destination dossiers
- Section 11 (Flagged issues) → same as destination dossiers; populated by `destination-researcher` when skill-produced, optional otherwise. Note that concept-dossier production is hand-authored in v1 — `destination-researcher` produces gateway-style destination dossiers only. Skill-produced concept dossiers are a v2 candidate.

If you're writing a concept dossier, just adapt the headings as you go. The point is the underlying material, not the rigidity of the template.
