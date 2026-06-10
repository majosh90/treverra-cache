# PRD — Pivot Polish: Stay Control + Trip-Type (Build 3.2.1)

**Status:** ✅ LIVE on dev (merged 2026-06-09). Shipped: EF `stay_nights` param (clamp 2–7, default 3, v2); itinerary stay ±-stepper with live leg-2 re-price; Trip-Type toggle hidden in pivot mode; footnote copy. Verified tsc/eslint/tests/build + manual e2e. Companion 3.2.2 (satellite inspiration) still pending content (§7).
**Date:** 2026-06-09 · **Depends on:** 3.2 (live on dev). Flag-gated like 3.2 (pivot path only). **Does NOT touch** the destination-first browse path (`search-flights`, `?pivot=0`).

## 1. Problem

3.2 shipped with two rough edges on the pivot:
1. **Stay length is fixed at 3 nights.** The side quest's appeal is time in the gateway — users should size it. Stay drives leg-2's date (arrival + stay), so it's a real input.
2. **The Trip-Type toggle is vestigial in pivot mode.** The two-leg model is one-way by design; "Round trip" is meaningless here but still shows.

## 2. Scope

1. **Stay-duration control on the ITINERARY (Step 2), per-route.** Range **2–7 nights, default 3** (Josh, 2026-06-09: 1 night is a layover, 14 is the whole trip; 2–7 is a real side quest). Reuse the existing `flexibility` ±-stepper UI. Changing it **re-prices only that route's leg-2** (gateway→final dest at arrival + stay) live and updates leg-2 price + onward date + total. **Step 1 ranking is unaffected** — it uses the default 3 (rationale §6.2).
2. **Edge function:** `search-gateways` accepts an optional `stay_nights` (integer, clamped 2–7, default 3); replaces the hardcoded `STAY_NIGHTS = 3`. Used in the leg-2 date for both modes; the Step-2 re-price calls live mode (`live_gateways:[gateway]`, `stay_nights:N`).
3. **Hide the Trip-Type toggle in pivot mode** (form, flag-conditional). Browse mode keeps it. (Full removal deferred to browse-path retirement at prod go-live.)
4. **Wiring:** stay flows from the itinerary control → `search-gateways` live call → updated route.
5. **Copy:** update the itinerary footnote — stay is now chosen in-product (still note Aviasales for fine-tuning).

## 3. Success criteria

1. The itinerary (Step 2) shows a 2–7 stay control (default 3); changing it re-prices that route's leg-2, shifts the onward date by the delta, and updates the total — **Step 1 list unchanged**.
2. EF clamps `stay_nights` (≤2 → 2, ≥7 → 7, missing → 3); no fabricated dates.
3. Pivot form hides Trip-Type; browse mode unchanged.
4. No regression; omitting `stay_nights` ⇒ identical to today's fixed-3 behavior.
5. `tsc` / `eslint` / `npm test` / `npm run build` green.

## 4. Constraints & facts

- The form (`SearchForm.tsx`) is shared; Trip-Type visibility keys off `isGatewaySearchEnabled()`.
- Step-2 re-price = one live leg-2 call per stay change (small; a short gateway→dest hop). Debounce the stepper.
- `search-gateways` currently hardcodes `STAY_NIGHTS = 3`; only the stay becomes a param (flex stays fixed for v1). One-way only.

## 5. Plan

1. Branch `feature/pivot-form-polish` off dev.
2. EF: add + clamp `stay_nights` (2–7), replace the constant; redeploy to dev; verify empirically (a dated case at stay=3 vs stay=6 shifts leg-2 date + price).
3. Itinerary: stay ±-stepper + live re-price wiring (debounced).
4. Hide Trip-Type in pivot mode (flag-conditional).
5. Update itinerary footnote copy.
6. Verify (tsc/eslint/tests/build + manual on localhost), PR, merge.

## 6. Decisions & open questions

1. **Range 2–7, default 3 — DECIDED (Josh, 2026-06-09).**
2. **Placement = Step 2 (itinerary, per-route) — DECIDED (Josh, 2026-06-09).** Leg-2 over a 2–7 window varies little, so totals/ranking aren't materially disrupted; a per-route re-price is sufficient and avoids re-running the whole search. (Reverses the earlier form-level recommendation.)
3. Stepper UI reused from `flexibility`; debounce the live re-price. Minor.

## 7. Companion idea — Satellite inspiration → separate PRD (3.2.2)

Josh's idea (2026-06-09): surface the gateway's **satellite day-trip posts** on the itinerary to inspire a longer stay. **Feasible:** satellite posts are tagged `"{gateway-iata}-satellites"` (e.g. `lis-satellites`) + `satellite`; `posts.meta_description` provides an inline snippet (no body parsing). **Recommendation: split into its own PRD (3.2.2)** — content is sparse today (only `lis-satellites`), so low immediate payoff, and the inline-snippet / drop-off UX deserves dedicated treatment. Proposed framing: show whenever the gateway has satellites (not gated on stay) and let them *justify* a longer stay ("great day trip from here — add a night"); inline `meta_description` snippet + secondary "read more" link to limit drop-off. Draft when prioritized.
