# Research Patterns — destination-researcher reference

> **Purpose:** Operational reference loaded by `destination-researcher` at run start. Carries the per-section query starter sets, four-tier source taxonomy, per-section tier targets, Section 7 four-question structure with canonical queries, Instagram `site:` query patterns, and the IATA inference rule.
>
> **Read order in the skill workflow:** loaded after `treverra_content_templates_v2.md` (rules) and `destination_research_dossier_template.md` (output structure), before any research begins. The skill consults this doc during research; it does not reproduce these patterns from memory.
>
> **Updateable separately from SKILL.md.** Patterns evolve as the skill encounters new destination types and source landscapes. Update this file as patterns refine; SKILL.md remains stable as the workflow contract.

---

## 1. Four-tier source taxonomy

Every source the skill consults gets classified into one of four tiers. Tier classification drives source-conflict reconciliation, weak-source flagging, and per-section tier-target compliance.

### Tier 1 — Verified / credible

Authoritative primary sources. Operator pricing pages, government publications, official statistical agencies, industry data providers with editorial standards.

**Examples encountered in the Porto fixture:**
- CP.PT (Comboios de Portugal — official rail operator)
- Metro do Porto, Porto.CARD official
- US State Department, EU EEAS (visa rules)
- INE Portugal (national statistical agency, via InvestPorto bulletin)
- FlightsFrom (industry data on airline routes)
- TAP Air Portugal official (program documentation)

**General patterns Tier 1 covers:**
- `{operator}.{tld}` for official transit/airline operator pages
- `{country}.gov` or equivalent for government sources
- National statistical agencies (INE, ONS, US Census Bureau, etc.)
- Official tourism boards (`visitporto.travel`, `lonelyplanet.com/{country}/official-resources`)
- Industry-standard data providers (FlightsFrom, OAG, IATA, ICAO)

### Tier 2 — Editorial reputation

Established travel publications and reputable secondary sources with editorial review. Multiple-author with editor oversight.

**Examples encountered in the Porto fixture:**
- Time Out Porto, Lonely Planet, Seat 61, Skift
- Rick Steves Forum (community-moderated, editor-curated)
- Euronews, The Guardian (general news with travel coverage)
- Kiplinger, Global Citizen Solutions (sector-specific reputable publications)

**General patterns Tier 2 covers:**
- Established travel publications: Time Out, Lonely Planet, Frommer's, Fodor's, Conde Nast Traveler, Condé Nast Traveler, AFAR, Travel + Leisure
- Travel-specialist publications: Seat 61 (rail), Skyscanner editorial, Skift (industry trade), The Points Guy (loyalty/aviation)
- General news with travel desks: NYT Travel, Guardian Travel, Euronews Travel, BBC Travel, FT Travel
- Sector publications: Kiplinger (consumer finance/travel), Conde Nast subsidiary brands

### Tier 3 — First-hand traveler / local writer

Individual or small-team travel blogs, food blogs, and local-writer publications. Single-author with personal voice. The texture-and-recommendation tier.

**Examples encountered in the Porto fixture:**
- Taste Porto, Oh My Porto, Portoalities (Porto-resident food/travel writers)
- Stories By Soumya, Julie Dawn Fox, Travel Curious (individual travel writers)
- Devour Tours, Cellar Tours (operator-affiliated but with editorial content)

**General patterns Tier 3 covers:**
- Named-author travel blogs (`{name}travels.com`, `{name}guide.com`)
- Local-resident food/travel blogs (`{city}alities.com`, `tasteof{city}.com`, `myhometownguide.com`)
- Small-team specialist blogs (vegan travel, slow travel, family travel)
- Personal Substack/Medium publications by named travel writers

**What Tier 3 is good for:** anchor recommendations, neighborhood texture, local-writer recommendations on which port lodge is theatrical-not-substantive, where locals actually eat, what the seasonal patterns feel like on the ground.

**What Tier 3 is not good for:** pricing claims, visa rules, official capacity figures, statistical claims (these are Tier 1/2 territory).

### Tier 4 — Trends / locally-flagged signals

Social platforms surfacing what's currently being talked about locally. Used as **trend signals**, never as factual evidence.

**Examples encountered in the Porto fixture:**
- @portosecretspots, @visitporto on Instagram

**Access pattern (canonical):** Google `site:` queries. The skill does not crawl Instagram directly. Instead:

```
site:instagram.com "{destination}" "{angle keyword}"
```

Where `{angle keyword}` varies by section research focus. Examples:

- **Section 3 anchor discovery:**
  - `site:instagram.com "porto" "travel" "hidden gems"`
  - `site:instagram.com "porto" "local food"`
  - `site:instagram.com "porto" "non-tourist"`
  - `site:instagram.com "porto" "where locals eat"`

- **Section 7 counter-framing:**
  - `site:instagram.com "porto" "tourist trap"`
  - `site:instagram.com "porto" "overrated"`
  - `site:instagram.com "porto" "skip"`

- **Section 1 gateway/itinerary patterns:**
  - `site:instagram.com "porto" "3 days"`
  - `site:instagram.com "porto" "stopover"`
  - `site:instagram.com "porto" "weekend"`

**Tier 4 citation marking (mandatory):** When Tier 4 trend signals appear in dossier content, the citation explicitly marks them as such — `(Instagram trend signal — @portosecretspots, May 2026)` — so brief-builder and QA-reviewer treat them correctly. Trend signals validate that something is being talked about; they do not validate the underlying claim.

**The `site:` operator is also useful beyond Instagram.** Once a strong Tier-2 or Tier-3 source is identified for a destination (e.g., Taste Porto, Portoalities), subsequent queries can bias toward it: `site:portoalities.com "douro valley"`, `site:tasteporto.com "matosinhos"`. This matches how the Porto fixture was researched — once the strong local sources were identified, more was pulled from them.

---

## 2. Per-section tier targets

Each dossier section has expected tier distributions. Mismatches don't block but trigger `warning` flags in `Section 11` per §4.4.

| Section | Tier 1 | Tier 2 | Tier 3 | Tier 4 | Notes |
|---|---|---|---|---|---|
| 0. Metadata | required | acceptable | rare | n/a | Population, currency, language are official-source territory. |
| 1. Gateway story | required | required | acceptable | rare | Pricing claims need Tier-1/2 anchors; gateway-vs-alternative needs aggregator data. |
| 2. Onward connections | required | required | acceptable | rare | Operator pages and industry data dominate; first-hand transit reports are color. |
| 3. Anchor recommendations | rare | acceptable | required | acceptable | First-hand and local-writer credibility is the value. Tier-1 sources literally don't produce content like this. |
| 4. Factual anchors | required | required | rare | n/a | Hard facts. Tier-3 in this section is a flag. |
| 5. Practical notes | acceptable | required | required | rare | Tipping norms, scams, seasonal patterns — Tier-2 with Tier-3 ground-truth. |
| 6. FAQ-worthy questions | n/a | n/a | n/a | n/a | Synthesis from earlier sections; no fresh sourcing required. |
| 7. Honest caveats | required | required | acceptable | acceptable | Counter-evidence research; Tier-4 trend signals on "what locals push back on" are useful. |
| 8. Internal linking candidates | n/a | n/a | n/a | n/a | Internal Treverra knowledge; no external sourcing. |
| 9. Image direction | n/a | n/a | acceptable | acceptable | Tier-3/4 inform "what photographs well"; primary content is editorial. |
| 10. Open questions | n/a | n/a | n/a | n/a | Editorial flags, not sourced claims. |

**"Rare" means worth flagging if it dominates.** Tier-3 dominance in Section 4 (factual anchors) triggers a flag. Tier-1 dominance in Section 3 (anchor recommendations) also triggers a flag — first-hand voice is missing.

---

## 3. Per-section canonical query starter sets

Each section has a canonical query set the skill works through before going freeform. The canonical set ensures consistency across destinations; freeform queries fire after, based on what the canonical results surface.

Substitute `{destination}` with the destination name (e.g., "Porto"). For multi-word destinations, use quotes: `"Buenos Aires"`. Substitute `{country}`, `{IATA}`, `{nearest_tier1_hubs}` (a list like "JFK,EWR,BOS,IAD,SEA"), and `{expensive_alternative}` (the more famous nearby city — "Lisbon" for Porto, "Vienna" for Krakow) where indicated.

### Section 1 — Gateway story

**Canonical queries:**
- `{destination} flights from {nearest_tier1_hubs} cost`
- `{destination} vs {expensive_alternative} flight prices`
- `{destination} airport arrival experience`
- `flying into {destination} cheapest`
- `{destination} as gateway to {country}`
- `{destination} airport size and connectivity`

**Pricing source (M2, 2026-06-06):** §1 fare context comes from the normalized `search_cache` (Supabase `treverra-dev`) FIRST — read the destination's and the gateway-vs-alternative's cached price summaries (min/median/high of the `results` price field). Only if the destination is uncached, fall back to the WebSearch *summaries* the canonical queries return (or warm the cache first). **Never `web_fetch` a raw aggregator page** (KAYAK/Skyscanner/Momondo/Google Flights) — the payload is ~17–32K tokens and the figures are already in the summaries/cache. See SKILL.md Step 3.

**Freeform follow-ups:** Once the cache (or canonical search summaries) surface fare figures, triangulate the gateway-vs-alternative spread across cached rows / summaries — without fetching raw aggregator HTML.

**Stop rule:** pricing context with at least 2 source-anchored data points (cache rows or search summaries) AND a specific gateway-vs-alternative comparison.

### Section 2 — Onward connections

**Canonical queries:**
- `{destination} train to {country} other cities`
- `{destination} bus connections {country}`
- `{destination} regional flights low cost`
- `{operator at destination} schedule fares`  (after Section 1 surfaces operator names)
- `{destination} airport onward flights European destinations`
- `getting from {destination} to {next likely city}`

**Freeform follow-ups:** Per onward destination: time, cost, frequency, booking notes, disruption history. Targeted queries against Seat 61 (rail), Rome2Rio (multi-modal), operator official sites.

**Stop rule:** 2–4 onward destinations covered with operator + time + cost + frequency, plus rail-disruption / known-issues sweep.

### Section 3 — Anchor recommendations

**Canonical queries:**
- `things to do in {destination}`
- `{destination} 3 days itinerary`
- `where to eat in {destination} locals`
- `{destination} neighborhoods to explore`
- `{destination} day trips from`
- `best {destination} viewpoints sunset`
- `site:instagram.com "{destination}" "hidden gems"`
- `site:instagram.com "{destination}" "non-tourist"`

**Freeform follow-ups:** Once Tier-3 local writers are identified (e.g., Taste Porto, Portoalities), `site:` queries against them for category-specific recommendations: `site:tasteporto.com seafood`, `site:portoalities.com neighborhood`. For each candidate anchor, a verification query: `{anchor name} {destination} reviews tripadvisor`.

**Stop rule:** 8–12 anchors distributed across categories: ≥3 sights, ≥2 food/drink, ≥1 neighborhood, ≥1 day trip. Each anchor has at least one source.

### Section 4 — Factual anchors

**Canonical queries:**
- `{destination} population census`
- `{destination} currency exchange rate USD`
- `{destination} time zone`
- `{destination} best time to visit`
- `{destination} airport to city center transit`
- `{country} visa requirements US passport`

**From `reference/evergreen-facts.md` (M3, 2026-06-06) — do NOT search these:** USD→EUR/GBP FX, ETIAS status/fee (€20, Q4-2026), and Schengen membership + the 90/180 rule. Read the cached file and honor its >40-day staleness guard; only search if it's stale or missing. The remaining canonical queries (population, time zone, best time, airport transit) still run live.

**Freeform follow-ups:** Per factual claim, verify against at least one Tier-1/Tier-2 source. Statistical claims about the destination (UNESCO listings, "Xth largest," industry rankings) require named sourcing.

**Stop rule:** all required fields filled with at least one Tier-1 or Tier-2 source per claim.

### Section 5 — Practical notes

**Canonical queries:**
- `{destination} tipping etiquette`
- `{country} cash vs card`
- `{destination} pickpocket scams tourists`
- `{destination} festivals annual`
- `{destination} seasonal closures`
- `{destination} language English spoken`

**Freeform follow-ups:** Targeted queries against Tier-2 / Tier-3 practical-notes sources (Portugalist, Devour Tours, country-specific consumer guides).

**Stop rule:** practical categories covered (money, getting around, safety, language, seasonal patterns).

### Section 6 — FAQ-worthy questions

**Canonical queries:**
- `{destination} most googled questions`  (if available)
- `is {destination} worth visiting`
- `how many days {destination}`
- `{destination} cheaper than {expensive_alternative}`

**Freeform follow-ups:** Section 6 is mostly synthesis from earlier sections. Each FAQ should map to a question a real planner would type — pulled from "People Also Ask" boxes in Google results, Reddit `r/travel` threads, and Tripadvisor forum question titles.

**Stop rule:** 8–12 candidate questions, mixing general framing with specific logistics.

### Section 7 — Honest caveats and counter-framing

The four-question structure with canonical queries per sub-question. Section 7 is the highest-variance section — counter-research is intrinsically harder than confirmatory research.

**Sub-question 1: Where is the framing weakest?**

Canonical queries:
- `{destination} not worth visiting`
- `{destination} disappointing`
- `{destination} overrated`
- `{destination} vs {expensive_alternative} drawbacks`
- `why skip {destination}`
- `site:reddit.com "{destination}" "disappointed"`
- `site:reddit.com "{destination}" "not worth"`

**Sub-question 2: What do tourists commonly get wrong?**

Canonical queries:
- `{destination} myths`
- `things wrong about {destination}`
- `{destination} misconceptions`
- `{landmark or anchor from §3} actually designed by`  (per anchor surfaced)
- `{landmark or anchor from §3} myth`
- `{destination} tourist mistakes`

**Sub-question 3: What's overhyped that the post should avoid endorsing?**

Canonical queries:
- `{destination} tourist traps`
- `{popular sight} overrated`
- `{popular activity} not worth it`
- `{destination} avoid`
- `site:reddit.com "{destination}" "overrated"`
- `site:instagram.com "{destination}" "tourist trap"`
- `{destination} skip`

**Sub-question 4: What's underhyped?**

Canonical queries:
- `hidden {destination}`
- `{destination} non-tourist`
- `where do locals eat in {destination}`
- `{destination} secret`
- `{destination} underrated neighborhood`
- `site:instagram.com "{destination}" "local" "hidden gems"`
- `{destination} alternative to {famous neighborhood}`

**Tone coda (required, not search-driven):** Synthesize from across Section 7 research what tone risk the post needs to navigate. Examples encountered in the Porto fixture: gatekeeping risk on traveler-vs-tourist framings, condescension risk on "underrated" reframes, moralizing risk on overtourism content. When research surfaces no specific tone risk, write one honest sentence to that effect: "No specific tone risk surfaced during research; default Treverra house voice applies."

**Stop rule:** all 4 sub-questions populated with substantive content + tone coda. Section 7 thinness numerical triggers per §4.5 fire if <3 distinct claims with sources across all four sub-questions OR 2+ sub-questions empty/tone-coda-only.

### Section 8 — Internal linking candidates

No canonical queries. Section 8 is internal Treverra knowledge synthesis — surface (a) parallel destinations the dossier mentions that could be sibling posts, (b) concept-level posts the gateway story implies (e.g., gateway flying definitional, ETIAS explainer), (c) deep-dive opportunities the dossier surfaces (e.g., a famous restaurant or program worth its own post). When no current candidates exist (first dossier in destination cluster), note this explicitly and surface in `Section 11` flagged_issues per §4.7.

### Section 9 — Image direction

**Canonical queries:**
- `{destination} most photographed landmarks`
- `{destination} sunset spots`
- `{destination} iconic views`

**Freeform follow-ups:** Cross-reference Section 3 anchors — every anchor should have at least one image direction note. Verify against the cliché-avoidance list (no Eiffel Tower with macarons, no Big Ben with red phone box, no AI-generated images per pipeline-handoff decision #14).

**Stop rule:** 4–8 image direction notes covering required-shot candidates, recommended-strong-to-have, avoid list, and captioning notes.

### Section 10 — Open questions for editorial review

No canonical queries. Section 10 captures editorial calls the skill encountered during research that don't have a single right answer — pricing-window honesty calls, time-sensitive content (ETIAS) handling, audience-boundary calls. Synthesized from the dossier's research, surfaced for the human reviewer to resolve before publish.

---

## 4. IATA inference rule

Triggered when IATA is not supplied as input. The skill runs a targeted research operation before beginning section research.

**Goal:** identify the destination's most internationally-connected commercial airport.

**Canonical queries:**
- `{destination} airport IATA code`
- `airports near {destination}`
- `{destination} international airport list`

**Source priority:**
1. FlightsFrom (definitive industry data on airline routes per airport)
2. Wikipedia destination airport pages
3. Official tourism board / airport authority pages

**Decision rule:**
- **Single dominant gateway** (e.g., Porto → OPO, Tallinn → TLL, Krakow → KRK): proceed with the inferred IATA. Surface in `Section 11` as `[info]`: `"IATA inferred as {IATA} — {airport full name}, {destination}'s most internationally-connected commercial airport per FlightsFrom (date)."`

- **Multi-airport metro** (London LHR/LGW/STN/LCY, New York JFK/LGA/EWR, Paris CDG/ORY/BVA, Tokyo NRT/HND, Moscow SVO/DME/VKO): abort. Operator must specify which IATA to anchor the dossier on.

- **Genuinely contested** (rare cases where two airports have similar international connectivity and either could plausibly be the gateway): abort with the same message.

**Abort message format:** `"IATA missing and inference ambiguous for {destination}. Multiple commercial airports serve this metro: {list}. Specify which IATA to anchor the dossier on and re-invoke."`

**Search budget cost:** 1–2 searches before section research begins. The aggregate budget targets in §4.2 (23–49 soft, 73 hard) are stated for IATA-supplied runs; IATA-missing runs add ~2 searches on top.

---

## 5. Honest-pricing language compliance

When the skill writes pricing-related content into the dossier (Section 1 fare ranges, Section 2 onward connection costs, Section 3 anchor entry fees), it follows the honest-pricing framing locked in `treverra_content_templates_v2.md` lines 103–116:

**❌ Never use:**
- "available now"
- "live price" / "live prices"
- "current price" (outside multi-destination listicle caveat contexts)
- "$X to fly there" / "fly for $X"
- "guaranteed" near pricing

**✅ Use instead:**
- "from $X (recent low)"
- "around $X based on recent searches"
- "we've seen prices as low as $X"
- "{aggregator} was showing fares from $X (date)" — with explicit source and date

Pricing language compliance in the dossier matters because contagion: if the dossier seeds forbidden phrasings, drafter has to actively fight them rather than passively avoid them. The skill writes compliant pricing language at source.

---

## 6. Cliché avoidance

The skill writes dossier content without seeding the cliché filter list from `treverra_content_templates_v2.md` lines 120–128:

- `hidden gem`
- `must-see` / `must-visit` / `must-do`
- `off the beaten path`
- `bucket list`
- `instagrammable` / `instagram-worthy`
- `world-class`
- `breathtaking` (sparingly if at all)

Note the asymmetry: queries can use these terms (`site:instagram.com "porto" "hidden gems"` is a valid trend-signal query) — but the dossier output never reproduces them. The dossier transmutes "hidden gems" trend signals into specific named recommendations with traveler-vs-tourist framing.

---

## 7. Source-conflict reconciliation rule

When sources conflict on a factual claim (Porto's population: 237K via 2021 census vs. 252K via 2024 estimate), the skill applies tier-priority with freshness override per §4.4:

1. **Default:** higher-tier source wins.
2. **Freshness override:** lower-tier source wins when the higher-tier source is materially stale (>2 years old) AND freshness matters for the claim type (pricing, visa rules, transit fares, capacity figures, business operating status).
3. **Inline reconciliation note:** when conflict survives reconciliation, note both inline rather than picking one and hiding the other. Format: `"~252K (2024 estimate, INE via Porto Economic Bulletin 2024). Older official sources cite ~237K for 2021."`

Surface reconciliations in `Section 11` as `info` flags so the reviewer knows which claims involved judgment calls.

---

## 8. Treverra-promote-eligible angle detection

During research across all sections, the skill watches for angles meeting all four criteria from §4.8:

1. Named providers or operators (TAP, Aviasales, named airlines/programs, named booking patterns).
2. Concrete numbers (savings, percentages, eligibility windows, dollar/euro amounts).
3. At least 2 sources reachable in the skill's research.
4. Gateway-related framing (cheap-entry / flexible-routing / cached-pricing thesis space, not generic travel content).

**Excludes:**
- Generic claims with no named operator ("flexible booking saves money" — too abstract).
- Single-source mentions (per source-quality criteria).
- Out-of-thesis content (generic travel hacks unrelated to gateway thinking).

When detected, the skill records the angle for surfacing in `Section 11`'s `Treverra-promote-eligible angles surfaced` subsection per the format in §4.8. The skill does NOT spend additional search budget expanding the angle to the dossier-support bar — that's the operator's call after seeing the dossier.

**Common angle types to watch for:**
- Underutilized airline programs (TAP free stopover, Lufthansa stopover, JAL/ANA stopover programs for Asian gateways).
- Multi-city / open-jaw booking patterns (when a destination's location naturally enables them).
- Cached-pricing demonstration corridors (when a destination's fare data is unusually clean for the cached-vs-live framing).
- Shared-airport / sister-city pricing patterns (gateway-equivalent airports producing different fares).

---

## 9. Pricing snapshot dating

Every pricing claim in the dossier carries an explicit date or month: `"$300–$450 (Google Flights, May 2026 snapshot)"`. The dossier's research is by definition a point-in-time view; downstream brief-builder will surface this in time-sensitive content callouts and post-drafter will inherit the dating into post copy.

The Porto dossier's Section 1 demonstrates the pattern: `"As of May 2026, KAYAK was showing Porto round-trips from Newark at $296..."` — concrete aggregator, concrete date, concrete numbers.

---

## 10. Stale-source thresholds (time-sensitive content)

Per §4.4 weak-source criterion 4, sources older than 2 years on time-sensitive content trigger a `warning` flag.

**Time-sensitive content categories:**
- Visa rules (ETIAS, Schengen updates, visa-free agreements)
- Transit fares (rail, metro, bus, taxi/rideshare)
- Opening hours (museums, attractions, restaurants)
- Business operating status (restaurants, shops, programs)
- Pricing claims (fares, accommodation rates, activity costs)
- Rail/transit disruption status (engineering works, route changes)

**Time-stable content categories** (>2 years acceptable):
- Geographic facts (population, area, elevation — though census data refreshes)
- Architectural/historical claims (UNESCO listings, building dates, founding dates)
- Cultural patterns (tipping norms, language, festivals — these shift slowly)
- Climate / seasonal patterns (multi-year averages are more stable than single-year)

When in doubt, treat as time-sensitive and flag.

---

## 11. Update log

This file is updated as research patterns refine. Major updates:

- **v1 (initial):** Locked patterns from §4.2–§4.4 and §4.6 of the destination-researcher build scope.

Future updates: append entries here with date and short rationale.
