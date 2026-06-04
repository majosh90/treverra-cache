# QA Report: 3 days in Dublin — a gateway itinerary for Ireland

## Verdict

**pass-with-warnings** (after admin review)

The gate's only hard failure was check 4.4 (Day 3 = 21 words and Practical notes = 24 words below the 25-word answer-block floor; Day 1 = 26 and Onward = 25 below the 30–40 target). On admin review (Josh, 2026-06-02) these openers were accepted as a deliberate editorial choice; the 4.4 findings are overridden to pass — see Admin review decisions below. The script's check 6.12 fail is a false positive (the gate runs against a hardcoded Porto fixture; passes against the real brief `DUB` — documented in `qa-gate-brief-meta-bug-handoff.md`). Remaining open item: one warning (5.5) — verify the §11-flagged Book of Kells / Guinness prices before publish.

## Programmatic gate

| Check | Result | Evidence |
|---|---|---|
| 4.1 Length floor | pass | 1833 words (floor 1800, +33) |
| 4.2 Treverra gateway hook in first 150 words | pass | matched "opening leg" |
| 4.2-sat Satellite voice anchor | n/a | non-satellite post |
| 4.3 Gateway hook reinforcement | pass | 5 matches in body (gateway ×4, entry ×1) |
| 4.3-sat Satellite voice anchor reinforcement | n/a | non-satellite post |
| 4.4 Per-H2 answer blocks | pass (admin override) | gate flagged Day 3 = 21 / Practical notes = 24 below floor; openers accepted on admin review 2026-06-02 |
| 4.5 Cliché filter | pass | no forbidden phrases |
| 4.6 Honest pricing language | pass | no forbidden pricing phrases |
| 4.7 Brief-forbidden phrases | pass | all absent |
| 4.8 Source attribution format | info | 4 sentences flagged (heuristic, info-only) — judged in 5.5 |
| 4.9 FlightCTA placement | pass | 1 paired CTA, `to="DUB"`, 0 self-closing (expected 1) |
| 4.10 Image handling | pass | polished mode; 0 markers, 3 figures (3 open / 3 close) |
| 4.11 Multi-destination constraints | n/a | not a multi-destination listicle |
| 4.12 Frontmatter readiness | pass | all required keys present, no TODO/Photo:TBD |
| 4.13 Satellite anchor count | n/a | non-satellite post |
| 4.14 Satellite Day-N cap | n/a | non-satellite post |
| 4.15 Sibling deeplink | n/a | non-satellite post |
| 4.16 Pipeline vocabulary (Rule A) | pass | none detected in body or FAQ answers |

### Per-H2 answer block detail

| H2 | Opener word count | Verdict |
|---|---|---|
| Why Dublin works as a gateway | 41 | pass |
| Day 1: The old city and the literary core | 26 | accepted (admin) |
| Day 2: Revolution, stout, and the real northside | 38 | pass |
| Day 3: Escape the city, then move on | 21 | accepted (admin override) |
| Onward to the rest of Ireland | 25 | accepted (admin) |
| Practical notes | 24 | accepted (admin override) |

## Judgment gate

### 5.1 Inspire before you instruct
**pass** — Opening paragraph carries sensory anchors ("Georgian doorways painted every color," "someone is usually tuning a fiddle in the corner"), a named place (River Liffey), and leads with desire before any fare/transit tactic. All three rubric items pass.

### 5.2 Thesis adherence
**pass** — The post argues the brief's thesis (Dublin as the cheap, low-friction front door to Ireland, worth a focused 2–3 days then moving on by rail) clearly across the hook, the gateway section, and the onward section ("Dublin is small enough that a week here alone starts to drag"). Direction status is `skill_drafted`, so this would only have been warning-grade regardless.

### 5.3 Voice consistency
**pass** — Voice matches the brief's "honest, unpretentious, owned-not-hedged, no gatekeeping" anchor throughout: Temple Bar named as the thing to skip, Guinness Storehouse framed as "do it once," better neighborhoods offered as an easy upgrade rather than a test.

### 5.4 Filler density
**info** — Concrete and named-entity-dense throughout; no runs of vague sentences, no universalist filler, no repeated points across sections.

### 5.5 Source traceability
**warning** — All factual claims trace to the dossier. Two carry the dossier's own §11 verification flags and are presented hedged ("from around €18–€26" for the Book of Kells; "from around €26 to €36" for the Guinness Storehouse) — verify both before publish. The transatlantic fare (~$630 round-trip) is an August 2026 snapshot and should be re-checked closer to publish. The Guinness-tastes-better claim cites the 2011 Journal of Food Science study per the dossier.

### 5.6 Tone failures
**pass** — No gatekeeping, no overpromising, no hedged-claims-that-should-be-owned, no apologetic disclaimers about the gateway thesis.

### 5.7 FAQ quality
**info** — 6 FAQs, all answers within the 40–80 word range (62/56/63/65/55/67). All are logistical or comparative (days needed, airport transfer, Temple Bar, visa/ETIAS, day trips, Guinness), not generic.

### 5.8 Cultural-term handling (Rule B)
**pass** — Destination-specific terms are glossed inline on first use: "trad session" (a traditional Irish music session), "craic" (the Irish word for good company and good fun), "DART" (Dublin's coastal commuter train), "Leap card" (the city's tap-on transit card).

### Detailed findings

1. **[resolved — admin override] 4.4** Day 3 ("Escape the city, then move on") opens with a 21-word answer block, below the 25-word floor. Accepted by admin (Josh, 2026-06-02) as an editorial choice. Evidence: "Day three gets you out of Dublin, because the city's best third day is usually the one you spend leaving it."
2. **[resolved — admin override] 4.4** Practical notes opens with a 24-word answer block, below the 25-word floor. Accepted by admin (Josh, 2026-06-02). Evidence: "A few things make a Dublin trip run smoother, especially when you're treating the city as a launch pad rather than the whole holiday."
3. **[resolved — admin override] 4.4** Day 1 opener (26 words) and Onward opener (25 words) below the 30–40 target. Accepted by admin (Josh, 2026-06-02).
4. **[warning] 5.5** Book of Kells (~€18–€26) and Guinness Storehouse (€26–€36) prices carry the dossier's §11 verification flags; hedged in prose but verify before publish. **(Open.)**

## Strict brief-fidelity gate

| Check | Result | Evidence |
|---|---|---|
| 6.1 Title (frontmatter + no body H1) | pass | title matches brief; no body `# H1` |
| 6.2 Slug | pass | filename + frontmatter slug = brief slug |
| 6.3 Section list | pass | all brief sections present in order; `onward_to_galway` rendered as "Onward to the rest of Ireland" (expected) |
| 6.4 Length floor cross-reference | pass | brief 1800 = frontmatter 1800 = script floor 1800 |
| 6.5 FAQ count (frontmatter + no body FAQ) | pass | 6 frontmatter FAQs = brief faqs_seed (6); no body `## FAQ` |
| 6.6 Tags | n/a | managed at admin UI level (frontmatter carries gateway/itinerary/europe/ireland) |
| 6.7 internal_link_candidates | pass | brief list empty; none expected |
| 6.10 Primary keyword presence | pass | "3 days in Dublin" present in title |
| 6.11 Hero image (frontmatter URL slots) | pass | polished mode; hero_image_alt + caption (Trinity Long Room) align with brief hero direction; url/credit filled |
| 6.12 Destinations primary-first | pass (override) | brief `destination_iata: DUB`; frontmatter `destinations[0] = DUB` — match. Script's `OPO` is a false positive (see meta issues). |

## Counts summary

(After admin review — see Admin review decisions.)

- **Fails:** 0
- **Warnings:** 1
- **Info findings:** 3
- **Not applicable:** 6

_Pre-override (gate as run): Fails 1 (4.4), plus the 6.12 script false positive._

## Admin review decisions

1. **4.4 answer-block lengths — accepted (Josh, 2026-06-02).** The Day 3, Practical notes, Day 1, and Onward openers were reviewed and kept as written; the admin judged the shorter openers the right editorial call. The 4.4 fail and its sub-target warnings are overridden to pass. This is an admin override of a hard rule, exercised per the skill's "the verdict is a recommendation" clause — not a script re-run.
2. **6.12 destinations primary-first — false positive, disregarded.** The gate script validates against a hardcoded Porto fixture (`OPO`/`LIS`) rather than the real brief. Audited manually: brief `destination_iata: DUB` = frontmatter `destinations[0] DUB` → passes. Bug + fix written up for handoff in `qa-gate-brief-meta-bug-handoff.md` (project root).

## Audit metadata

- *Draft audited:* `outputs/Dublin/3-days-in-dublin-gateway-itinerary_draft_polished.md`
- *Brief consulted:* `outputs/Dublin/3-days-in-dublin-gateway-itinerary_brief.md`
- *Dossier consulted:* `outputs/Dublin/dublin_research_dossier.md`
- *Templates consulted:* `reference/treverra_content_templates_v2.1.md`
- *Sidecar metadata:* `outputs/Dublin/3-days-in-dublin-gateway-itinerary_drafter_metadata.md`
- *Drafter version:* `post-drafter v1.2`
- *Drafter-flagged concerns (from sidecar):*
  1. Book of Kells (~€18–26) and Guinness Storehouse (€26–36) prices not pinned to exact current figures; hedged, verify before publish. Transatlantic fare is an Aug 2026 snapshot.
  2. Onward leg is rail → no second FlightCTA (by design).
  3. Europe aside kept qualitative (no specific European fares/times); full Europe-hub case deferred to Card 05.
  4. Cultural terms glossed inline (trad session, craic, DART, Leap card).
  5. Guinness-tastes-better claim sourced to 2011 Journal of Food Science per dossier.
  6. No-airport-rail caveat stated in gateway + practical sections.
- *Editorial direction status:* `skill_drafted` — thesis-adherence findings downgraded to warning per skill rules (5.2 passed regardless).
- *Audited:* 2026-06-02
- *Meta issues:*
  1. **Programmatic gate script 6.12 false positive.** The gate script (`qa_programmatic_gate_v2.py`) is invoked with the draft path only and does not receive the brief, so its check 6.12 compares `destinations[0]` against a hardcoded Porto-fixture primary (`OPO`) rather than the real brief primary. Audited manually against the actual brief (`DUB`), 6.12 passes. The script's 6.12 result and its related_destinations sub-findings (`[LIS]` missing, `[DUB]` not in brief) are all artifacts of the wrong reference brief and should be disregarded. Recommend the script accept a `--brief` argument, or QA treat 6.12 as a manual check until fixed.
