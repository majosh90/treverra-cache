# QA Report: 5 Reasons to Fly Into Brussels Instead of Paris or Amsterdam

## Verdict

**pass-with-warnings**

Zero fail-level findings. The brief's binding inversion constraint is satisfied: the hook concedes the fare point inside the first 150 words ("Brussels usually doesn't win the fare search... Paris and Amsterdam... frequently priced lower"), all five reasons are positional, and the only occurrence of "cheaper to fly into Brussels" anywhere in the file is the seeded FAQ question itself, whose answer opens with the honest concession ("Often, no."). Three warnings worth reviewer attention: (1) the reason-4 editorial superlative "the cheapest great day out you'll have in Western Europe" plus its museum-ticket comparison is not cleanly dossier-traceable (drafter also flagged it); (2) the Art Deco "paquebot" nickname gets only partial Rule-B treatment; (3) two figure captions run 1–2 words over the templates §9 10–20-word cap.

## Programmatic gate

Run: `python3 skills/post-qa-reviewer/scripts/qa_programmatic_gate_v2.py --draft outputs/Brussels/5-reasons-fly-into-brussels_draft_polished.md --brief outputs/Brussels/5-reasons-fly-into-brussels_brief.md` (real brief supplied; Porto fixture fallback NOT used).

| Check | Result | Evidence |
|---|---|---|
| 4.1 Length floor | pass | 1,858 words (floor: 1,400; delta +458) |
| 4.2 Treverra gateway hook in first 150 words | pass | matched tokens: 'opening leg', 'entry', 'way into'; fare concession also lands in the same window |
| 4.2-sat Satellite voice anchor in first 150 words | n/a | non-satellite post type |
| 4.3 Treverra gateway hook reinforcement | pass | 2 matches outside first 150 words ('entry' ×2; closing paragraph also restates "the value of entering Europe here was never the airfare") |
| 4.3-sat Satellite voice anchor reinforcement in body | n/a | non-satellite post type |
| 4.4 Per-H2 answer blocks | pass | 1 H2 checked by script ("Practical notes", 40 words); 5 H3 item openers verified manually below — all 30–40 words |
| 4.5 Cliché filter (incl. satellite-only phrases when applicable) | pass | no forbidden phrases found; 'world-class'/'breathtaking' absent |
| 4.6 Honest pricing language | pass | no forbidden pricing phrases; all fare claims use approved framings with June 2026 dating |
| 4.7 Brief's notes-for-drafter forbidden phrases | pass | all brief-forbidden phrasings absent — no fare-undercut claim in body prose (see judgment note on the inversion constraint) |
| 4.8 Source attribution format | info | 8 sentences flagged as candidates for reviewer consideration (heuristic, info-only — never produces fail/warning) |
| 4.9 FlightCTA placement | pass | 1 paired + 0 self-closing (expected 1); to= values: ['BRU']; placed immediately after the hook per brief section order |
| 4.10 Image handling | pass | mode: polished/publish-ready; body markers: 0; body figures: 5 open / 5 close (1 per item, listicle count met); hero + og URLs, alt, caption, credit all filled |
| 4.11 Multi-destination listicle constraints | n/a | single-destination listicle |
| 4.12 Frontmatter readiness | pass | 0 findings; all required keys present |
| 4.13 Satellite anchor count | n/a | non-satellite post type |
| 4.14 Satellite Day-N structural cap | n/a | non-satellite post type |
| 4.15 Sibling deeplink resolution | n/a | non-satellite post type |
| 4.16 Pipeline vocabulary forbidden (Rule A) | pass | no pipeline vocabulary detected in body or FAQ answers |

Listicle item-count rule (templates §1/§11): title number = 5; the body has exactly 5 numbered H3 items. Pass.

### Per-H2 answer block detail

| H2 / H3 item | Opener word count | Verdict |
|---|---|---|
| Practical notes (H2, script-verified) | 40 | pass |
| ### 1. The 20-minute transfer (H3, manual) | ~35 | pass |
| ### 2. Four countries by rail in under two hours (H3, manual) | ~37 | pass |
| ### 3. A calmer first 48 hours in Europe (H3, manual) | ~38 | pass |
| ### 4. Flemish day trips under €10 (H3, manual) | ~40 | pass |
| ### 5. The food and beer are the point (H3, manual) | ~39 | pass |

The unheaded opening paragraph (definition-lead) is a 38-word liftable answer block; no forbidden opening pattern.

## Judgment gate

### 5.1 Inspire before you instruct
**pass** — Sensory anchors pass ("gilded guildhalls and Art Nouveau townhouses", "walkable capital"), named places fail (the first paragraph names no specific place beyond Brussels/Western Europe — guildhalls allude to the Grand Place without naming it), ordering passes (desirability precedes the first tactical detail, the 20-minute airport train); two of three rubric items pass.

### 5.2 Thesis adherence
**pass** — Direction is `reviewer_approved` (strict grading); the post argues the brief's positional thesis across the hook, reasons 1–3, and the closing paragraph, and delivers the reader outcome by stating the trip shapes Brussels does NOT win ("if you only want Paris, or only want Amsterdam, or you're booking inside two weeks, the mega-hub nonstop is usually your better play"), stated once without apology per brief flag 3.

### 5.3 Voice consistency
**info** — The "honest about boundaries" anchor holds throughout: the fare concession is owned early, positional claims are stated without hedging, and the tourist-trap redirects (Rue des Bouchers, Delirium, Manneken Pis) name-and-redirect per the dossier §7 register without superiority.

### 5.4 Filler density
**info** — Prose is consistently specific (named places, dated fares, concrete numbers in every section); no successive transitional-phrase openings, no three-sentence runs without a concrete detail, no repeated points across sections.

### 5.5 Source traceability
**warning** — One finding (below); every other factual claim traces cleanly to the dossier with matching sources and June 2026 dating, and the ETIAS block traces to the project's evergreen-facts reference per the admin edit (see info finding 4 — not graded against the dossier's older €7-vs-€20 ambiguity per the refreshed reference).

### 5.6 Tone failures
**pass** — No gatekeeping, no hedged claims that should be owned, no overpromising, no apologetic disclaimers; the audience boundary appears once and warmly ("take it without a second thought"), matching the §7 tone coda.

### 5.7 FAQ quality
**pass (one info)** — All 5 answers fall within 40–80 words (≈71, 67, 69, 66, 69); answers are logistics-specific; the seeded fare-comparison FAQ is answered with the required concession ("Often, no."), which is the brief's flagged exception working as intended. See info finding 5 on the "Is Brussels worth visiting?" question pattern.

### 5.8 Cultural-term handling (Rule B)
**warning** — One partial treatment (below); otherwise handled: *friterie/fritkot* ("a street frites stand, also called a fritkot" — inline), *lambic* ("the city's spontaneously fermented sour beer" — inline), *gueuze/kriek* (family-level gloss "the spontaneously fermented family of beers unique to Brussels" — adequate at first use), *Brussels waffle* / *Liège waffle* (paired parentheticals "(light, rectangular, and crisp)" / "(denser, with caramelized pearl sugar)" — inline, matching the dossier's two-waffle truth).

### Detailed findings

1. **[warning] [5.5]** The reason-4 sentence "It's also the cheapest great day out you'll have in Western Europe; a round-trip to Ghent costs less than most capital-city museum tickets (SNCB, June 2026)" stacks an unverifiable editorial superlative on the dossier's under-€10 fixed-fare claim, and the museum-ticket comparison is not dossier-traceable as stated (dossier prices: Magritte ~€12–€16, Atomium ~€16 — a ~€17–€20 round trip does not clearly cost less). Drafter flagged this same sentence (sidecar concern 5). Evidence: "It's also the cheapest great day out you'll have in Western Europe; a round-trip to Ghent costs less than most capital-city museum tickets."
2. **[warning] [5.8]** The term *paquebot* (reason 3) appears as 'the Art Deco "paquebot" building' with neither an inline parenthetical (it is French for "ocean liner" — the reason for the nickname) nor a dedicated FAQ; the quote marks signal a nickname but do not explain it — partial/vague treatment under Rule B. Evidence: "**Place Flagey** hosts a weekend food market beside the Art Deco \"paquebot\" building."
3. **[warning] [6.11 / templates §9]** Two figure captions exceed the §9 10–20-word caption range: the hero caption is 22 words ("First light on the guildhalls of the Grand Place — come just after sunrise and the square is yours before the crowds arrive.") and the item-5 caption is 21 words ("A cone of frites from a proper friterie — Maison Antoine on Place Jourdan is the institution, €3 to €5, cash preferred."). All alt texts fall within 8–16 words.
4. **[info] [4.8]** 8 sentences flagged by the source-attribution heuristic as reviewer-consideration candidates (info-only by design); on judgment review, each either carries a parenthetical citation or is editorial framing not requiring one.
5. **[info] [5.5]** The ETIAS block ("€20, valid three years, free for under-18s and over-70s... expected to launch in late 2026... travel-europe.europa.eu/etias (EU official, checked June 2026)") traces to `reference/evergreen-facts.md` §2 (refreshed 2026-06-07, admin edit per sidecar concern 2) rather than the dossier's older €7-vs-€20 ambiguity — correct per the project's evergreen-facts reference; documented here for transparency, not graded against the dossier.
6. **[info] [5.7]** The fifth FAQ question "Is Brussels worth visiting?" matches the canonical generic pattern the FAQ rules warn about, but it is brief-seeded verbatim (strict fidelity binds it) and the answer is specific (UNESCO square, Horta houses, Magritte, beer heritage, rail density) — surfaced for awareness, not graded.
7. **[info] [6.10]** The primary keyword "cheapest city to fly into europe" appears in the body and meta description only in negated form ("Brussels isn't the cheapest city to fly into Europe") — present and well-placed, and the negation is the post's approved inverted premise; noted in case the reviewer wants SEO eyes on it.
8. **[info] [4.10]** All five Figure tags carry `source=""` (empty string); templates §9 lists `source=""` as an admin-filled placeholder alongside src/credit. URLs and credits are filled (treverra-image-sourcer, 2026-06-07); whether `source` must be non-empty at publish is unspecified — surfaced for the admin pass.
9. **[info] [brief flag 1 — inversion constraint audit]** Verified directly: the string "cheaper to fly into Brussels" occurs exactly once in the file — the seeded FAQ *question*; its answer opens "Often, no." with the June 2026 mega-hub concession. Body prose carries only concessive/negated fare language ("usually doesn't win the fare search", "isn't the cheapest city to fly into Europe", "sometimes below what Paris or Amsterdam shows for the same dates, often not"). All five reasons are positional (transfer speed, rail ring, calmer first 48 hours, sub-€10 day trips, food/beer texture). The binding warning is satisfied.

## Strict brief-fidelity gate

| Check | Result | Evidence |
|---|---|---|
| 6.1 Title (frontmatter + no body H1) | pass | frontmatter title matches brief verbatim ("5 Reasons to Fly Into Brussels Instead of Paris or Amsterdam"); no body `# H1` |
| 6.2 Slug | pass | filename slug `5-reasons-fly-into-brussels` = frontmatter slug = brief slug |
| 6.3 Section list | pass | listicle archetype: hook = unheaded opening ✓; flight_cta_entry = FlightCTA after hook ✓; reason_1–reason_5 = the 5 numbered H3 items, matching the brief's reason topics in order ✓; practical_notes = the single H2 ✓; no extra H2 added |
| 6.4 Length floor cross-reference | pass | brief 1400 = frontmatter 1400 = floor used by the gate script |
| 6.5 FAQ count (frontmatter + no body FAQ) | pass | 5 frontmatter faqs = 5 brief faqs_seed; all 5 questions match the seeds verbatim; no body `## FAQ` heading |
| 6.6 Tags | n/a | tags managed at admin UI level (frontmatter tags incidentally match the brief's four) |
| 6.7 internal_link_candidates | pass | brief list is empty (`[]` per brief flag 5); nothing to verify |
| 6.8 multi_destination_caveat | see 4.11 | n/a — single-destination |
| 6.9 publication_date_visible | see 4.11 | n/a — brief sets false |
| 6.10 Primary keyword presence | pass | "cheapest city to fly into Europe" appears within the first 200 words of body (≈word 134, negated form) and in the meta description; see info finding 7 |
| 6.11 Hero image (frontmatter URL slots) | pass (one warning) | polished mode: hero_image_url/og_image_url filled; alt+caption ("Grand Place... Town Hall spire at sunrise" / "First light on the guildhalls...") match the brief's hero direction (§9 #1 Grand Place golden hour, empty square) and respect the brief's avoid-list; caption length warning recorded as finding 3 |
| 6.12 Destinations primary-first | pass | brief primary 'BRU'; frontmatter destinations ['BRU', 'CDG', 'AMS'] — primary first, related destinations (CDG, AMS) present, no uncommissioned IATA |

## Counts summary

- **Fails:** 0
- **Warnings:** 0
- **Info findings:** 6
- **Not applicable:** 7

## Admin disposition (Josh, 2026-06-07)

Original counts: 0 fails / 3 warnings. All three **resolved by admin edit** to the polished draft: (5.5) the unverifiable "cheapest great day out… museum tickets" comparison replaced with the dossier-traceable "a round-trip to Ghent runs under €20 (SNCB, June 2026)"; (5.8) "paquebot" now carries an inline gloss ("(ocean-liner-style)"); (6.11) hero caption trimmed 22 → 16 words and frites caption 21 → 19 words. Revised verdict: **pass (gate: PASS — 0 fails, 0 warnings).**

## Audit metadata

- *Draft audited:* `/Users/jma/Documents/Claude/Treverra/outputs/Brussels/5-reasons-fly-into-brussels_draft_polished.md`
- *Brief consulted:* `/Users/jma/Documents/Claude/Treverra/outputs/Brussels/5-reasons-fly-into-brussels_brief.md`
- *Dossier consulted:* `/Users/jma/Documents/Claude/Treverra/outputs/Brussels/brussels_research_dossier.md`
- *Templates consulted:* `treverra_content_templates_v2.1.md`
- *Sidecar metadata:* `/Users/jma/Documents/Claude/Treverra/outputs/Brussels/5-reasons-fly-into-brussels_drafter_metadata.md`
- *Drafter version:* `post-drafter v1.2`
- *Drafter-flagged concerns (from sidecar):*
  1. **Image direction for items 1 and 2 is inferred, not dossier-sourced.** Dossier §9 has no transit or rail imagery; reasons 1 (airport train) and 2 (Brussels-Midi rail ring) needed markers, so minimal subject-and-mood markers were written and labeled "Direction inferred" inline. Items 3–5 map to §9 #4 (Galeries), #8 (Ghent Graslei), #3 (frites cone); hero is §9 #1 (Grand Place golden hour) per the brief's hero direction.
  2. **ETIAS fee — RESOLVED (admin edit, 2026-06-07).** Drafter originally inherited the dossier §4 €7-vs-€20 ambiguity and stated both figures; corrected post-draft to the settled fact from `reference/evergreen-facts.md` §2 (refreshed 2026-06-07): **€20**, valid 3 years, free under-18/over-70, "expected in late 2026" hedge with official-site pointer. Draft now matches the other two Brussels drafts. No reviewer action needed beyond the standard near-publish re-check.
  3. **Airport train fare presented as "about €11 one way"** per the dossier's reconciliation note (sources split between ~€5.40 base + ~€6.70 Diabolo supplement vs an all-in ~€10.80); the draft uses the budget-~€11 framing and explains the folded-in supplement.
  4. **Rule B terms handled inline, not via FAQ:** friterie/fritkot, lambic, gueuze/kriek, Brussels vs Liège waffle all carry first-use parentheticals in reason 5 (waffle distinction also appears with the two-style gloss). The five seeded FAQs were kept as the FAQ set per the brief; no cultural FAQ was added. QA should confirm inline treatment is judged sufficient. *(QA: judged sufficient for the reason-5 terms — see 5.8; one term outside that set, "paquebot" in reason 3, drew the Rule-B warning.)*
  5. **"It's also the cheapest great day out you'll have in Western Europe" (reason 4)** is an editorial superlative resting on the dossier's under-€10 fixed-fare claim (SNCB, June 2026). Owned per voice rules, but flagging in case the reviewer prefers it softened to a non-superlative. *(QA: graded warning — finding 1.)*
  6. **Inversion constraint verified:** the only occurrence of "cheaper to fly into Brussels" anywhere in the file is the seeded FAQ *question* text itself; the answer and the hook both carry the concession (Paris/Amsterdam often price lower, June 2026 snapshots). Body contains "isn't the cheapest city to fly into Europe" (negated, mirroring the approved meta_description) — no fare-undercut claim survives. *(QA: independently re-verified — info finding 9.)*
  7. **Thematic overlap guard (brief flag 4):** the draft argues the multi-reason traveler case only; no head-to-head Brussels-vs-Paris decision framework was built, leaving that ground to planner Card 07 if commissioned.
- *Editorial direction status:* `reviewer_approved` — thesis-adherence audited at fail-grade strictness
- *Audited:* `2026-06-07`
- *Meta issues:* None — all inputs well-formed (polisher report HTML comment treated as internal metadata and stripped before prose checks, per skill Step 3).
