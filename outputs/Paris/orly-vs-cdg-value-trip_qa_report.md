# QA Report: Orly vs. Charles de Gaulle: Which Paris Airport for a Value Trip?

## Verdict

**pass-with-warnings**

Programmatic gate is clean (0 fails, 0 warnings) after admin corrections applied during this QA cycle (four H2 openers expanded to meet the answer-block floor — see Meta issues). Two judgment/fidelity warnings remain: several CDG-side general-aviation facts aren't traceable to the dossier (accurate, but reviewer should confirm), and the primary keyword "orly vs cdg" appears only as the spelled-out "Orly vs. Charles de Gaulle" in the title/opening (verbatim form lives in the slug and meta_description). Recommend the admin confirm the CDG facts and decide whether the verbatim keyword is needed, then publish.

## Programmatic gate

| Check | Result | Evidence |
|---|---|---|
| 4.1 Length floor | pass | 1,874 words (floor 1,800; +74) |
| 4.2 Treverra gateway hook in first 150 words | pass | matched tokens: "gateway", "entry" |
| 4.2-sat Satellite voice anchor | n/a | non-satellite post type |
| 4.3 Treverra gateway hook reinforcement | pass | 4 matches in body ({gateway:1, entry:3}) |
| 4.3-sat Satellite voice anchor reinforcement | n/a | non-satellite post type |
| 4.4 Per-H2 answer blocks | pass | 6 H2s; min opener 34 words (four openers corrected from 9–23 words) |
| 4.5 Cliché filter | pass | no forbidden phrases |
| 4.6 Honest pricing language | pass | no forbidden pricing phrases |
| 4.7 Brief-forbidden phrases | pass | all absent |
| 4.8 Source attribution format | info | heuristic sentence flags (info-only) |
| 4.9 FlightCTA placement | pass | 1 paired, 0 self-closing; to=["ORY"] (after the recommendation) |
| 4.10 Image handling | pass | polished mode; 0 body markers/figures (concept post); hero in frontmatter |
| 4.11 Multi-destination constraints | n/a | not a multi-destination listicle |
| 4.12 Frontmatter readiness | pass | all required keys present (sub_shape "comparative") |
| 4.13–4.15 Satellite checks | n/a | non-satellite post type |
| 4.16 Pipeline vocabulary (Rule A) | pass | none detected in body or FAQ answers |

### Per-H2 answer block detail

| H2 | Opener word count | Verdict |
|---|---|---|
| The two Paris airports | 41 | pass (corrected from 23) |
| The case for Orly | 40 | pass (corrected from 9) |
| The case for Charles de Gaulle | 39 | pass |
| Head to head | 36 | pass |
| What we recommend | 34 | pass (corrected from 13) |
| Practical notes | 35 | pass (corrected from 9) |

## Judgment gate

### 5.1 Inspire before you instruct
**n/a** — treverra-promote is a concept post; the rule applies to destination posts. The opening is correctly definition-lead (defines the airport choice, not a place).

### 5.2 Thesis adherence
**pass** — argues the brief's thesis (Orly is the better airport for the value traveler whose route serves it) and lands a concrete recommendation with a fair CDG counter-case. Brief is `reviewer_approved`, graded strictly.

### 5.3 Voice consistency
**pass** — symmetric and fair to both airports, citation-dense, and lands a real verdict (no "it depends" cop-out), matching the voice anchor.

### 5.4 Filler density
**info** — specific and named throughout; no filler patterns.

### 5.5 Source traceability
**warning** — several CDG-side claims are not explicitly in the dossier: "France's busiest airport," "Air France's home hub, the anchor of the SkyTeam network," the specific US-nonstop city list (New York/Boston/Washington/Chicago/Atlanta/Miami/LA/SF), "three terminals," the CDGVAL shuttle, and premium-cabin availability. All are accurate, uncontroversial aviation facts, but they were added beyond the dossier's CDG material (which sources only the route-dominance point to european-traveler.com). Reviewer should confirm before publish. Orly-side and pricing claims (13/25 km, Line 14 €10.30/25 min, French Bee ~$233, Transavia €38/€45, Air France exit, BVA, Transavia Orly lounge) trace cleanly.

### 5.6 Tone failures
**info** — none; the comparison is even-handed and owns its recommendation without overpromising.

### 5.7 FAQ quality
**info** — 6 FAQs, answers in the 40–80 word range, specific and decision-oriented.

### 5.8 Cultural-term handling (Rule B)
**pass** — no culturally-specific terms requiring gloss (concept/airport post).

### Detailed findings
1. **[warning] [5.5]** CDG general-aviation facts not dossier-traceable. Evidence: "It's France's busiest airport and Air France's home hub, the anchor of the SkyTeam network, with nonstops from … New York, Boston, Washington, Chicago, Atlanta, Miami, Los Angeles, San Francisco …" Reviewer to confirm or source.
2. **[warning] [6.10]** Primary keyword "orly vs cdg" not verbatim in title/opening. Evidence: title reads "Orly vs. Charles de Gaulle …"; "Orly vs CDG" appears in the slug and meta_description but not as a contiguous phrase in the body opening. Advisory — the keyword intent is unmistakably served.

## Strict brief-fidelity gate

| Check | Result | Evidence |
|---|---|---|
| 6.1 Title (frontmatter + no body H1) | pass | frontmatter title = brief title; no body H1 |
| 6.2 Slug | pass | filename + frontmatter slug = brief slug (orly-vs-cdg-value-trip) |
| 6.3 Section list | pass | all brief sections present (hook = intro; flight_cta = the CTA) |
| 6.4 Length floor cross-reference | pass | 1800 in brief, frontmatter, and gate |
| 6.5 FAQ count | pass | frontmatter has 6 FAQs = brief faqs_seed (6); no body FAQ section |
| 6.6 Tags | n/a | managed at admin UI level |
| 6.7 internal_link_candidates | pass | brief list empty |
| 6.10 Primary keyword presence | warning | "orly vs cdg" not verbatim in title/opening (see finding 2) |
| 6.11 Hero image | pass | frontmatter hero_image_url/alt/caption/credit filled; matches brief direction |
| 6.12 Destinations primary-first | pass | destinations[0] = ORY = brief primary; CDG follows |

## Counts summary

- **Fails:** 0
- **Warnings:** 2
- **Info findings:** 4
- **Not applicable:** 6

## Audit metadata

- *Draft audited:* `outputs/Paris/orly-vs-cdg-value-trip_draft_polished.md`
- *Brief consulted:* `outputs/Paris/orly-vs-cdg-value-trip_brief.md`
- *Dossier consulted:* `outputs/Paris/paris_research_dossier.md`
- *Templates consulted:* `treverra_content_templates_v2.1.md`
- *Sidecar metadata:* `outputs/Paris/orly-vs-cdg-value-trip_drafter_metadata.md`
- *Drafter version:* `post-drafter v1.2`
- *Drafter-flagged concerns (from sidecar):* (1) FlightCTA in a treverra-promote post (placement not fixed in templates — deliberate, after the recommendation); (2) ETIAS fee deliberately not quoted (contested); (3) pricing point-in-time (Apr–Jun 2026); (4) symmetry — CDG section written as a genuine case, not a strawman; (5) no body image markers (promote body images optional).
- *Editorial direction status:* `reviewer_approved` — thesis-adherence graded strictly.
- *Audited:* 2026-06-02
- *Meta issues:* Four 4.4 answer-block fails found on the first gate pass and corrected by admin before this report (openers for "The two Paris airports," "The case for Orly," "What we recommend," and "Practical notes" expanded to 30–40 words). Re-run after corrections is clean. Gate was run with `--brief` (real Paris brief parsed; no Porto-fixture fallback). The sidecar's flagged FlightCTA-in-promote concern was reviewed: gate 4.9 passed it (1 paired CTA, to=ORY) — no action needed.
