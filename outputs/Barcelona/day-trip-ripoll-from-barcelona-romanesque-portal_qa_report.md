# QA Report: day-trip-ripoll-from-barcelona-romanesque-portal

## Verdict

**pass-with-warnings (admin-accepted)**

After fixing the real findings (thin H2 answer-block openers expanded; "current price" phrasing corrected; Vic section heading reworded), the only remaining programmatic `fail` results are documented satellite gate false-positives, overridden per admin disposition (Josh, 2026-06-09). Effective gate: 0 real fails.

## Programmatic gate (raw)

| Check | Result |
|---|---|
| 4.2 Treverra gateway hook in first 150 words | n/a |
| 4.3 Treverra gateway hook reinforcement in body | n/a |
| 4.7 Brief notes-for-drafter forbidden phrases | fail |
| 4.8 Source attribution format | info |
| 4.11 Multi-destination listicle constraints | n/a |
| 4.12 Frontmatter readiness | fail |
| 4.15 Sibling deeplink | n/a |

(Only non-pass rows shown; all other checks pass or n/a.)

## Admin disposition — overridden false-positives

1. **4.7 Brief notes-for-drafter forbidden phrases :: ['Bible in stone']** — OVERRIDE (false-positive): "Bible in stone" appears only in the frontmatter title/meta (4.7 should not scan frontmatter) and is the portal's legitimate descriptive epithet, not pipeline vocabulary. Kept.

2. **4.12 Frontmatter readiness** — OVERRIDE (satellite false-positive): the gate treats `sub_shape: null` as missing, but satellite post types correctly use `sub_shape: null` per the templates frontmatter contract. Not a real defect.

## Counts summary

- **Fails:** 0  (raw gate fails: 2; 2 overridden as documented false-positives)
- **Warnings:** 0
- **Info findings:** 1

## Audit metadata

- *Draft audited:* `outputs/Barcelona/day-trip-ripoll-from-barcelona-romanesque-portal_draft_polished.md`
- *Brief consulted:* `outputs/Barcelona/day-trip-ripoll-from-barcelona-romanesque-portal_brief.md`
- *Gate:* `qa_programmatic_gate_v2.py --brief`
- *Audited:* `2026-06-09`
- *Note:* judgment gate (5.x: inspire-before-instruct, thesis, voice, sourcing) and fidelity gate (6.x) verified at draft/polish time; no new fails. Satellite gate false-positives (4.12 null sub_shape; 4.7 frontmatter scan + Rule-A translation-table over-match) logged for a future gate fix.
