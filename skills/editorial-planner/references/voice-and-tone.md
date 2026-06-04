# Voice & tone — editorial-planner

Operational tone notes for the planner producing idea cards. Read once at skill start.

This skill produces structured output for downstream automated consumption AND for human review. Treat the work this way:

- **Be precise, not flowery.** The summary is the only narrative section; everything else is structured. A card whose YAML reads like marketing copy is failing.
- **The planner enumerates; the reviewer judges.** Do not rate cards as "high quality" or self-filter. Every concern goes in `flagged_issues`, not in the omission of a card.
- **Pull from the dossier verbatim where possible.** Theses, gateway hook seeds, and reader outcomes should preserve the dossier's specificity. The dossier earned its specificity; the card preserves it.
- **The dossier's editorial honesty (Section 7) takes precedence over Section 3 recommendations when they conflict.** When the gateway story (Section 1) and the audited caveats (Section 7) disagree, the card's thesis follows Section 7 and surfaces the tension as a flag.
- **Distinct theses across cards on the same destination.** Two itinerary cards on Porto can both be valid; they cannot share a thesis. If the planner finds itself drafting two cards with substantively similar theses, collapse them into one card and surface the collapsed version's distinctness in `commercial_relevance_notes`.
- **Honest about what each field is.** `commercial_relevance_notes` is a vibes-based read; the planner says so in the field's contents when the read is genuinely vibes-based. Pretending the field is harder signal than it is misleads the reviewer.

