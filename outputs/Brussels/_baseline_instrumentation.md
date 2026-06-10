# destination-researcher baseline instrumentation — Brussels (BRU)
Run date: 2026-06-06

## Per-section tally
| Section | WebSearches | Page fetches |
|---|---|---|
| 0 IATA inference | 0 (BRU supplied) | 0 |
| 1 Gateway story | 4 | 1 |
| 2 Onward connections | 4 | 0 |
| 3 Anchor recs | 7 | 0 |
| 4 Factual anchors | 4 | 0 |
| 5 Practical notes | 3 | 0 |
| 6 FAQ | 1 | 0 |
| 7 Honest caveats | 5 | 0 |
| 8 Internal linking | 0 | 0 |
| 9 Image direction | 1 | 0 |
| 10 Open questions | 0 | 0 |
| **TOTAL** | **29** | **1** |

## Material volume
- Total WebSearch calls: 29
- Total web_fetch calls: 1
- Approx chars of search-result text ingested: ~92,800 (29 searches × ~3,200 chars avg; one search returned "no links" and was shorter, the rest returned a ~10-link block plus a synthesized summary)
- Approx chars of fetched-page text ingested: ~69,743 (single KAYAK BRU fare-route page; returned bloated, was not read in full — grepped for fare figures instead, but the full payload still transited the fetch)
- Approx TOTAL material chars ingested: ~162,500
- Approx material tokens (chars ÷ 4): ~40,600

## Output
- Dossier word count: 5,705
- Dossier approx tokens (words × 1.33): ~7,588

## Notes
- **Search budget:** 29 WebSearches against a 73 hard ceiling — ~40% of ceiling. Every section landed inside its per-section soft target (e.g., Section 1: 4 vs 4–8 target; Section 3: 7 vs 6–12; Section 7: 5 vs 4–8). No section hit a hard ceiling; no abort conditions fired. IATA inference was skipped entirely (BRU supplied), saving the ~2 inference searches.
- **The single web_fetch was low-value and expensive.** The KAYAK route page returned ~69.7K chars (~17.4K tokens) — by itself ~43% of all material tokens ingested — and exceeded the read limit, so it could not be read inline. The fare data it would have provided was already covered by the WebSearch result summaries (Expedia/momondo/Skyscanner/KAYAK figures). Net: this fetch was nearly pure overhead. A real optimization target — the skill rarely needs raw aggregator HTML when the search-result summaries already carry tier-anchored fare points.
- **Sections 8 and 10 used zero searches** (pure synthesis, as the skill intends). Section 9 used a single image-cue search.
- **flagged_issues of note:** 1 warning (the Brussels gateway thesis is weaker than the typical "cheapest way in" pattern — Paris/Amsterdam often beat BRU on direct airfare; dossier reframes the thesis as rail-hub positioning rather than airfare arbitrage, and flags this for brief-builder to avoid an honest-pricing overreach). Three info-level conflict reconciliations surfaced and were noted inline (ETIAS fee €7 vs €20; "Brussels population" municipality vs region vs metro; airport-train fare €5.40 vs €10.80). Section 8 first-in-cluster info flag. No blockers. Section 7 was NOT thin — comfortably cleared the ≥3-claims-across-4-sub-questions bar (one early reddit-targeted query returned no links and was re-run with better phrasing; both counted).
- **Required sections (1, 3, 4, 6) all populated substantively.** Section 3 carries 12 anchors across all categories; Section 4 fills every required field with Tier-1/Tier-2 sources; Section 6 has 12 FAQ candidates.
