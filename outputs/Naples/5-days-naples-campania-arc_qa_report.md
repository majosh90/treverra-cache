# QA Report: 5 Days in Naples: The Full Campania Arc

## Verdict

**pass-with-warnings**

Zero fails. One warning worth attention before publish: MANN and Castel dell'Ovo hours/prices are thin-sourced in the dossier (Lonely Planet-tier, §11 flag 4) — verify against official sites before Publish. One in-flow fix applied during QA: Day 2 opener expanded 29→34 words (4.4 warning cleared on re-run).

## Programmatic gate

| Check | Result | Evidence |
|---|---|---|
| 4.1 Length floor | pass | 2,316 words (floor 1,800, +516) |
| 4.2 Gateway hook in first 150 words | pass | matched: "opening leg" |
| 4.2-sat | n/a | non-satellite |
| 4.3 Hook reinforcement | pass | 8 matches outside first 150 words (gateway ×2, opening leg, entry ×4, way into) |
| 4.3-sat | n/a | non-satellite |
| 4.4 Per-H2 answer blocks | pass | 8 H2s; all ≥30 words after Day 2 opener fix (29→34, re-run clean) |
| 4.5 Cliché filter | pass | zero matches; zero `breathtaking`/`world-class` |
| 4.6 Honest pricing | pass | recent-low/from-$X framings throughout; no forbidden phrases |
| 4.7 Brief-forbidden phrases | pass | fare-concession-required constraint honored (concession in hook) |
| 4.8 Source attribution | info | parenthetical (Source, year) format throughout |
| 4.9 FlightCTA placement | pass | one paired `<FlightCTA to="NAP">` after Why-gateway; no onward CTA (rail leg, brief `flight_cta_onward: null`) |
| 4.10 Image handling | pass | polished mode; hero slots filled (real URL + credit); 5 paired Figures, all real src/credit; zero TODO/TBD outside report comment |
| 4.11 Multi-dest | n/a | single-destination itinerary |
| 4.12 Frontmatter readiness | pass | all required keys present incl. resolved hero slots |
| 4.13–4.15 | n/a | non-satellite |
| 4.16 Pipeline vocabulary (Rule A) | pass | zero forbidden; drafter self-caught "hinge-point" pre-QA (sidecar) |

## Judgment gate

### 5.1 Inspire before you instruct
**pass** — sensory anchors (hills/bay/live volcano, laundry between balconies) ✓, named places ✓, desire before tactics ✓ (fare data arrives after the place is established).

### 5.2 Thesis adherence
**pass** (direction reviewer_approved, strict) — the routing-position-not-price thesis is argued in the hook, Why-gateway, and pays off in Onward to Rome (open-jaw); reader outcome (plan the 5-day arc + booking mechanics) is enabled.

### 5.3 Voice consistency
**pass** — owned throughout; safety handled once and specifically per the §7 tone coda; Amalfi crowding lands as information.

### 5.4 Filler density
**info** — prose is entity-dense; no transitional-phrase chains; no repeated points.

### 5.5 Source traceability
**warning** — MANN (€20, closed Tue) and Castel dell'Ovo (free, hours) trace to the dossier but the dossier itself flags them as thin-sourced (§11 flag 4: Lonely Planet-tier, not official sites). All other claims trace cleanly (fares = cache, dated; transit = ANM/Trenitalia/EAV; UNESCO; carrier launch dates). Evidence: "€20, closed Tuesdays — museoarcheologiconapoli.it, 2026" / "free, Mon–Sat 9 a.m.–7:30 p.m." Action: verify both against official sites before Publish.

### 5.6 Tone failures
**pass** — no gatekeeping, no overpromising, no apology for the gateway argument.

### 5.7 FAQ quality
**pass** — 7 FAQs, all answers within 40–80 words, all logistics/comparison-specific.

### 5.8 Cultural-term handling (Rule B)
**pass** — sfogliatella, riccia, coperto, tariffa fissa, presepe, chiuso per ferie, cuoppo-context all glossed inline on first use.

### Detailed findings
1. **[warning] [5.5]** MANN / Castel dell'Ovo hours+prices carry the dossier's own thin-sourcing flag — verify on official sites before Publish.

## Strict brief-fidelity gate

| Check | Result | Evidence |
|---|---|---|
| 6.1 Title | pass | frontmatter = brief; no body H1 |
| 6.2 Slug | pass | `5-days-naples-campania-arc` everywhere |
| 6.3 Section list | pass | hook → why_naples_as_gateway → day_1..5 → onward_to_rome → practical_notes; order matches |
| 6.4 Length floor cross-ref | pass | 1,800 in brief = frontmatter = gate |
| 6.5 FAQ count | pass | 7 seeded = 7 in frontmatter; no body FAQ |
| 6.6 Tags | n/a | admin UI level |
| 6.7 internal_link_candidates | pass | brief list empty (first Italy post) |
| 6.8/6.9 | n/a | see 4.11 |
| 6.10 Primary keyword | pass | "5 days in naples" verbatim in title + meta |
| 6.11 Hero vs. brief direction | pass | bay/Vesuvius golden-hour alt+caption matches brief direction |
| 6.12 Destinations primary-first | pass | destinations[0]=NAP = brief primary; FCO related |

## Counts summary

- **Fails:** 0
- **Warnings:** 1
- **Info findings:** 2
- **Not applicable:** 8

## Audit metadata

- *Draft audited:* `outputs/Naples/5-days-naples-campania-arc_draft_polished.md`
- *Brief consulted:* `outputs/Naples/5-days-naples-campania-arc_brief.md`
- *Dossier consulted:* `outputs/Naples/naples_research_dossier.md`
- *Templates consulted:* `treverra_content_templates_v2.1.md`
- *Sidecar metadata:* `outputs/Naples/5-days-naples-campania-arc_drafter_metadata.md`
- *Drafter version:* `post-drafter v1.2`
- *Drafter-flagged concerns (from sidecar):* Day 3 coast image not §9-sourced (polisher handled honestly); museum hours/prices verification (graded here as 5.5 warning); one-way fare framing (verified compliant); ETIAS hedge (verified); self-caught Rule A fixes.
- *Editorial direction status:* `reviewer_approved` — strict thesis grading applied
- *Audited:* `2026-06-07`
- *Meta issues:* None — all inputs well-formed. In-flow fix during QA: Day 2 opener 29→34 words (gate re-run clean; draft + polished kept in sync).
