# PRD — Leg-2 Corridor Warming (enricher extension)

**Status:** DRAFT — pending discussion + sign-off.
**Owner:** Josh · **Date:** 2026-06-09 · **Lives at:** `majosh90/treverra-cache` (extends the kiwi-enricher service). **Tracked:** builds.md ops backlog.
**Depends on:** 3.2 (live). **SEQUENCED AFTER kiwi-ladder-M6** (builds Jun 12+, builder-v2 — decided 2026-06-09): the ladder restructures the cache's **date-band buckets** that leg-2's cache-first read depends on (§6.4), and both share the **free-server volume budget** (ladder = date axis, leg-2 = origin axis — they compound). Build leg-2 on the post-ladder, burned-in structure, not the current one. The **pruning rule (§6.1) is pure spec** and can be settled anytime; only the volume budget (§6.3) + integration check (§6.4) truly wait for the ladder. **Relates to:** PRD-kiwi-enricher-service.md (the service this extends), PRD-kiwi-ladder-M6.md.

## 1. Problem

3.2's **leg-2 (gateway → final destination) is priced mostly LIVE.** The kiwi-enricher only warms **NA-origin** corridors (leg-1: NA → destinations), so the destination's cache row rarely contains the gateway→dest fares the `search-gateways` EF wants for the computed `arrival + stay` date. Result: each dated pivot search fires up to the live cap (~12 Travelpayouts calls). That's the steady-state latency + cost + live-API dependence per search, and it grows with pivot traffic. (Confirmed in 3.2 validation: for NYC→Lisbon, only 1 of 17 routes had a cached leg-2; the other 16 went live.)

## 2. Insight — leg-2 corridors are just more enricher origins

The enricher writes **per-destination** cache rows (`origin → dest` fares, `cache_key = dest|region|window|trip_type`). The EF reads leg-2 **cache-first** from the destination's rows (`destination_iata = final_dest`, any region_filter, then matches `origin_iata = gateway`). So **warming leg-2 = running the enricher with the gateway cities as additional `flyFrom` origins**, for the final destinations. Same machinery; **no EF or site change** — the EF's cache-first leg-2 read hits automatically, and live fallback still covers the unwarmed tail.

## 3. Approaches

- **A — Enricher-warmed leg-2 corridors (recommend for v1).** Add gateway cities to the enricher's origins; warm a **pruned** set of `gateway → final-dest` corridors. Reuses proven infra (Python service, MCP client, `process_kiwi.py`, upsert), fills the cache-first path directly, zero EF/site change.
- **B — Short-TTL leg-2 cache of live EF results (complementary, defer to v1.1).** Have `search-gateways` write its *live* leg-2 results to a short-TTL store so repeat searches reuse them. Demand-driven (only warms what's actually searched), but needs a new write path from the EF + TTL management. Recommend **A now, B later** as a demand-driven top-up.

## 4. Scope (Approach A)

1. Add the **gateway cities** (the ~33 cached hubs — mostly European: BCN, MAD, OPO, FCO, AMS, LHR, …) as enricher origins for leg-2 warming.
2. **Prune the corridor set** (the crux — avoids a 33×33 ≈ 1,000-corridor explosion). Warm `gateway → dest` only for **feasible onward legs**. Since leg-2 is the short onward hop, the feasible pairs are overwhelmingly **intra-region** (European gateway → European final-dest). Candidate prune rule: same-continent (gateway.region == dest.region) and/or a distance/fare band. (Open Q1.)
3. Stay within the enricher's **good-citizen policy** for the free Kiwi MCP server — concurrency ≤2, jitter, exponential backoff, self-gated cadence. Cap the leg-2 corridor count to a volume budget.
4. **No EF/site change.** The cache-first leg-2 read benefits automatically; the `needs_live` cap (12) keeps the unwarmed tail bounded.
5. Dev-only writes; leg-2 corridor list lives in the `treverra-cache` repo (extend `corridors.md` or a sibling `leg2-corridors`).

## 5. Constraints & interactions

- **Volume on the free Kiwi MCP server is the binding constraint.** Leg-2 corridors multiply the enricher's call count; prune + cadence-gate aggressively.
- **Compounds with PRD-kiwi-ladder-M6** (20-rung date-band ladder, pending in builds/pending): origins × destinations × date-bands. The two must be planned together so combined volume stays polite — sequence and measure jointly, don't ship both blind.
- Per-search live calls are already bounded by the EF's `needs_live` cap (12) + the flex window; warming reduces *how often* they fire, it isn't a correctness fix.

## 6. Open questions

1. **Pruning rule for leg-2 pairs** — same-continent only? + a distance or onward-fare band? a hand-curated gateway→popular-dest matrix? *This is the key decision — it sets both volume and coverage.*
2. **Warmed set priority** — which gateways + which final-dests first (e.g. the European gateway → European final-dest pairs most relevant to the warmed Eastern-NA origin coverage)?
3. **Volume budget** — max leg-2 corridors/day on the free server, and how it sequences with kiwi-ladder-M6.
4. **Integration check (must verify on dev before shipping):** confirm the enricher's written rows (region_filter keys, window buckets, `trip_type='one_way'`) are actually matched by `search-gateways`' leg-2 read (which queries `destination_iata = dest`, `trip_type='one_way'`, any region_filter, then matches `origin_iata = gateway` within the leg-2 date window). Misaligned keys = warmed rows the EF never reads.
5. Approach B (short-TTL leg-2 cache) — include now or defer? (Recommend defer.)

## 7. Plan (sketch)

1. Settle §6 Q1–Q3 (pruning rule, warmed set, volume budget) — the discussion before build.
2. Run the §6 Q4 integration check on dev (warm one gateway→dest corridor manually, confirm `search-gateways` reads it cache-first — `leg2_source: "cache"`).
3. Extend the enricher with the leg-2 (gateway-origin) corridor set + pruning.
4. Burn-in: monitor MCP-server volume + cache-health; measure the drop in per-search live leg-2 calls (the success metric).

## 8. Success criteria

1. For a warmed gateway→dest pair, a dated pivot search returns that route's leg-2 from cache (`leg2_source: "cache"`), not live.
2. Measurable reduction in live leg-2 calls per search on warmed corridors (target: the common European gateway→European-dest pairs served from cache).
3. Enricher stays within good-citizen limits (no 429s; volume budget respected); dev-only; prod untouched.
4. No regression to leg-1 warming or to the live fallback for unwarmed pairs.
