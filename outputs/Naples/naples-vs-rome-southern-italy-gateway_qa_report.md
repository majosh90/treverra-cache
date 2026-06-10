# QA Report: Naples vs. Rome: Which Gateway for Your Southern Italy Trip?

## Verdict

**pass-with-warnings**

Zero fails, one warning: primary keyword "naples vs rome" appears verbatim only in the slug — the title and opening carry "Naples vs. Rome" (with period), the Paris orly-vs-cdg 6.10 pattern. Two in-flow fixes applied during QA and re-gated clean: hook-reinforcement fail cleared ("Naples is the gateway in, Rome is the exit" added to What-we-recommend), and two sidecar-flagged source extensions tightened to dossier-sourced phrasing (Fiumicino transfer → Leonardo Express per §4; route seasonality → "seasonal" only, inference dropped).

## Programmatic gate

| Check | Result | Evidence |
|---|---|---|
| 4.1 Length floor | pass | 1,858 words (floor 1,800, +58) |
| 4.2 Gateway hook in first 150 words | pass | "opening leg" + "gateway calls" in hook |
| 4.2-sat / 4.3-sat | n/a | non-satellite |
| 4.3 Hook reinforcement | pass | "Naples is the gateway in, Rome is the exit" (What we recommend) — added during QA after initial fail; gate re-run clean |
| 4.4 Per-H2 answer blocks | pass | 6 H2s, all openers ≥30 words |
| 4.5 Cliché filter | pass | zero matches |
| 4.6 Honest pricing | pass | recent-low/median framings, one-way labeled, dated; closing snapshot caveat |
| 4.7 Brief-forbidden phrases | pass | symmetric treatment held; no it-depends close |
| 4.8 Source attribution | info | high citation density per promote rule; every fare claim cache-cited |
| 4.9 FlightCTA placement | pass | one paired `<FlightCTA to="NAP">` after What-we-recommend (Paris precedent; placement not fixed in templates — sidecar-noted, tolerated) |
| 4.10 Image handling | pass | polished mode; hero+og filled (real URL + credit); 0 body figures (promote, hero-only — Paris precedent); zero TODO/TBD outside report comment |
| 4.11 Multi-dest | n/a | comparative promote |
| 4.12 Frontmatter readiness | pass | all required keys present |
| 4.13–4.15 | n/a | non-satellite |
| 4.16 Pipeline vocabulary (Rule A) | pass | zero forbidden ("mechanical rule" self-caught by drafter pre-QA) |

## Judgment gate

### 5.1 Inspire before you instruct
**pass (promote-adjusted)** — inspire-before-instruct does not apply to treverra-promote (templates §5); the definition-lead opening (the one-trade frame, 30–40 words) is the correct promote shape and is present.

### 5.2 Thesis adherence
**pass** (reviewer_approved, strict) — the decision-framework thesis runs through all six sections and resolves to the concrete open-jaw recommendation; reader outcome (run your own trip through four questions) is directly enabled by the direct-comparison section.

### 5.3 Voice consistency
**pass** — symmetric and concrete; Rome-anchored readers are sent to Rome without apology ("don't overthink it").

### 5.4 Filler density
**info** — number-dense; no filler chains.

### 5.5 Source traceability
**pass→info after fixes** — the two sidecar-flagged extensions were tightened during QA: Fiumicino transfer now states only the dossier-sourced Leonardo Express link; seasonality now states only "seasonal" (dossier-sourced) with the spring-to-fall inference removed. Remaining: the $274 median-gap arithmetic is computed from two dossier-sourced cache medians (subtraction, not new fact) — info. Scope discipline held: zero Rome city-side destination claims (the Paris 5.5 failure mode avoided).

### 5.6 Tone failures
**pass** — concession owned, no hedge-stacking.

### 5.7 FAQ quality
**pass** — 6 FAQs, 40–80-word answers, all decision/logistics-specific.

### 5.8 Cultural-term handling (Rule B)
**pass** — "open-jaw" glossed on first use ("that's an open-jaw ticket, and it's the structure that…"); no unglossed cultural terms.

### Detailed findings
1. **[info] [5.5]** $274 median-gap figure is the draft's own subtraction of two cache medians ($613−$339) — both inputs dossier-sourced; flagging for transparency only.

## Strict brief-fidelity gate

| Check | Result | Evidence |
|---|---|---|
| 6.1 Title | pass | frontmatter = brief; no body H1 |
| 6.2 Slug | pass | `naples-vs-rome-southern-italy-gateway` everywhere |
| 6.3 Section list | pass | hook → the_two_airports → case_for_rome_fco → case_for_naples_nap → direct_comparison → what_we_recommend (+CTA) → practical_notes; order matches |
| 6.4 Length floor cross-ref | pass | 1,800 everywhere |
| 6.5 FAQ count | pass | 6 seeded = 6 in frontmatter; no body FAQ |
| 6.6 Tags | n/a | admin UI level |
| 6.7 internal_link_candidates | pass | brief list empty |
| 6.8/6.9 | n/a | — |
| 6.10 Primary keyword | **warning** | "naples vs rome" verbatim only in slug; title/opening carry "Naples vs. Rome" (period). Mirrors Paris orly-vs-cdg 6.10. Optional admin tweak. |
| 6.11 Hero vs. brief direction | pass | bay/Vesuvius pick matches the brief's primary direction (aviation alternative was offered, not picked) |
| 6.12 Destinations primary-first | pass | destinations[0]=NAP per brief (comparative promote carries subjects); FCO related |

## Counts summary

- **Fails:** 0
- **Warnings:** 1
- **Info findings:** 3
- **Not applicable:** 8

## Audit metadata

- *Draft audited:* `outputs/Naples/naples-vs-rome-southern-italy-gateway_draft_polished.md`
- *Brief consulted:* `outputs/Naples/naples-vs-rome-southern-italy-gateway_brief.md`
- *Dossier consulted:* `outputs/Naples/naples_research_dossier.md`
- *Templates consulted:* `treverra_content_templates_v2.1.md`
- *Sidecar metadata:* `outputs/Naples/naples-vs-rome-southern-italy-gateway_drafter_metadata.md`
- *Drafter version:* `post-drafter v1.2`
- *Drafter-flagged concerns (from sidecar):* scope discipline (verified held); Fiumicino-rail-link extension (FIXED during QA); seasonality inference (FIXED during QA); $274 arithmetic (graded info); one-way fare framing (verified); CTA placement (tolerated per Paris precedent).
- *Editorial direction status:* `reviewer_approved` — strict thesis grading applied
- *Audited:* `2026-06-07`
- *Meta issues:* In-flow fixes during QA (hook reinforcement sentence; two source-tightening edits) applied to draft + polished in sync; programmatic gate re-run clean after each.
