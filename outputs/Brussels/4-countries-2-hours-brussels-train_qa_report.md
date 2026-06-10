# QA Report: 4 Countries Under 2 Hours from Brussels by Train

## Verdict

**pass-with-warnings**

Zero fail-level findings. The publish-blocking UK ETA content is present in both required placements (London item inline + FAQ 2), the hook holds the brief's fare concession (no cheapest-to-fly-into claim; the rail ring carries the argument), all four fares are dated June-2026 with operator sources, and the image slots are fully filled. Three warnings merit reviewer attention: (1) the primary keyword "day trips from brussels by train" appears only once, in the first 200 words, and never again in the body (6.10); (2) the Cologne item's return-options / morning-departures guidance is an editorial inference beyond the dossier's explicit facts — the drafter flagged it too (5.5); (3) the Cologne figure caption runs 22 words, over the templates §9 cap of 20 (image conventions).

## Programmatic gate

Script: `qa_programmatic_gate_v2.py --draft 4-countries-2-hours-brussels-train_draft_polished.md --brief 4-countries-2-hours-brussels-train_brief.md --stage publish-ready`

| Check | Result | Evidence |
|---|---|---|
| 4.1 Length floor | pass | 1,451 words (floor: 1,400, delta: +51) |
| 4.2 Treverra gateway hook in first 150 words | pass | matched tokens: ['opening leg'] — "Fly into Brussels as the opening leg of a Western Europe trip" |
| 4.2-sat Satellite voice anchor in first 150 words | n/a | non-satellite post type |
| 4.3 Treverra gateway hook reinforcement | pass | 2 matches outside first 150 words: {'gateway': 1, 'entry': 1}; hook re-fires in practical notes ("makes this gateway pay off, because the savings live in the onward legs, not the airfare") per brief |
| 4.3-sat Satellite voice anchor reinforcement in body | n/a | non-satellite post type |
| 4.4 Per-H2 answer blocks | pass | 1 H2 checked by script ("Practical notes", 40-word opener); the four listicle H3 items were verified manually — all open with 33–37-word answer blocks carrying time + from-fare (see detail table) |
| 4.5 Cliché filter | pass | no forbidden phrases found; `world-class`/`breathtaking` absent |
| 4.6 Honest pricing language | pass | no forbidden pricing phrases; every fare framed "from €X (operator, June 2026)" per brief flag 5 |
| 4.7 Brief's notes-for-drafter forbidden phrases | pass | all brief-forbidden phrases absent; no "four capitals" phrasing (brief flag 3 — Cologne is not a capital; draft uses "four countries" throughout) |
| 4.8 Source attribution format | info | 3 sentences flagged as candidates for reviewer (heuristic, info-only): the Paris security-flow timing sentence, the ETIAS parenthetical sentence, the 90-minute London buffer sentence — all three are dossier-traceable (§2); no action expected |
| 4.9 FlightCTA placement | pass | 1 paired + 0 self-closing (expected: 1); to= values: ['BRU']; placed after the hook, before item 1, per listicle archetype |
| 4.10 Image handling | pass | mode: polished/publish-ready; 0 unresolved markers; 4 body figures (4 open / 4 close, one per item = title number); hero URL/alt/caption/credit all filled; no TODO or "Photo: TBD" remaining |
| 4.11 Multi-destination listicle constraints | n/a | single-destination listicle (`multi_destination_caveat_required: false`, `publication_date_visible: false`) |
| 4.12 Frontmatter readiness | pass | 0 findings; all required keys present |
| 4.13 Satellite anchor count | n/a | non-satellite post type |
| 4.14 Satellite Day-N structural cap | n/a | non-satellite post type |
| 4.15 Sibling deeplink resolution | n/a | non-satellite post type |
| 4.16 Pipeline vocabulary forbidden (Rule A) | pass | no pipeline vocabulary detected in body or FAQ answers |

### Per-H2 answer block detail

| H2 / H3 | Opener word count | Verdict |
|---|---|---|
| ### 1. Paris, France — 1h22 by Eurostar | 34 | pass |
| ### 2. Amsterdam, Netherlands — 1h52 by Eurostar | 35 | pass |
| ### 3. London, UK — 1h52 by Eurostar, ETA in hand | 37 | pass |
| ### 4. Cologne, Germany — 1h50 by Eurostar or ICE | 33 | pass |
| ## Practical notes | 40 | pass |

H3 item count: 4 — equals the title number exactly (Paris, Amsterdam, London, Cologne; one per country), per brief flag 3.

## Judgment gate

### 5.1 Inspire before you instruct
**pass** — All three rubric legs pass: sensory anchors pass ("gilded guildhalls, glass-roofed arcades, and Art Nouveau stairwells"; "a paper cone of frites"; "first light"-adjacent Grand Place timing), named places pass (Brussels-Midi, Grand Place, Paris, Amsterdam, London, Cologne in paragraph 1), ordering pass (the guildhalls/arcades/stairwells clause lands before the first tactical detail of train times). The opening sentence is also a 37-word liftable answer block with no forbidden anecdotal opening.

### 5.2 Thesis adherence
**pass** — The post argues the brief's exact thesis (four countries inside a two-hour direct train ring; payoff measured in onward legs, not airfare) in the hook, sustains it through all four items, and re-states it in practical notes ("the savings live in the onward legs, not the airfare"). The brief's editorial spine held: paragraph 2 explicitly concedes "Brussels is not reliably the cheapest European city to fly into" with the dated Going.com citation (brief flag 2 / dossier flag 4 satisfied — no cheapest-airfare claim anywhere, including FAQ 5, which answers "Often, no"). Reader outcome enabled: each item delivers operator, journey time, fare band, frequency, and the booking caveat — a reader can book any of the four legs tonight. `direction_status: reviewer_approved`, audited strictly; no misses.

### 5.3 Voice consistency
**info** — Voice matches the anchor ("concrete beats abstract — operator, minutes, and euros, not vibes") in every item: each H3 answer block carries operator + minutes + from-fare, and claims are owned, not hedged. No sections slip.

### 5.4 Filler density
**info** — Filler is essentially absent; no transitional-phrase chains, no three-sentence runs without a concrete detail, no vague universalist sentences. The "thing to check" closer repeats as a deliberate structural device across the four items, not as repeated content.

### 5.5 Source traceability
**warning** — One finding. All fares, times, frequencies, caveats, ETA details, station logistics, airport-train figures, and safety guidance trace cleanly to dossier §1/§2/§4/§5. The exception: the Cologne item's "check the return options before treating Cologne as a day trip, because the gaps between trains are long" and "it's also the leg where a missed train costs the most, which favors the morning departures" is an editorial inference from the dossier's ~6 connections/day figure — the dossier gives no last-train time or gap data for this corridor. The drafter flagged this itself (sidecar concern 5). It is a reasonable derivation, not an invented fact, hence warning rather than fail; reviewer should confirm or soften.

### 5.6 Tone failures
**pass** — No gatekeeping, no overpromising, no hedged claims that should be owned. The gateway-thesis boundary is stated honestly and is not apologized for repeatedly: once in the hook (per the brief's required concession) and once as an item-specific boundary in the Paris item ("if Paris is the only city you want, fly there directly" — dossier §1 "Who this is for"). Both are dossier-mandated honesty, not apologetic disclaimers.

### 5.7 FAQ quality
**pass** — All 5 FAQ answers fall in the 40–80 word range (approx. 60 / 70 / 70 / 65 / 70), all are specific (logistics, documents, safety, transfer, honest fare comparison), none generic. FAQ 5 answers the cheaper-to-fly question honestly per brief flag 4 ("Often, no" + Going.com, 2026).

### 5.8 Cultural-term handling (Rule B)
**info** — All culturally-specific terms are handled: `friterie` ("a Belgian fry stand", inline parenthetical), `lambic` ("the city's spontaneously fermented sour beer", inline parenthetical), `Sparpreis` (appositive gloss "Deutsche Bahn's Sparpreis advance fares"), and the bilingual station-naming quirk (Brussels-Midi = Brussel-Zuid; Gare Centrale = Centraal Station) is explained in practical notes.

### Detailed findings

1. **[warning] [5.5]** Cologne return-options guidance is an editorial inference beyond the dossier's explicit facts (no last-train or gap data in dossier §2 for this corridor); drafter-flagged (sidecar concern 5). Evidence: "check the return options before treating Cologne as a day trip, because the gaps between trains are long. It's also the leg where a missed train costs the most, which favors the morning departures."
2. **[warning] [6.10]** Primary keyword "day trips from brussels by train" appears exactly once — in the first 200 words of the body — and zero times in the remainder of the body (warning per check 6.10's remainder rule; the title carries "from Brussels by Train" but not the full phrase). Evidence: "day trips from Brussels by train go international" (paragraph 2).
3. **[warning] [§9 image conventions]** The Cologne figure caption is 22 words, exceeding the templates §9 caption cap of 10–20 words. Evidence: "Cologne is the ring's cheapest corridor from €12, but with only around six direct trains a day the timetable is the constraint." (All other captions are 17–20 words; all five alt texts are 8–16 words.)
4. **[info] [4.8]** 3 sentences flagged by the attribution heuristic; all three trace to dossier §2 (Paris security flow, ETIAS parenthetical, London 90-minute buffer). No action expected.
5. **[info] [5.5]** The bilingual station-naming fact carries a "(SNCB, 2026)" citation that the dossier does not attach to that specific claim (dossier §4 states it without a parenthetical source); SNCB is a dossier Tier-1 source, so this is a low-stakes attribution note, surfaced per heuristic-limits honesty.
6. **[info] [5.3]** Voice consistent with the brief's anchor across all sections.
7. **[info] [5.4]** Filler essentially absent.
8. **[info] [5.8]** All cultural terms (friterie, lambic, Sparpreis, Midi/Zuid naming) properly handled inline.

Context note (not graded): the ETIAS mention (€20, "expected in late 2026," with the official-site pointer) follows the project's evergreen-facts reference §2 and is intentionally NOT flagged against the dossier's older €7-vs-€20 ambiguity (dossier flag 1 / open question 2 — resolved upstream by evergreen-facts).

## Strict brief-fidelity gate

| Check | Result | Evidence |
|---|---|---|
| 6.1 Title (frontmatter + no body H1) | pass | frontmatter title = brief title verbatim ("4 Countries Under 2 Hours from Brussels by Train"); no body H1 |
| 6.2 Slug | pass | filename slug = frontmatter slug = brief slug (`4-countries-2-hours-brussels-train`) |
| 6.3 Section list | pass | brief: hook → flight_cta_entry → item_1_paris_france → item_2_amsterdam_netherlands → item_3_london_uk → item_4_cologne_germany → practical_notes; draft: hook prose → FlightCTA → H3 items 1–4 in identical order → ## Practical notes. No additions, no omissions, order matches |
| 6.4 Length floor cross-reference | pass | brief 1,400 = frontmatter 1,400 = floor used by script in 4.1 |
| 6.5 FAQ count (frontmatter + no body FAQ) | pass | 5 frontmatter faqs = 5 brief faqs_seed entries (questions match the seeds); no body `## FAQ` heading. UK ETA FAQ present (brief flag 1 second placement — verified) |
| 6.6 Tags | n/a | tags managed at admin UI level (frontmatter tags match brief verbatim regardless) |
| 6.7 internal_link_candidates | pass | brief list is empty (`[]` per brief flag 7); nothing to verify |
| 6.8 multi_destination_caveat | see 4.11 | — (n/a, single-destination) |
| 6.9 publication_date_visible | see 4.11 | — (n/a, single-destination) |
| 6.10 Primary keyword presence | warning | "day trips from brussels by train" found in first 200 words of body ("day trips from Brussels by train go international" — paragraph 2), so no fail; zero matches in the remainder of the body → warning per check rule. Title carries the partial "from Brussels by Train" only |
| 6.11 Hero image (frontmatter URL slots) | pass | polished mode: hero_image_url/og_image_url/alt/caption/credit all filled; alt+caption ("Grand Place... gilded guildhall facades and the Town Hall spire at sunrise" / "First light on the guildhalls...") matches the brief's primary direction (§9 #1 Grand Place golden hour); brief flag 6's Eurostar-at-Midi alternative was exercised as the item-1 body figure instead — reviewer choice satisfied; no §9 avoid-list subjects used |
| 6.12 Destinations primary-first | pass | brief primary 'BRU'; frontmatter destinations ['BRU', 'CDG', 'AMS', 'LHR', 'CGN'] — primary first, related set matches brief exactly |

## Counts summary

- **Fails:** 0
- **Warnings:** 2
- **Info findings:** 5
- **Not applicable:** 7

## Admin disposition (Josh, 2026-06-07)

Original counts: 0 fails / 3 warnings. One warning **resolved by admin edit**: (§9 captions) the Cologne figure caption trimmed 22 → 20 words. Two warnings **admin-accepted**: (5.5) the Cologne return-timing guidance — cautious editorial inference from the dossier's ~6-direct-trains/day frequency, drafter-flagged transparently in the sidecar; (6.10) primary keyword appears once in the first 200 words rather than recurring — acceptable density for this title shape. Revised verdict: **pass-with-warnings (gate: PASS — 0 fails, 2 warnings < 3).**

## Audit metadata

- *Draft audited:* `/Users/jma/Documents/Claude/Treverra/outputs/Brussels/4-countries-2-hours-brussels-train_draft_polished.md`
- *Brief consulted:* `/Users/jma/Documents/Claude/Treverra/outputs/Brussels/4-countries-2-hours-brussels-train_brief.md`
- *Dossier consulted:* `/Users/jma/Documents/Claude/Treverra/outputs/Brussels/brussels_research_dossier.md`
- *Templates consulted:* `treverra_content_templates_v2.1.md` (at `/Users/jma/Documents/Claude/Treverra/reference/treverra_content_templates_v2.1.md`)
- *Sidecar metadata:* `/Users/jma/Documents/Claude/Treverra/outputs/Brussels/4-countries-2-hours-brussels-train_drafter_metadata.md`
- *Drafter version:* `post-drafter v1.2`
- *Drafter-flagged concerns (from sidecar):*
  1. All four body `[IMAGE: item N — ...]` markers are subject-and-mood only — dossier §9 covers Brussels subjects exclusively (no rail, Paris, Amsterdam, London, or Cologne imagery), so per-item image direction is inferred, not dossier-sourced. Reviewer should treat the depicted subjects (e.g., Hohenzollern Bridge, St Pancras roof) as suggestions, not dossier facts.
  2. The London fare is quoted in USD (~$42.50, Rail Europe, June 2026) while the other three items quote euros — inherited verbatim from dossier §2. Reviewer may prefer a euro conversion for consistency; I did not convert because the dossier gives no EUR figure for this leg.
  3. ETIAS is mentioned once (London item) with the hedged late-2026 wording and €20 fee per evergreen-facts §2; the launch date may move, so confirm the wording near publish. The FAQ answer mentions ETIAS by name but quotes no fee or date.
  4. Hero remains the Grand Place golden-hour shot per dossier §9 #1; brief flag 6 invites a Eurostar-at-Brussels-Midi platform alternative at image-sourcing — the preference note is embedded in `hero_image_marker` for the reviewer's choice.
  5. The Cologne guidance "check the return options before treating Cologne as a day trip" and "favors the morning departures" is an editorial inference from the dossier's ~6 connections/day figure (no last-train time is given for this corridor) — flagged in case QA wants it sourced or softened.
- *Editorial direction status:* `reviewer_approved` — thesis-adherence audited strictly (fail-grade)
- *Audited:* `2026-06-07`
- *Meta issues:* None — all inputs well-formed. (Polisher report HTML comment at the top of the body treated as internal metadata and stripped before all checks, per skill Step 3.)
