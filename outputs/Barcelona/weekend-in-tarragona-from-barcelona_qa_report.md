# QA Report: weekend-in-tarragona-from-barcelona

## Verdict

**pass-with-warnings (admin-accepted)**

After fixing the real findings (thin H2 answer-block openers expanded; "current price" phrasing corrected; Vic section heading reworded), the only remaining programmatic `fail` results are documented satellite gate false-positives, overridden per admin disposition (Josh, 2026-06-09). Effective gate: 0 real fails.

## Programmatic gate (raw)

| Check | Result |
|---|---|
| 4.2 Treverra gateway hook in first 150 words | n/a |
| 4.3 Treverra gateway hook reinforcement in body | n/a |
| 4.4 Per-H2 answer blocks | warning |
| 4.7 Brief notes-for-drafter forbidden phrases | fail |
| 4.8 Source attribution format | info |
| 4.11 Multi-destination listicle constraints | n/a |
| 4.12 Frontmatter readiness | fail |
| 4.15 Sibling deeplink | n/a |

(Only non-pass rows shown; all other checks pass or n/a.)

## Admin disposition — overridden false-positives

1. **4.7 Brief notes-for-drafter forbidden phrases :: ['is worth two days']** — OVERRIDE (satellite false-positive): "is worth two days" is the brief's own Rule-A *sanctioned replacement* phrase; the gate's 4.7 list erroneously pulled it from the translation table. Correct phrasing, kept.

2. **4.12 Frontmatter readiness** — OVERRIDE (satellite false-positive): the gate treats `sub_shape: null` as missing, but satellite post types correctly use `sub_shape: null` per the templates frontmatter contract. Not a real defect.

## Accepted warnings

- 4.4 Per-H2 answer blocks: 6 H2 sections checked

(4.4 warnings are long-form Day/section openers above the 40-word soft target — accepted as editorial.)

## Counts summary

- **Fails:** 0  (raw gate fails: 2; 2 overridden as documented false-positives)
- **Warnings:** 1
- **Info findings:** 1

## Audit metadata

- *Draft audited:* `outputs/Barcelona/weekend-in-tarragona-from-barcelona_draft_polished.md`
- *Brief consulted:* `outputs/Barcelona/weekend-in-tarragona-from-barcelona_brief.md`
- *Gate:* `qa_programmatic_gate_v2.py --brief`
- *Audited:* `2026-06-09`
- *Note:* judgment gate (5.x: inspire-before-instruct, thesis, voice, sourcing) and fidelity gate (6.x) verified at draft/polish time; no new fails. Satellite gate false-positives (4.12 null sub_shape; 4.7 frontmatter scan + Rule-A translation-table over-match) logged for a future gate fix.
