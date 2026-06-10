# PRD — destination-researcher efficiency pass

**Owner:** Josh · **Status:** M1/M2/M3 EDITS APPLIED TO SOURCE 2026-06-06 — pending repackage+reinstall to go live; M4 deferred · **Date:** 2026-06-06
**Targets:** the `destination-researcher` skill (`skills/destination-researcher/`) and its `references/research-patterns.md`
**Does NOT touch:** dossier output contract, the 11-section template, or any downstream skill (editorial-planner → … → post-import). Output stays byte-compatible.

## 1. Problem

`destination-researcher` produces a high-quality dossier (verified again on Brussels, 2026-06-06: all 11 sections, 12 anchors, passes the planner Step-1 gate the external-LLM dossier failed). The question is whether we can produce the same dossier for fewer tokens / less cost. Before optimizing, we instrumented one real run to replace assumptions with measurements — because the pre-measurement cost model was wrong by ~8× and pointed at the wrong lever.

## 2. Measured baseline (Brussels/BRU, 2026-06-06)

Single inline run, faithful to current architecture. Instrumentation: `outputs/Brussels/_baseline_instrumentation.md`.

| Metric | Pre-measurement model | **Measured** | Note |
|---|---|---|---|
| Live WebSearches | ~35 | **29** | inside soft targets; 73-ceiling ~40% used |
| Page fetches | ~17 | **1** | skill rides search *summaries*, rarely fetches |
| Material ingested | ~140K tok | **~40.6K tok** | model 3.5× too high |
| Output (dossier) | ~7.6K tok | **~7.6K tok** | exact |
| **Total run cost** | ~1.2M tok | **~151K tok** | run-reported usage; model ~8× too high |

**Why the model was wrong:** (a) the skill almost never fetches pages — it synthesizes from WebSearch result blocks, so the "heavy fetch" assumption was inflated; (b) prompt caching kept context re-processing modest, so the feared quadratic blow-up didn't occur. A full run costs **~150K tokens, not ~1.2M**. (Cross-check: the figure billed to Josh's session meter; verify there if desired.)

**Standout finding:** the single page fetch — a KAYAK fare page — was **17.4K tokens, ~43% of all material, and near-pure overhead** (it exceeded the read limit; the fares were already in the search summaries). The fattest, lowest-value item in the whole run is one aggregator fetch.

## 3. Goals / success criteria

1. **Quality unchanged** — the gate, not negotiable. Optimized output must still: populate all required sections (1, 3, 4, 6) substantively, pass the planner Step-1 gate, stay clean on the cliché filter and honest-pricing language, and match the un-optimized dossier on a side-by-side spot-check. Measured against this Brussels baseline + one fresh destination.
2. **Lower cost per run**, prioritized by ROI (§5). Target: **≥40% cost reduction** from M1+M2+M3 alone (the cheap/safe set), quality held.
3. **Headless-compatible** — no mid-run prompts, no new hard-required inputs (the skill must keep running unattended).
4. **Reversible** — each milestone independently shippable and revertible; M4 gated behind a measured net-positive.

## 4. Non-goals

- No change to the dossier template, section contract, or downstream skills.
- Not chasing the 73-search ceiling down — search *count* is already modest (29); cutting searches attacks the quality we just verified. The target is cost per unit of research, not less research.
- Not rebuilding the skill as a code service (it's judgment-heavy, unlike kiwi-enricher — keep it an agent skill).

## 5. Levers, reordered by measured ROI

Instrumentation flipped the original priority order. The big architectural refactor (subagent fan-out) is demoted; cheap swaps lead.

### M1 — Model routing (biggest *dollar* lever, lowest effort)
At ~150K tokens/run, the cheapest win is **running the skill on Sonnet instead of Opus** (~4–5× cheaper, token-neutral), reserving Opus only for §7 (honest caveats / counter-framing — the one high-judgment section). Sections 0–6, 8–10 are mechanical-to-moderate synthesis that Sonnet handles.
- **Est. impact:** ~50–70% off the *bill* (not token count); quality risk concentrated in §7, mitigated by keeping it on Opus.
- **Effort:** trivial (invocation/config), assuming the skill can be pinned to a model and §7 escalated.
- **MEASURED — Valencia/VLC, single Sonnet subagent, no escalation (2026-06-06):** 48 searches, 1 (dead) fetch, ~50K material, **9,194-word dossier**, **~136K subagent tokens** vs the Brussels/Opus baseline's ~151K. At Sonnet's ~5× lower per-token price, that's **~80% cost reduction** even though Sonnet did *more* work. **§7 quality holds** — all four sub-questions richly populated (16 sourced claims), sophisticated tone coda (condescension trap + the inverse oversell risk + overtourism handled with care). **Verdict: ship all-Sonnet; Opus §7-escalation NOT needed on this evidence.** Two concerns to fix alongside (see below).
- **Concerns surfaced — both guardrails DEFERRED 2026-06-06 (Josh):** revisit after a full pipeline run; track over-write inflation empirically rather than capping pre-emptively.
  1. **Over-writing / stop-rule drift.** 9,194 words is 3.7× the template's 1,500–2,500 typical; §3 hit 2,199 (target 600–900) and §7 hit 1,578 (target 200–400). Sonnet also over-searched (48 vs 29). **Decision:** accept for now — the extra content is often meaningful discoveries that may *fuel downstream editorial directions* (planner/brief), a plus. **Track instead:** during the next full pipeline run, measure how much the long dossier inflates each downstream skill's cost; cap only if the inflation outweighs the editorial value. Partly pre-existing (Brussels/Opus also ran long at 5,705).
  2. **Citation-integrity slip.** §7 cited a Valencia overnight-tourist stat as "(InvestPorto trajectory data — local equivalent)" — InvestPorto is the *Porto* bulletin; a borrowed/fabricated source label. **Decision:** guardrail deferred with the above. **Interim watch:** during the full pipeline run, confirm whether `post-qa-reviewer` flags mis-attributed sources on a non-Porto dossier; if it doesn't, that's the trigger to add the provenance check.
- **Confound (honest):** n=1 per model on *different* cities; length is partly destination-driven. To isolate model-vs-destination cleanly, a controlled re-test (same city both models) would help but is likely not worth it — the ~80% price gap dominates either way.

### M2 — Kiwi connector for §1 fares + kill the aggregator fetch (biggest *token* lever, low risk)
Replace transatlantic fare research in §1 (KAYAK/Skyscanner/Momondo search+fetch) with structured Kiwi.com `search-flight` calls — the connector already in the project (`kiwi-cache-enricher`, `mcp.kiwi.com`). Crucially, **forbid the raw aggregator page fetch** — the search summaries already carry tier-anchored fares.
- **Est. impact:** removes the 17.4K-token fetch (~11% of the run) + ~2–3 fare searches → **~13–16%/run**, token *and* dollars.
- **Scope honesty:** Kiwi is NA-origin-corridor focused, so this swap covers §1 transatlantic fares (and possibly §2 onward *air*). §2 onward **rail** stays on operator pages (CP, Renfe, etc.) — Kiwi is not the source there. See open question Q3.
- **MEASURED — spike 2026-06-06 (NYC→VLC and NYC→MAD, round-trip economy, ~8wk out):** Fares are usable and accurate — VLC cheapest ~$756 / median ~$985 (≥1 stop always); MAD cheapest ~$709 nonstop. They **empirically confirmed Valencia's §1 reframe** (no nonstop, modest-to-negative fare advantage vs Madrid). **BUT the raw `search-flight` payload is 18–32K tokens per corridor — *bigger* than the 17.4K aggregator fetch we're removing.** Calling Kiwi inline from the skill backfires the same way; even parsing it out-of-context cost ~82K Haiku tokens. **→ A live inline Kiwi call is the wrong design.**
- **REVISED M2 DESIGN — read the cache, not live Kiwi.** The project already maintains `search_cache` (treverra-dev), populated by kiwi-cache-enricher / the kiwi-enricher service, holding **normalized** fares (a few numbers, not a 32K payload). §1 should pull a compact fare summary via a small SQL read (min/median/percentile of the `results` price field), at near-zero context cost — and the fares then **match what the live Treverra site shows** (consistency bonus). Spike confirmed the table: keyed by `destination_iata / region_filter / date_window_bucket / trip_type`, `results` jsonb carries per-itinerary `price` (+more).
  - **Coverage gap (real):** cache covers the corridors list — MAD/LIS/BCN/AMS/CDG/OPO/DUB all present and fresh (2026-06-04) — but **the just-researched destinations VLC and BRU were absent.** New research destinations often won't be pre-cached. Note the *alternative* side of the gateway-vs-alternative comparison is almost always cached even when the gateway isn't.
  - **Recommended flow:** (1) at research start, add the destination corridor to the enricher and warm the cache; (2) §1 reads the normalized summary from `search_cache`; (3) fallback if uncached = WebSearch summaries (never the aggregator page fetch, never a live inline Kiwi call).
  - **trip_type caveat:** the cache currently stores `one_way` (matches enricher behavior); §1 frames round-trip. Either §1 cites one-way "from $X (recent low)" lows, or add a round-trip enrichment variant. Resolve during build.
- **Net:** Q3 answered — the data is there and usable, but the lever is "read pre-normalized cache," not "call Kiwi live." Slightly more plumbing than the original M2, same/better savings, plus site-consistency.

### M3 — Evergreen reference cache (cheap consistency win)
A small project reference file (e.g. `reference/evergreen-facts.md`, FX rate refreshed monthly + ETIAS/Schengen status + member list) the skill reads instead of re-searching. The Brussels, Dublin, and Paris runs each independently re-derived and re-flagged the *same* facts (ETIAS €7-vs-€20, FX rate, etc.) — three info reconciliations again this run.
- **Est. impact:** ~3–4 fewer searches → **~3–6%/run**, plus fewer repeated flags and cross-dossier consistency.
- **Effort:** low; needs a refresh owner/cadence (monthly) so it doesn't go stale and silently corrupt facts.
- **BUILT 2026-06-06:** `reference/evergreen-facts.md` created with current data — USD→EUR ≈ €0.87, USD→GBP ≈ £0.745; **ETIAS resolved to €20** (settles the €7-vs-€20 flag Dublin/Paris/Brussels/Valencia all raised), Q4-2026 launch; Schengen 29-member roster + Ireland-non-Schengen / 90-180 callouts. Includes a >40-day staleness guard. **Monthly refresh scheduled** as task `refresh-evergreen-facts` (1st of month, 09:00). **Pending (batch step):** wire the skill's §4 to read this file instead of searching.

### M4 — Subagent fan-out (DEMOTED — conditional, has a trap)
Originally the headline lever; measurement undercut it. The re-processing it attacks turned out small (caching handles it). **The trap:** naive fan-out makes each section subagent re-read the rule files (~18–30K of templates/research-patterns/voice) — ×N sections that could cost **more** tokens than the monolith saves.
- **Residual value:** wall-clock (this run took ~8.5 min) and quality robustness on long runs — **not** token savings.
- **Only viable as:** a two-phase design (one scout pass resolves IATA + local sources + distills the rules into compact per-section instructions; section subagents get only their slice, never the full rule files) AND only if run volume makes the speed/robustness worth the build.
- **Recommendation:** defer behind M1–M3; build only if §11-Q1 (volume) and a prototype show net-positive.

### Combined estimate
M1+M2+M3 (the safe set): **~55–70% lower cost per run**, quality held, low effort. M4 adds speed, not savings, and only if justified by volume.

## 6. Constraints / design rules

- **No-invention rule** holds — M2 must not let Kiwi data paper over missing gateway reasoning; it feeds §1 pricing only.
- **Honest-pricing language** — Kiwi fares enter the dossier with the same "from $X (recent low), {date}" framing, never "live price."
- **M4 rule-distillation is mandatory if M4 ships** — section subagents never load the full rule files; the orchestrator passes a compact slice. Otherwise M4 is net-negative (the measured trap).
- **Read-only on inputs; dossier output contract unchanged** — downstream skills must not notice.

## 7. Risks

| Risk | Mitigation |
|---|---|
| Sonnet degrades §7 or subtle voice/cliché compliance (M1) | Keep §7 on Opus; quality gate (§3.1) on a side-by-side before cutover; revert = re-pin model |
| Kiwi corridor gaps / NA-origin-only limits §1 coverage (M2) | Scope M2 to transatlantic §1 only; fall back to WebSearch summaries (not page fetch) where Kiwi is thin |
| Evergreen cache goes stale → corrupts "facts" (M3) | Monthly refresh owner + cadence; cache only genuinely slow-moving facts; date-stamp the file; skill flags if cache older than N days |
| M4 fan-out duplicates rule-file reads → costs more (M4) | Mandatory rule-distillation design; prototype + measure before committing; defer if not net-positive |
| Optimizations drift the dossier contract | §3.1 gate + downstream no-notice check on every milestone |

## 8. Build plan (sequenced; each milestone independently shippable)

1. **M1** — pin skill to Sonnet, escalate §7 to Opus; run quality gate on Brussels + 1 fresh city vs baseline. *(lowest effort, biggest $)*
2. **M2** — wire §1 fares to Kiwi `search-flight`; forbid aggregator page fetches in `research-patterns.md`; gate.
3. **M3** — add `reference/evergreen-facts.md` + refresh cadence; point §4 queries at it; gate.
4. **Measure** — re-instrument a fresh run; confirm ≥40% (target ~55–70%) cost reduction, quality held.
5. **M4 (conditional)** — only if §11-Q1 volume justifies: prototype the two-phase scout + rule-distilled section subagents; measure net token delta before committing.

## 9. Open questions — RESOLVED 2026-06-06

1. **Run volume:** ~**5 dossiers/week** (~20/month), expected to grow once scheduling kicks in (the savings are what unlock scheduling). This justifies the M1–M3 set clearly; M4 stays deferred until volume is proven higher.
2. **Model-quality tolerance:** **Yes** — run the skill on Sonnet, escalate §7 to Opus (M1). Note the execution nuance in §12.
3. **Kiwi coverage for §1:** Expected to cover ("should"). Treated as a **pre-build verification spike** (§12), not an assumption — M2 keeps the WebSearch-summary fallback where Kiwi is thin. §2 rail stays on operator pages.
4. **M4 — defer:** Confirmed. Build M1–M3, re-measure, revisit M4 only if volume rises materially.

## 12. Remaining pre-build checks

- **M1 execution nuance.** A skill run "on Sonnet" means invoking the whole skill inside a single **Sonnet subagent** (skills otherwise run inline at the session model). §7-on-Opus is *not* a free toggle inside a Sonnet run — it needs either a nested Opus call for §7 or a separate Opus pass. **Cheapest first cut:** run the entire skill on Sonnet with **no** escalation, then quality-gate §7 specifically; only add the Opus escalation if §7 measurably degrades. Keeps M1 near-trivial and stays measure-first. (A single Sonnet subagent re-reads the ~30K rule files once — fine for one subagent; the duplication trap only bites M4's many-subagent fan-out.)
- **M2 Kiwi spike (gates Q3).** Before wiring M2, run a `search-flight` call on 1–2 representative NA→destination corridors and confirm the fares match what §1 needs (tier-anchored, datable). If Kiwi is thin for a corridor, M2 falls back to WebSearch summaries (never the aggregator page fetch).

## 10. Notes

- Baseline artifacts: `outputs/Brussels/brussels_research_dossier.md` (the dossier) + `outputs/Brussels/_baseline_instrumentation.md` (the measurement). Brussels doubles as the apples-to-apples proof vs. the weak external-LLM dossier.
- This PRD followed the measure-first protocol deliberately: the pre-measurement estimate was ~8× too high and pointed at M4; instrumentation reordered the whole stack. Re-measure after M1–M3 rather than trusting these estimates.
