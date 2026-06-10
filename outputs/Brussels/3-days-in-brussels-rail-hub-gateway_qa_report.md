# QA Report: 3 Days in Brussels: The Rail-Hub Gateway to Western Europe

## Verdict

**pass-with-warnings**

Zero fail-level findings. The programmatic gate is clean across all 17 script checks (2,360 words against an 1,800 floor; all six H2 answer blocks in the 34–40 word band; exactly one FlightCTA `to="BRU"` per the rail-onward contract; all image slots filled). Four warnings merit reviewer attention: (1) street-food price bands (frites €3–€5, waffle €3–€4) appear without the in-text month/source dating templates §4 requires of every pricing claim — drafter self-flagged this in the sidecar; (2) several Rule B definitional glosses (gueuze, kriek, brocante, paquebot) and the "no hour-long RER ride" comparative are not traceable to the dossier; (3) the clause "— that's the boundary, stated once." is self-referential meta-commentary that templates §5 forbids; (4) the primary keyword "3 days in brussels" appears in the title but nowhere in the body prose (check 6.10 warning tier).

## Programmatic gate

Script: `qa_programmatic_gate_v2.py` run with `--draft` and `--brief` (real brief, not the Porto fixture).

| Check | Result | Evidence |
|---|---|---|
| 4.1 Length floor | pass | 2,360 words (floor: 1,800, delta: +560) |
| 4.2 Treverra gateway hook in first 150 words | pass | matched tokens: ['opening leg'] |
| 4.2-sat Satellite voice anchor in first 150 words | n/a | non-satellite post type |
| 4.3 Treverra gateway hook reinforcement | pass | 6 matches outside first 150 words: {'gateway': 3, 'entry': 3} |
| 4.3-sat Satellite voice anchor reinforcement in body | n/a | non-satellite post type |
| 4.4 Per-H2 answer blocks | pass | 6 H2 sections checked, all 34–40 words (detail below) |
| 4.5 Cliché filter (incl. satellite-only phrases when applicable) | pass | no forbidden phrases found |
| 4.6 Honest pricing language | pass | no forbidden pricing phrases |
| 4.7 Brief's notes-for-drafter forbidden phrases | pass | all brief-forbidden phrases absent (no "live price"/"available now"; no "cheapest way into Europe" claim — fare boundary owned in "Why Brussels as a gateway" per brief flag 1) |
| 4.8 Source attribution format | info | 17 sentences flagged as candidates (heuristic, info-only); resolved in judgment 5.5 |
| 4.9 FlightCTA placement (incl. hub-IATA check for satellites) | pass | 1 paired + 0 self-closing (expected: 1, `flight_cta_onward: null` — rail onward); to= values: ['BRU']; placed after "Why Brussels as a gateway" |
| 4.10 Image handling | pass | mode: polished/publish-ready; 0 unresolved markers; 3 paired Figures (3 open / 3 close) + frontmatter hero = 4 images for a 3-day itinerary (meets ≥4); no TODO src, no "Photo: TBD" credits |
| 4.11 Multi-destination listicle constraints | n/a | post is not a multi-destination listicle |
| 4.12 Frontmatter readiness | pass | 0 findings — all required keys present; hero slots resolved (url/og/alt/caption/credit filled) |
| 4.13 Satellite anchor count | n/a | non-satellite post type |
| 4.14 Satellite Day-N structural cap | n/a | non-satellite post type |
| 4.15 Sibling deeplink resolution | n/a | non-satellite post type |
| 4.16 Pipeline vocabulary forbidden (Rule A) | pass | no pipeline vocabulary detected in body or FAQ answers |

The script also ran check 6.12 (destinations primary-first): **pass** — brief primary 'BRU'; frontmatter destinations ['BRU', 'CDG', 'AMS', 'LHR', 'CGN']. Recorded in the brief-fidelity table below.

### Per-H2 answer block detail

| H2 | Opener word count | Verdict |
|---|---|---|
| Why Brussels as a gateway | 34 | pass |
| Day 1: Arrival and the icons at the right hours | 37 | pass |
| Day 2: The Brussels locals keep | 34 | pass |
| Day 3: The Flemish day trip — Ghent or Bruges | 37 | pass |
| Onward to Paris, Amsterdam, or London | 37 | pass |
| Practical notes | 40 | pass |

## Judgment gate

### 5.1 Inspire before you instruct
**pass** — Rubric 3/3: sensory anchors pass ("gilded guildhalls, Art Nouveau town houses, and beer brewed nowhere else", "Grand Place at first light"), named places pass (Grand Place, Saint-Gilles, Brussels-Central, plus the four onward capitals), ordering pass (the gilded-guildhalls desirability anchor lands before the first tactical detail — the airport-train timing).

### 5.2 Thesis adherence
**pass** — `direction_status: reviewer_approved`, audited strictly: the post argues the position-not-airfare thesis explicitly and repeatedly ("Why Brussels as a gateway" opens with "on position, not airfare", owns the Paris/Amsterdam fare concession once as instructed, and the Onward section cashes the four-capital rail-ring argument); the reader outcome is fully enabled (FlightCTA to BRU, three concrete days matching the brief's day structure, and "book the onward train when you book the flight" with fares/frequencies for all four directions).

### 5.3 Voice consistency
**info** — Voice matches the anchor throughout: warm and non-gatekeeping (Grand Place is "genuinely the city's showpiece"; second-day moves are laid out plainly), and the boring-Brussels stereotype is countered without ever being invoked.

### 5.4 Filler density
**info** — Filler is rare and isolated; nearly every sentence carries a named entity, number, or concrete detail, and no point is repeated across sections.

### 5.5 Source traceability
**warning** — All transport fares, frequencies, entry prices, UNESCO facts, and dates trace cleanly to the dossier with matching sources and June-2026 dating, and the ETIAS block (€20, free under-18/over-70, 3-year validity, "expected in late 2026" hedge, official-site pointer) matches `reference/evergreen-facts.md` §2 (refreshed 2026-06-07), which per brief flag 5 supersedes the dossier's €7-vs-€20 ambiguity — correctly cited, not flagged. Two residual issues: (a) the Rule B definitional glosses for gueuze ("a blend of young and old lambics, refermented in the bottle"), kriek ("lambic refermented with sour cherries"), brocante ("secondhand and antique bric-a-brac"), and paquebot ("ocean-liner") add definitional content the dossier does not carry — accurate-on-their-face translations added to satisfy Rule B, but not dossier-traceable (heuristic limit noted: the dossier names these terms without defining them); (b) "No hour-long RER ride, no airport-city express upsell" is a comparative claim about competitor airports that appears nowhere in the dossier. Additionally, the street-food price bands (frites €3–€5; waffle €3–€4) are dossier-traceable but appear without the in-text month/source dating that templates §4 requires of every pricing claim ("Every pricing claim carries an explicit date/month and source") — drafter self-flagged this in sidecar concern 2 as a deliberate stable-band exception; reviewer decides.

### 5.6 Tone failures
**warning** — One tone/voice failure: the clause "— that's the boundary, stated once." (end of "Why Brussels as a gateway") is self-referential meta-commentary about the post's own rhetorical act, which templates §5 forbids ("no self-reference to the post"); it also reads as the brief's drafting instruction ("states the fare boundary once") leaking into prose. No gatekeeping, no hedged claims that should be owned, no overpromising, no apologetic re-litigating of the gateway case elsewhere.

### 5.7 FAQ quality
**info** — 7 frontmatter FAQs match the brief's 7 seeds verbatim and sit within the itinerary 4–8 range; all answers fall in the 40–80 word band (range ≈63–75); answers are specific (logistics, fares, the waffle cultural term). Note: "Is Brussels worth visiting?" matches the generic-question pattern this check watches for, but it was brief-seeded (and appears in dossier §6) and its answer is specific — informational only.

### 5.8 Cultural-term handling (Rule B)
**info** — All culturally-specific terms are treated: lambic (inline: "Brussels' spontaneously fermented sour beer, made nowhere else"), gueuze and kriek (inline parentheticals), friterie/fritkot (inline: "a dedicated frites stand — *fritkot* in Dutch"), brocante (inline), paquebot (inline "ocean-liner"), Matongé (inline apposition: "Brussels' Congolese quarter"), and the Brussels-vs-Liège waffle (dedicated FAQ per brief flag 6). No untreated terms found.

### Detailed findings

1. **[warning] [5.5]** Street-food price bands undated against templates §4's every-pricing-claim dating rule. Evidence: "double-fried and served in a paper cone with sauce for €3–€5"; "buy one plain for €3–€4 and eat it standing up" — no month/source inline, unlike every transport fare ("(operator, June 2026)"). Drafter self-flagged (sidecar concern 2).
2. **[warning] [5.5]** Definitional glosses not traceable to the dossier. Evidence: "gueuze (a blend of young and old lambics, refermented in the bottle) and kriek (lambic refermented with sour cherries)"; "brocante (secondhand and antique bric-a-brac) stalls"; "'paquebot' (ocean-liner) building"; plus the comparative "No hour-long RER ride, no airport-city express upsell." Heuristic limit: these are Rule B-mandated translations, accurate on their face — reviewer may dismiss after spot-verifying.
3. **[warning] [5.6]** Self-referential meta-commentary. Evidence: "If you only want Paris, or you're booking inside two weeks, a nonstop to the mega-hub is usually the better call — that's the boundary, stated once."
4. **[info] [4.8]** 17 sentences flagged by the attribution heuristic as candidates; on judgment review (5.5) all but the items in findings 1–2 trace cleanly to the dossier or evergreen-facts with matching sources and dates.
5. **[info] [5.3]** Voice consistent with the brief's anchor across all sections.
6. **[info] [5.4]** Filler rare and isolated; no flagged sections.
7. **[info] [5.7]** FAQ "Is Brussels worth visiting?" matches the generic-question pattern but was brief-seeded with a specific answer.
8. **[info] [5.8]** All cultural terms carry inline parentheticals or a dedicated FAQ.
9. **[info] [structural]** Frontmatter `sub_shape: standard` vs. brief `sub_shape: null` — templates §1 defines Type 1 sub-shape as "`standard` (null)", treating the two as synonymous; no contract breach.
10. **[info] [4.10-adjacent]** All three body Figures carry `source=""` (empty). Templates §9 lists `source=""` as an admin-filled placeholder, so this is acceptable at this stage, but the Pexels page URLs could be added at admin review.

## Strict brief-fidelity gate

| Check | Result | Evidence |
|---|---|---|
| 6.1 Title (frontmatter + no body H1) | pass | frontmatter title = brief title verbatim ("3 Days in Brussels: The Rail-Hub Gateway to Western Europe"); no body `# H1` |
| 6.2 Slug | pass | filename slug = frontmatter slug = brief slug `3-days-in-brussels-rail-hub-gateway` |
| 6.3 Section list | pass | brief (excl. flight_cta/hook): why_brussels_as_gateway → day_1 → day_2 → day_3 → onward_to_paris_amsterdam_or_london → practical_notes; draft H2s match 1:1 in order ("Why Brussels as a gateway" / "Day 1…" / "Day 2…" / "Day 3…" / "Onward to Paris, Amsterdam, or London" / "Practical notes"); no added H2s; hook present as un-headed opening paragraph |
| 6.4 Length floor cross-reference | pass | brief 1800 = frontmatter 1800 = floor used by script in 4.1 |
| 6.5 FAQ count (frontmatter + no body FAQ) | pass | 7 frontmatter FAQs = 7 brief seeds (questions match verbatim); no body `## FAQ` heading |
| 6.6 Tags | n/a | tags managed at admin UI level |
| 6.7 internal_link_candidates | pass | brief list is empty (`[]`, first BRU-cluster post per brief flag 4) — nothing to check; Paris cross-links deferred to reviewer per sidecar concern 4 |
| 6.8 multi_destination_caveat | see 4.11 | — (n/a, not a multi-destination listicle; brief: false) |
| 6.9 publication_date_visible | see 4.11 | — (n/a; brief: false) |
| 6.10 Primary keyword presence | warning | "3 days in brussels" present in title (no fail tier); zero matches in body prose — the body consistently spells out "Three days" and never uses the keyword phrase |
| 6.11 Hero image (frontmatter marker or URL slots) | pass | polished mode: hero_image_url/og_image_url filled, alt + caption present and credit filled; alt+caption ("Grand Place… gilded guildhall facades and the Town Hall spire" / "First light on the guildhalls… emptiest and most golden") matches the brief's golden-hour/empty-plaza/Town-Hall-spire direction; none of the brief's avoid-list subjects |
| 6.12 Destinations primary-first | pass | brief primary 'BRU'; frontmatter destinations ['BRU', 'CDG', 'AMS', 'LHR', 'CGN'] — primary first, remainder = brief related_destinations exactly |

## Counts summary

- **Fails:** 0
- **Warnings:** 2
- **Info findings:** 7
- **Not applicable:** 7

## Admin disposition (Josh, 2026-06-07)

Original counts: 0 fails / 4 warnings. Two warnings **resolved by admin edit** to the polished draft: (5.6) the self-referential clause "— that's the boundary, stated once." deleted from the Why-gateway section; (6.10) "3 days in Brussels" now appears verbatim in the opening hook ("3 days in Brussels gets you the Grand Place at first light…"). Two warnings **admin-accepted**: (5.5) street-food price bands (frites €3–€5, waffle €3–€4) deliberately undated as stable bands, not fares; (5.5) Rule-B definitional glosses (gueuze/kriek, brocante, paquebot) and the RER comparison — accurate translations/context, same class as the Dublin/Paris accepted warnings. Revised verdict: **pass-with-warnings (gate: PASS — 0 fails, 2 warnings < 3).**

## Audit metadata

- *Draft audited:* `/Users/jma/Documents/Claude/Treverra/outputs/Brussels/3-days-in-brussels-rail-hub-gateway_draft_polished.md`
- *Brief consulted:* `/Users/jma/Documents/Claude/Treverra/outputs/Brussels/3-days-in-brussels-rail-hub-gateway_brief.md`
- *Dossier consulted:* `/Users/jma/Documents/Claude/Treverra/outputs/Brussels/brussels_research_dossier.md`
- *Templates consulted:* `treverra_content_templates_v2.1.md` (reconstruction of 2026-05-30); plus `reference/evergreen-facts.md` (refreshed 2026-06-07) for the ETIAS check per brief flag 5
- *Sidecar metadata:* `/Users/jma/Documents/Claude/Treverra/outputs/Brussels/3-days-in-brussels-rail-hub-gateway_drafter_metadata.md`
- *Drafter version:* `post-drafter v1.2`
- *Drafter-flagged concerns (from sidecar):*
  1. ETIAS cited at €20 / "expected in late 2026," hedged per `evergreen-facts.md` §2, which supersedes the dossier's €7-vs-€20 ambiguity (dossier §4 / Open Question 2). If publish slips past mid-July 2026, the evergreen file's 40-day staleness guard trips — re-verify before publish.
  2. Street-food price bands (frites €3–€5, waffle €3–€4) are carried from dossier Tier-3 local-guide sources without an in-text month-dating, unlike the transport fares which are all "(operator, June 2026)." They're stable price bands rather than fares, so I left them undated; reviewer may prefer dating them too.
  3. The Saint-Gilles "feels like a village" line is paraphrased from the dossier's Visit Brussels quote ("you feel like you're no longer in town, but in a village") rather than quoted verbatim — attribution kept as (Visit Brussels).
  4. `internal_link_candidates` is empty per the brief (first BRU-cluster post). The two Paris drafts in dev (`3-days-in-paris-via-orly`, `orly-vs-cdg-value-trip`) are natural cross-links from the Onward section once published — reviewer wires these when live, per brief flag 4.
  5. Rule A warning-grade scan: one natural use of "anchored" ("Place Flagey, anchored by the Art Deco 'paquebot' building") — natural architectural sense, allowed per the templates' Rule A examples. Zero meta uses of "framing."
  6. The airport-train fare is presented as "budget ~€11 one-way incl. airport supplement" following the dossier's reconciliation note (sources split €5.40 vs €10.80 on supplement presentation); the Quick reference and FAQ use the same ~€11 figure for consistency.
- *Editorial direction status:* `reviewer_approved` — thesis-adherence audited at fail grade (strict)
- *Audited:* `2026-06-07`
- *Meta issues:* None — all inputs well-formed. (Polisher report HTML comment at top of body treated as internal artifact and excluded from all prose checks, per skill Step 3.)
