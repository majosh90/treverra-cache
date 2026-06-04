# Treverra Content Templates — v2.1 (incl. v2.1.1 satellites + v2.1.2 Rule A/B)

> **RECONSTRUCTION (2026-05-30).** The original `treverra_content_templates_v2.1.md` was lost in a factory reset and was not in the Drive backups or the database. This file was reverse-engineered from the requirements the pipeline skills (destination-researcher, satellite-researcher, editorial-planner, post-brief-builder, post-drafter, post-polisher, post-qa-reviewer) place on it. It reproduces every rule those skills consult. **Spot-check against actual published posts** (8 are in `db-export/posts/`) and adjust thresholds if any differ from the original. Line-number references some skills cite (pricing ≈103–116, cliché ≈120–128) are approximate here.

This is the authoritative rules document for the Treverra blog content pipeline. The YAML brief schema at the **bottom** of this file is authoritative for `post-brief-builder`.

---

## 1. Post types

Five post types. Each entry: purpose · sub-shape · section archetype · voice anchor · length floor · FAQ count · anchor count.

### Type 1 — `gateway-primer-itinerary`
- **Sub-shape:** `standard` (null).
- **Purpose:** day-by-day itinerary proving a city works as a regional gateway; ends on the onward leg.
- **Sections:** `hook, why_{city}_as_gateway, flight_cta_entry, day_1, day_2, day_3, onward_to_{city}, flight_cta_onward, practical_notes`. (FAQs live in frontmatter, never as a body section.)
- **Per-day shape:** each Day H2 opens with a 30–40 word answer block, then 2–3-sentence anchor paragraphs with **bolded place names**, then a mandatory **Quick reference** logistics block at the end of each day (excluded from word counts; never place an image inside it).
- **FlightCTA:** one after "Why {city} as a gateway"; one after "Onward connection" **only if the onward leg is a flight** (rail/bus onward → `flight_cta_onward: null`, no second CTA).
- **Voice anchor:** the Treverra gateway hook (§5).
- **Length floor:** **1,800** · **FAQ:** 4–8 · day anchors driven by dossier Section 3.

### Type 2 — `gateway-primer-listicle`
- **Sub-shape (required):** `single-destination` | `multi-destination`.
- **Purpose:** Top-N list serving a gateway angle. Item count must equal the title's number exactly.
- **Sections:** hook → FlightCTA after hook → N H3 items, each a 30–40 word answer block + 2–3 paragraphs.
- **Multi-destination extras:** visible publication date in body; a **cached-snapshot caveat paragraph** immediately after the hook, before the list; CTA links to `/search` with no pre-filled `?to=`.
- **Voice anchor:** gateway hook.
- **Length floor:** single **1,400** · multi **1,800** · **FAQ:** 3–7.

### Type 3 — `treverra-promote`
- **Sub-shape (required):** `definitional` | `comparative`.
- **Purpose:** value-prop/concept posts (how gateway flying / cached pricing / Treverra works). Not a destination post.
- **Definitional:** first H2 is a definition ("What is {concept}?") with a 30–40 word answer block (do NOT open with a hook/anecdote); a fixed **"How Treverra fits" section, 300–500 words**; high citation density.
- **Comparative:** symmetric "Approach A / Approach B / direct comparison / What we recommend"; the recommendation must take a concrete position (no vague "it depends").
- **Voice anchor:** gateway hook (reinforced in "How it works"/"What we recommend").
- **Length floor:** definitional **1,200** · comparative **1,800** · **FAQ:** definitional 5–9, comparative 4–8.

### Type 4 — `satellite-day-card` (v2.1.1)
- **Sub-shape:** null.
- **Purpose:** single-day excursion to a small town orbiting a hub airport within a ~2-hour journey. The satellite carries no gateway thesis of its own — **the hub does.**
- **Sections:** `hook, why_{satellite}_from_{hub}, flight_cta_to_hub, getting_there_from_{hub}, day_plan, back_to_{hub}, practical_notes`. `day_plan` is a **single H2 holding 4–7 H3 anchors** in day-flow order (morning → meal → afternoon → evening departure). **No `Day 1/Day 2` split. No body FAQ.**
- **Voice anchor (Type 4):** "**you're flying into {hub} — here's why {satellite} earns a day.**"
- **Sibling deeplink:** fires in "Back to {hub}" when `sibling_brief_slug` is set.
- **FlightCTA:** exactly one, `to={hub_iata}` (never the satellite IATA).
- **Length floor:** **1,400** · **FAQ:** 3–7 · **anchors:** 4–7 H3.

### Type 5 — `satellite-weekend-card` (v2.1.1)
- **Sub-shape:** null.
- **Purpose:** 2-day / 1-night excursion to a satellite. **Capped at 2 nights — never 3** (3+ nights → escalate to a hub dossier).
- **Sections:** `hook, why_{satellite}_from_{hub}, flight_cta_to_hub, getting_there_from_{hub}, day_1, where_to_stay_overnight, day_2, back_to_{hub}, practical_notes`. **Exactly two `Day N` H2s (Day 1, Day 2); no Day 3.** Each Day H2 opens with a 30–40 word answer block. "Where to stay overnight" is a single paragraph, no "extending to 3 nights" language.
- **Voice anchor (Type 4):** "**you're flying into {hub} — here's why {satellite} earns a weekend.**"
- **FlightCTA:** exactly one, `to={hub_iata}`.
- **Length floor:** **1,800** · **FAQ:** 4–8 · **anchors:** 8–12 H3 total (≈4–6/day).

### Title patterns
- Itinerary: "{N} days in {City}: …" · Listicle: "{N} things to do in {City} …" / "{N} {category} in {City}".
- Treverra-promote: "What is {concept}?" (definitional) / "{A} vs. {B}: …" (comparative).
- Satellite (locked): **"A Weekend in {Satellite} from {Hub}"** / "{Satellite} in a day" / "A day trip to {Satellite} from {Hub}". The satellite locked title pattern and the "earns a day/weekend" voice-anchor phrasing are explicit **exceptions** to the Rule-A ban (§8).

---

## 2. Length policy: floors, not ceilings

These are **minimum** word counts. There is **no ceiling — do not invent one.** Brief-builder passes floors through verbatim; editorial-planner never overrides them. Quick-reference blocks and frontmatter FAQs are excluded from body word counts.

| Post type | Floor (words) |
|---|---|
| gateway-primer-itinerary | 1,800 |
| gateway-primer-listicle · single-destination | 1,400 |
| gateway-primer-listicle · multi-destination | 1,800 |
| treverra-promote · definitional | 1,200 |
| treverra-promote · comparative | 1,800 |
| satellite-day-card | 1,400 |
| satellite-weekend-card | 1,800 |

## 3. FAQ-count policy (v2.1.2 expanded)

FAQs live **only** in frontmatter `faqs[]` ({question, answer}); never a body `## FAQ` section. Answers are 40–80 words. The high end of each range grew +2 in v2.1.2 to absorb cultural-term FAQs (§7) without crowding logistics FAQs.

| Post type | FAQ count |
|---|---|
| gateway-primer-itinerary | 4–8 |
| gateway-primer-listicle | 3–7 |
| treverra-promote · definitional | 5–9 |
| treverra-promote · comparative | 4–8 |
| satellite-day-card | 3–7 |
| satellite-weekend-card | 4–8 |

---

## 4. Honest-pricing compliance  *(hard rules; regex-checkable)*

Pricing is **by definition a point-in-time view.** Every pricing claim carries an explicit date/month and source.

**Forbidden near pricing:**
- `available now`
- `live price` / `live prices`
- `current price` (allowed ONLY inside a multi-destination-listicle cached-snapshot caveat)
- `$X to fly there` / `fly for $X`
- `guaranteed` (near pricing)

**Required framings (use these):**
- `from $X (recent low)`
- `around $X based on recent searches`
- `we've seen prices as low as $X`
- `cached snapshot` / `point-in-time` (in caveat paragraphs)
- `{aggregator} was showing fares from $X ({date})` — explicit source + date.

**Source attribution & dating:**
- Parenthetical inline citations only: `(Comboios de Portugal, 2026)`, `(Google Flights, May 2026 snapshot)`. **No footnotes, no "click here."**
- Treverra's own data cited transparently: `(Treverra search data, April 2026)`.
- **Citation density by type:** itineraries light (factual claims only); listicles medium; `treverra-promote` high (every non-trivial claim sourced).
- **Multi-destination listicles** must carry a cached-snapshot caveat paragraph right after the hook (prices are cached snapshots from Treverra's flight search data as of {month, year}; reflect what we've recently seen, not what's bookable now; live prices may differ ~10%).
- **Stale-source threshold:** sources >2 years old on time-sensitive content (visa rules, fares, hours, operating status, transit) → `warning`.

## 5. Cross-template voice specs  *(hard rules)*

**The Treverra gateway hook (Types 1–3, mandatory):**
- First 150 words contain an explicit gateway / stopover / opening-leg / connecting-city / trip-leg reference (synonyms count; "vibes" do not), naming a specific onward destination or trip shape.
- **Owned, not hedged.** Bad: "Porto could perhaps be considered a kind of gateway for some travelers." Good: "Porto is one of the cheapest ways into Portugal from North America."
- The hook must **reappear at least once** in the body (itinerary → "Onward connection"; listicle → practical notes or a body item; promote → "How it works"/"What we recommend").

**Definition-lead opening (all types, mandatory):** the first sentence of the first body section is a 30–40 word answer block, liftable verbatim by an answer engine. **Forbidden openings:** "Have you ever wondered…", "Picture this…", "Imagine yourself in…", any anecdotal/scene-setting opening, any first-person framing ("When I first visited…").

**40-word answer block per H2 (mandatory):** every H2 opens with a 30–40 word answer (25-word absolute floor at QA). Listicles also need one per H3 item. Practical-notes is NOT exempt.

**Inspire before you instruct:** the opening 1–2 paragraphs establish *desirability* (sensory anchors, named places, concrete atmosphere) **before** the tactical case (fares, transit, comparisons). The 30–40 word definition-lead may carry both. Applies to destination posts; NOT to `treverra-promote`.

**Other principles:** sound like one writer; concrete beats abstract; owned beats hedged; "boring is a failure mode"; excited storyteller, not analyst; **plain language only** (reject literary phrasing like "where the math works," "pre-decide," "the day's logic is X"); **no self-reference to the post** ("this post argues," "as we'll see below," "mentioned above" are forbidden); don't apologize for the gateway thesis (state the audience boundary once); honest about boundaries. **Editorial-honesty precedence: dossier Section 7 (caveats) outranks Section 1 (gateway story) when they conflict.**

## 6. Cliché filter  *(hard rules; regex-checkable)*

These phrases must **never** appear in dossier or post output. (They MAY appear in research queries — e.g. `site:instagram.com "porto" "hidden gems"` is a valid trend-signal query — but the dossier transmutes them into specific named recommendations.)

**Base list (all post types):** `hidden gem`, `must-see`, `must-visit`, `must-do`, `off the beaten path`, `bucket list`, `instagrammable`, `instagram-worthy`. Plus `world-class` and `breathtaking` *(each allowed at most once per post, only when no plainer word fits)*. *(Reconstruction reconciliation, 2026-05-30: `world-class` was downgraded from a hard ban to allowed-once after the spot-check found it used plainly in two published itineraries — "the density of world-class sites" — matching `breathtaking`'s treatment.)*

**Stricter satellite-only additions (Type 4 only — union of drafter + QA lists):** `secret spot`, `under-the-radar`, `undiscovered`, `well-kept secret`, `tucked away`, `quaint`. (The off-radar score lives in the dossier, never in the post body.)

## 7. Rule A & Rule B  *(v2.1.2)*

### Rule A — Pipeline vocabulary forbidden in body prose + FAQ answers  *(hard fail, regex-checkable)*
Forbidden (case-insensitive, word-boundary) in draft **body prose** AND frontmatter `faqs[].answer`:
`load-bearing`/`load bearing`, `day frame`/`day-frame`, `weekend frame`/`weekend-frame`, `single-day frame`, `two-day frame`/`2-day frame`, `three-day frame`/`3-day frame`, `gateway thesis` (the word `gateway` alone is fine), `the brief`/`the dossier`/`the template` (as pipeline artifacts), `hinge` (editorial sense), `mechanic` (editorial sense), `editorial seed`/`hook seed`/`voice anchor`.

**Warning (overuse = failure):** meta uses of `framing` and `anchor` (e.g. "anchor count/set"); natural uses are fine.

**Translation table (use the right side in body prose):**

| Forbidden | Write instead |
|---|---|
| "can't be reached on a day-frame round-trip" | "can't be done in a single day" |
| "the weekend frame unlocks X" | "with a weekend you can also do X" / "an overnight gets you X" |
| "load-bearing for the weekend" | "the reason it's worth staying" |
| "earns a weekend" (body) | "is worth two days" / "rewards an overnight" |
| "the day frame works because" | "a single day works because" |
| "the gateway thesis" | "the case for {city} as a way in" |
| "this anchor [in section X]" | "this stop" / "this restaurant" / "this neighborhood" |

**Scope:** allowed in brief, dossier, drafter sidecar, QA report (internal artifacts); forbidden only in the draft body + draft FAQ answers. **Exception:** the satellite locked title pattern and voice-anchor framing.

### Rule B — Cultural-term handling  *(judgment; all post types)*
When body prose uses a culturally-specific term a first-time traveler wouldn't know (regional cuisine, architecture, festivals, religious/spiritual practice, crafts, music genres, landscape types), do ONE of:
1. **Inline parenthetical** on first use — e.g. `açorda alentejana (a coriander-and-egg bread soup)`, `azulejo (Portuguese tin-glazed tile)`, `Manueline (a late-Gothic Portuguese style of the early 1500s)`, `Fado (Portuguese melancholic vocal music)`; OR
2. **Dedicated FAQ entry** — e.g. "What is choco frito?", "What is Manueline architecture?".

QA: fail if a cultural term appears with neither treatment; warning if vague/partial. Watch-list categories: cuisine (`taberna`, `tasca`, `petisco`, `ginjinha`), architecture (`Manueline`, `azulejo`, `pombalino`), festivals (`Festa de São João`, `vindima`), music/dance (`Fado`, `flamenco`), religious (`santuário`, `romaria`), wine/drink (`vinho verde`, `moscatel`, `aguardente`), geographic (`serra`, `ria`, `montado`).

---

## 8. Satellite spec (Type 4)  *(v2.1.1)*

- **Voice anchor** replaces the gateway hook (§1, Types 4–5). Fires in the first 150 words (name the hub, frame the satellite as a leg of the hub trip) and reinforces once in "Back to {hub}." Owned, not hedged. Rationale to honor: *satellites don't carry the gateway thesis; the hub does* — reframing a satellite as a gateway dilutes the hub's thesis.
- **Sibling deeplink (§2.1 sibling-linkage rule):** target = literal `sibling_brief_slug`; href = `/blog/{sibling_brief_slug}`; fires in "Back to {hub}". E.g. "Have two days? See [a weekend in Évora](/blog/weekend-in-evora-from-lisbon)." When `sibling_brief_slug` is null, omit the sentence cleanly (no broken link, no placeholder). `sibling_status`: `planned` → unresolved deeplink graded `info`; `published` → unresolved graded `fail`; `null` → none expected. Linkage lives in **briefs only**; the dossier §0.5 `sibling_card_link_target` is never mutated.
- **`destinations[]` ordering:** primary IATA first. For satellites `destinations[0]` = hub IATA; the satellite's own IATA (if any) goes in `destinations[1]`.
- **`recommended_card_types` gating:** `[day_trip]`, `[weekend_trip]`, `[day_trip, weekend_trip]`, or `[]` (skip). Brief-builder aborts if a requested frame isn't in this list; editorial-planner emits zero cards on a skip verdict, else 1–2 (occasionally 3).
- **2-night cap; FlightCTA-to-hub; stricter cliché filter; anchor counts** — see §1, §6.
- **Dossier Section 0.5 fields** (mirror of `satellite_extension_template.md`): `hub_anchor{name,iata,country}`, `off_radar_score` (1–10) + `signals_breakdown` (editorial_article_count, guidebook_presence, instagram_hashtag_density, tripadvisor_review_velocity, composite_note), `transport_modes[]` (ordered by friction; each: operator, frequency, last_return, transfers, cost_band, booking_notes, friction_flag, source), `recommended_card_types` + `.rationale`, `season_windows[]` (name, range, effect, source), `sibling_card_link_target` (always null at research time), `skip_verdict` (null or {criterion, reason, disposition∈ skip|revisit_with_seed|escalate_to_hub_dossier}). Off-radar score is advisory, never a gate.

---

## 9. Image / figure conventions  *(v1.2)*

- **Hero lives in frontmatter:** `hero_image_marker:` (a depiction string, no `[IMAGE:]` wrapper); `og_image_marker:` defaults to `same-as-hero`. The body NEVER contains a hero figure.
- **Inline body markers:** `[IMAGE: {descriptor} — {description from dossier §9}]`, where `descriptor` begins with `section-break Day N` (itineraries / weekend cards) or `item N` (listicles); never `hero`. Em-dash is U+2014.
- **Paired Figure shortcode** (polisher output, body only) — self-closing form is **forbidden** (breaks rehype-raw):
  ```
  <Figure src="TODO" alt="…" caption="…" credit="Photo: TBD" source="" width="normal"></Figure>
  ```
  All six attributes required (`src`, `alt`, `caption`, `credit`, `source`, `width`). `width="normal"` for every body figure. `src="TODO"`, `credit="Photo: TBD"`, `source=""` are admin-filled placeholders.
- **Hero frontmatter slots** (polisher resolves marker → these): `hero_image_url` ("TODO"), `og_image_url` ("TODO"), `hero_image_alt`, `hero_image_caption`, `hero_image_credit` ("Photo: TBD").
- **Required counts:** itinerary = 1 hero + 1/day (≥4 for 3 days); listicle = 1 hero + 1/item (≥11 for a Top-10); treverra-promote = 1 hero, body markers optional; satellite day card = hero + optional 1–2; satellite weekend card = hero + exactly two section-break markers (one before each Day H2).
- **Alt text:** factual, subject-first, 8–16 words (20 max), no editorial voice. **Caption:** one sentence, location-specific, additive, 10–20 words. No AI-generated images for travel content.

## 10. FlightCTA conventions

Paired shortcode only (self-closing = production-breaking): `<FlightCTA from="ORIGIN" to="DEST"></FlightCTA>` or `<FlightCTA to="DEST"></FlightCTA>`.
- **Itinerary:** one after "Why {city} as a gateway" (`flight_cta_entry`); one after "Onward connection" only if the onward leg is a flight (else `flight_cta_onward: null`).
- **Listicle:** one after the hook; multi-destination CTA links to `/search` with no `?to=`.
- **Satellite:** exactly one, `to={hub_anchor.iata}` — never the satellite IATA (most satellites have no airport). No onward CTA.

## 11. Internal-link & anchor rules

- `internal_link_candidates` are populated from dossier Section 8; only existing posts (planned posts go to flagged_issues). Drafter emits `/blog/{slug}`; QA grades a missing candidate as **warning** (advisory).
- Listicle item count = the title number, exactly. Itinerary day anchors come from dossier Section 3 (drop weakest if over; blocker if under). Satellite anchors: day 4–7, weekend 8–12.

## 12. Tag rules

Lowercase, hyphenated, no spaces. Every post: `gateway`. Destination posts add region + country tags. Itinerary: `itinerary`. Listicle: `listicle`. Treverra-promote: `value-prop` + concept tag. Satellite: `satellite` + frame tag (`day-trip` | `weekend-trip`) + region + country + `{hub_iata_lowercased}-satellites` (e.g. `lis-satellites`).

## 13. Frontmatter contract

A finished draft/post carries (drafter writes frontmatter first; parsed by gray-matter):

**Required (missing any = hard fail at QA):** `slug`, `title`, `meta_description`, `post_type`, `sub_shape`, `length_floor`, `destinations`, `tags`, `faqs`, `hero_image_marker`.

Full set: `slug` (kebab-case, ≤60), `title`, `meta_description` (≤160, definition-lead, contains primary keyword + city; satellites contain hub + satellite + frame), `post_type`, `sub_shape` (`standard|single-destination|multi-destination|definitional|comparative|null`), `length_floor` (int), `destinations` (primary IATA first), `tags`, `faqs` ([{question, answer}], 40–80-word answers), `hero_image_marker` → resolved by polisher to `hero_image_url`/`og_image_url`/`hero_image_alt`/`hero_image_caption`/`hero_image_credit`, `og_image_marker` (default `same-as-hero`). Satellite additions: `hub_anchor`, `card_frame` (day|weekend), `sibling_slug` (=`sibling_brief_slug`, may be null).

**Body contract:** no body `# H1` (title renders from frontmatter), no body `## FAQ`, no body hero figure, no drafter-metadata footer (metadata → `{slug}_drafter_metadata.md` sidecar).

## 14. Dossier section map

Dossiers (`destination_research_dossier_template.md`) carry: 0 Metadata · 0.5 Satellite metadata (satellites only, §8) · 1 Gateway story / "satellite story" · 2 Onward connections / "transport from hub" · 3 Anchor recommendations · 4 Factual anchors · 5 Practical notes · 6 FAQ-worthy questions · 7 Honest caveats & counter-framing · 8 Internal-linking candidates · 9 Image direction · 10 Open questions · 11 Flagged issues.

---

## 15. YAML brief schema  *(authoritative — `post-brief-builder` output)*

```yaml
post_type:            # one of the five types
sub_shape:            # standard | single-destination | multi-destination | definitional | comparative | null
title:
slug:
destination_iata:     # primary IATA (hub IATA for satellites); null for definitional promote
destination_city:     # satellite name for satellites
destination_country:
destination_region:
related_destinations: []
target_keywords:
  primary:
  secondary: []
length_floor:         # verbatim from §2; never overridden
voice_notes_applied:
sections: []          # the type archetype from §1
treverra_hook_required:   # true for Types 1–3; false for satellites
faqs_seed: []         # seed count per §3 (brief level: day 3–5, weekend 4–6, etc.)
hero_image_direction:
meta_description:
tags: []
internal_link_candidates: []
multi_destination_caveat_required:   # true for multi-destination listicles
publication_date_visible:            # true for multi-destination listicles
# editorial direction / status block
direction_status:     # skill_drafted | reviewer_approved | reviewer_revised
thesis:
reader_outcome:
voice_anchor:

# --- Satellite extension (v2.1.1; present only for satellite-day-card / satellite-weekend-card) ---
hub_anchor: { name: , iata: , country: }
satellite_frame:      # day_trip | weekend_trip  (matches post_type)
transport_primary_mode: { mode: , operator: , duration: , cost_band: , source: }
season_windows: [ { name: , range: , effect: } ]
sibling_brief_slug:   # string | null (set by brief-builder Step 11.5)
sibling_status:       # planned | published | null
dossier_signals: { off_radar_score: }
treverra_hook_required: false
satellite_voice_anchor_required: true
```

Notes: `destinations[]` in the finished post frontmatter is primary-IATA-first (hub first for satellites). `treverra-promote` briefs may carry null destination fields (definitional) or comparison subjects (comparative).
