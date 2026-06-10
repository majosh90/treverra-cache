# QA Report: 10 Things to Do in Naples on a 3-Day Stopover

## Verdict

**pass-with-warnings**

Zero fails, two warnings: (1) the dossier's own thin-sourcing flag on MANN / Castel dell'Ovo hours+prices — verify on official sites before Publish; (2) primary keyword "things to do in naples italy" is not verbatim in title/opening (title carries "Things to Do in Naples", meta carries "things to do in Naples, Italy" with comma) — the Paris 6.10 pattern; optional admin tweak.

## Programmatic gate

| Check | Result | Evidence |
|---|---|---|
| 4.1 Length floor | pass | 1,554 words (floor 1,400, +154) |
| 4.2 Gateway hook in first 150 words | pass | "stopover" + "opening leg of a Southern Italy trip" |
| 4.2-sat / 4.3-sat | n/a | non-satellite |
| 4.3 Hook reinforcement | pass | stopover/gateway vocabulary reappears in items 4/9 context and closing practical-notes paragraph |
| 4.4 Per-H2/H3 answer blocks | pass | hook + 10 H3 items + practical notes; all openers ≥30 words |
| 4.5 Cliché filter | pass | zero matches; `world-class` from dossier §3 NOT inherited (0 uses) |
| 4.6 Honest pricing | pass | no fare claims beyond entry prices, all sourced+dated |
| 4.7 Brief-forbidden phrases | pass | no Naples-is-cheaper claims (planner flag 1 honored) |
| 4.8 Source attribution | info | parenthetical format throughout |
| 4.9 FlightCTA placement | pass | one paired `<FlightCTA to="NAP">` after hook (listicle archetype) |
| 4.10 Image handling | pass | polished mode; hero + 10 item Figures all filled (real URLs + credits); zero TODO/TBD outside report comment |
| 4.11 Multi-dest | n/a | single-destination sub_shape |
| 4.12 Frontmatter readiness | pass | all required keys present |
| 4.13–4.15 | n/a | non-satellite |
| 4.16 Pipeline vocabulary (Rule A) | pass | zero forbidden phrases |

## Judgment gate

### 5.1 Inspire before you instruct
**pass** — sensory opening (Greek grids, Baroque chapels above catacombs, live volcano) before any logistics; named places throughout.

### 5.2 Thesis adherence
**pass** (reviewer_approved, strict) — the city-as-destination-not-transit-point thesis runs through the hook, item selection (catacombs, three pizza tiers), and the closing "Naples isn't on the way to the south; it is the south."

### 5.3 Voice consistency
**pass** — specific-beats-general held (named pizzerias, named stalls); safety rebutted once in practical notes.

### 5.4 Filler density
**info** — items are entity-dense; no filler chains.

### 5.5 Source traceability
**warning** — MANN and Castel dell'Ovo hours/prices trace to the dossier but inherit its §11 flag-4 thin-sourcing (Lonely Planet-tier). All other items trace cleanly (Sansevero official site, UNESCO, EAV fares, Time Out, eatingeurope). Item 4's Herculaneum-over-Pompeii recommendation is dossier §7-sourced (calibrated, not invented). Action: verify the two before Publish.

### 5.6 Tone failures
**pass** — no gatekeeping ("it's now fine in daylight with ordinary city sense" states without superiority).

### 5.7 FAQ quality
**pass** — 6 FAQs, answers 40–80 words, all specific.

### 5.8 Cultural-term handling (Rule B)
**pass** — sfogliatella, pizza fritta, cuoppo, riccia, cornicione (blistered rim), presepe (nativity-scene), coperto, tariffa fissa all glossed inline or in FAQ.

### Detailed findings
1. **[warning] [5.5]** MANN / Castel dell'Ovo hours+prices — dossier-flagged thin sourcing; verify before Publish.

## Strict brief-fidelity gate

| Check | Result | Evidence |
|---|---|---|
| 6.1 Title | pass | frontmatter = brief; no body H1 |
| 6.2 Slug | pass | `10-things-naples-3-day-stopover` everywhere |
| 6.3 Section list | pass | hook → CTA → 10 H3 items (order per brief's item structure; Pompeii+Herculaneum merged as item 4 per brief) → practical_notes |
| 6.4 Length floor cross-ref | pass | 1,400 everywhere |
| 6.5 FAQ count | pass | 6 seeded = 6 in frontmatter; no body FAQ |
| 6.6 Tags | n/a | admin UI level |
| 6.7 internal_link_candidates | pass | brief list empty |
| 6.8/6.9 | n/a | — |
| 6.10 Primary keyword | **warning** | "things to do in naples italy" not verbatim in title/first-200-words; title has "Things to Do in Naples", meta has "things to do in Naples, Italy" (comma). Mirrors the Paris orly-vs-cdg 6.10 nit. Optional admin tweak: none required if slug+meta carry is acceptable. |
| 6.11 Hero vs. brief direction | pass | bay/Vesuvius alt+caption matches brief direction |
| 6.12 Destinations primary-first | pass | destinations[0]=NAP; FCO related |

## Counts summary

- **Fails:** 0
- **Warnings:** 2
- **Info findings:** 2
- **Not applicable:** 8

## Audit metadata

- *Draft audited:* `outputs/Naples/10-things-naples-3-day-stopover_draft_polished.md`
- *Brief consulted:* `outputs/Naples/10-things-naples-3-day-stopover_brief.md`
- *Dossier consulted:* `outputs/Naples/naples_research_dossier.md`
- *Templates consulted:* `treverra_content_templates_v2.1.md`
- *Sidecar metadata:* `outputs/Naples/10-things-naples-3-day-stopover_drafter_metadata.md`
- *Drafter version:* `post-drafter v1.2`
- *Drafter-flagged concerns (from sidecar):* item-merge executed per brief; 4 image markers inferred (no §9 entries); §9-vs-§3 Maradona-mural location inconsistency (draft follows §3 — Quartieri); museum hours/prices (graded here as 5.5 warning); `world-class` not inherited.
- *Editorial direction status:* `reviewer_approved` — strict thesis grading applied
- *Audited:* `2026-06-07`
- *Meta issues:* None. Admin-review note: hero is a Claude-substituted pick (Nick Fewings/Unsplash, duplicate-swap); mural + sfogliatella photos deliberately repeat the itinerary's picks.
