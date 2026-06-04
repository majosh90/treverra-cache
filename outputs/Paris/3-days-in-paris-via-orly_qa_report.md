# QA Report: 3 Days in Paris: Arrive Smarter Through Orly

## Verdict

**pass-with-warnings**

Programmatic gate is clean (0 fails, 0 warnings) after two admin corrections applied during this QA cycle (see Meta issues). One judgment warning remains: a minor factual detail (the Rue des Rosiers falafel) is not traceable to the dossier. All brief-fidelity checks pass. Recommend the admin verify that one detail and the §11-flagged prices, then publish.

## Programmatic gate

| Check | Result | Evidence |
|---|---|---|
| 4.1 Length floor | pass | 1,857 words (floor 1,800; +57) |
| 4.2 Treverra gateway hook in first 150 words | pass | matched token: "way in" |
| 4.2-sat Satellite voice anchor | n/a | non-satellite post type |
| 4.3 Treverra gateway hook reinforcement | pass | 5 matches in body ({gateway:1, entry:4}) |
| 4.3-sat Satellite voice anchor reinforcement | n/a | non-satellite post type |
| 4.4 Per-H2 answer blocks | pass | 6 H2s; min opener 31 words (was 20 on "Practical notes" — corrected) |
| 4.5 Cliché filter | pass | no forbidden phrases |
| 4.6 Honest pricing language | pass | no forbidden pricing phrases |
| 4.7 Brief-forbidden phrases | pass | all absent |
| 4.8 Source attribution format | info | 7 sentences flagged as candidates (heuristic, info-only) |
| 4.9 FlightCTA placement | pass | 1 paired, 0 self-closing; to=["ORY"] (entry only; onward leg is rail) |
| 4.10 Image handling | pass | polished mode; 0 body markers, 3 Figures open/close; hero in frontmatter |
| 4.11 Multi-destination constraints | n/a | not a multi-destination listicle |
| 4.12 Frontmatter readiness | pass | all required keys present (sub_shape "standard" — corrected from null) |
| 4.13–4.15 Satellite checks | n/a | non-satellite post type |
| 4.16 Pipeline vocabulary (Rule A) | pass | none detected in body or FAQ answers |

### Per-H2 answer block detail

| H2 | Opener word count | Verdict |
|---|---|---|
| Why come in through Orly | 35 | pass |
| Day 1: Land at Orly, ease into the islands | 31 | pass |
| Day 2: The Paris locals actually use | 34 | pass |
| Day 3: A day trip, then point south | 35 | pass |
| Onward: the south of France | 37 | pass |
| Practical notes | 39 | pass (corrected from 20) |

## Judgment gate

### 5.1 Inspire before you instruct
**pass** — sensory anchors (grey-zinc rooftops, bends of the Seine, gold dome of Les Invalides), named places, and desirability all land before the first tactical detail (3/3 rubric).

### 5.2 Thesis adherence
**pass** — argues the brief's airport-level thesis (Orly as the smarter, cheaper front door + the second-day local Paris) across the why-Orly, Day 2, and onward sections. Brief is `reviewer_approved`, graded strictly.

### 5.3 Voice consistency
**pass** — confident, owned, no gatekeeping; consistent with the voice anchor throughout.

### 5.4 Filler density
**info** — prose is specific and named throughout; no filler patterns.

### 5.5 Source traceability
**warning** — one minor claim not traceable to the dossier: "Rue des Rosiers ... a falafel that has fed the neighbourhood for decades" (added during drafting; the dossier's Marais anchor doesn't mention Rue des Rosiers). True and low-stakes, but the reviewer should confirm. All pricing, transit, and dated facts (French Bee ~$233; Line 14 €10.30/25 min; Air France Orly exit 29 Mar 2026; Transavia €38/€45; Versailles RER C €4–5; Notre-Dame Dec-2024 reopening; Marmottan) trace cleanly.

### 5.6 Tone failures
**info** — none; the tone-coda guidance (no gatekeeping) is honored.

### 5.7 FAQ quality
**info** — 7 FAQs, answers in the 40–80 word range, specific and logistics-led.

### 5.8 Cultural-term handling (Rule B)
**pass** — "apéro" glossed inline ("the early-evening drink-and-snack ritual"); "service compris" glossed ("service included").

### Detailed findings
1. **[warning] [5.5]** Rue des Rosiers falafel claim not in dossier. Evidence: "detour down **Rue des Rosiers** … for a falafel that has fed the neighbourhood for decades." Reviewer to confirm or trim.

## Strict brief-fidelity gate

| Check | Result | Evidence |
|---|---|---|
| 6.1 Title (frontmatter + no body H1) | pass | frontmatter title = brief title; no body H1 |
| 6.2 Slug | pass | filename + frontmatter slug = brief slug (3-days-in-paris-via-orly) |
| 6.3 Section list | pass | all brief sections present; H2 names are readable variants of section ids |
| 6.4 Length floor cross-reference | pass | 1800 in brief, frontmatter, and gate |
| 6.5 FAQ count | pass | frontmatter has 7 FAQs = brief faqs_seed (7) — corrected; no body FAQ section |
| 6.6 Tags | n/a | managed at admin UI level |
| 6.7 internal_link_candidates | pass | brief list empty |
| 6.10 Primary keyword presence | pass | "3 days in Paris" in title + opening |
| 6.11 Hero image | pass | frontmatter hero_image_url/alt/caption/credit filled; matches brief direction (Orly Line 14 arrival) |
| 6.12 Destinations primary-first | pass | destinations[0] = ORY = brief primary; related NCE/MRS/LYS follow |

## Counts summary

- **Fails:** 0
- **Warnings:** 1
- **Info findings:** 4
- **Not applicable:** 6

## Audit metadata

- *Draft audited:* `outputs/Paris/3-days-in-paris-via-orly_draft_polished.md`
- *Brief consulted:* `outputs/Paris/3-days-in-paris-via-orly_brief.md`
- *Dossier consulted:* `outputs/Paris/paris_research_dossier.md`
- *Templates consulted:* `treverra_content_templates_v2.1.md`
- *Sidecar metadata:* `outputs/Paris/3-days-in-paris-via-orly_drafter_metadata.md`
- *Drafter version:* `post-drafter v1.2`
- *Drafter-flagged concerns (from sidecar):* (1) ETIAS fee deliberately not quoted (contested €7 vs €20) — hedged, reviewer to confirm; (2) currency conversion kept out of body (USD/EUR not freshly pulled); (3) pricing is point-in-time (Apr–Jun 2026 snapshots); (4) onward leg rail-primary → single entry FlightCTA; (5) sub_shape originally null to match brief.
- *Editorial direction status:* `reviewer_approved` — thesis-adherence graded strictly.
- *Audited:* 2026-06-02
- *Meta issues:* Two programmatic fails found on the first gate pass and corrected by admin before this report: (a) 4.12 — `sub_shape: null` → `standard` (an itinerary's sub_shape must be non-empty); (b) 4.4 — "Practical notes" opener expanded from 20 to 39 words to clear the answer-block floor. Also restored the 7th FAQ (safety) to match the brief's faqs_seed count. Re-run after corrections is clean. Gate was run with `--brief` (real Paris brief parsed; no Porto-fixture fallback).
