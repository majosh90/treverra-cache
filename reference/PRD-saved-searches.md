# PRD — Saved Searches (Build 3.5)

**Status:** DRAFT — pending Josh sign-off. **Sequenced last:** after 3.4 (auth) and after the form shape stabilizes (3.1 minimum; ideally post-pivot/3.3).
**Date:** 2026-06-08 · **Depends on:** 3.4; form stability

## 1. Problem

Searches are ephemeral; a returning user re-builds every query from scratch. Saved searches are the first retention feature and the seed for future fare alerts.

## 2. Rescope vs. the May 29 handoff (important)

The handoff's hardest requirement — migrating anonymous localStorage search *history* to `saved_searches` at signup with idempotency care — **rests on a feature that does not exist.** Verified: localStorage holds only the saved home airport and a results-view preference; there is no anonymous search history in the current build. Accordingly, v1 is rescoped to **save-on-demand**:

- Signed-in users get a "Save this search" action on the results view.
- Account page lists saved searches; each re-runs via a prefilled deep link (extend the existing `?destination=` prefill to encode full SearchParams).
- The only anon→auth carryover worth doing: offer to attach the localStorage home airport to the new account profile at signup (one field, trivially idempotent).
- Anonymous search *history* is a separate future feature; if it's ever built, the migration problem returns — design the `saved_searches` schema so history rows could coexist (a `kind` column costs nothing now).

## 3. Scope

- `saved_searches` table: `id, user_id, params jsonb, label, kind ('saved'), created_at, last_run_at`. RLS: owner-only CRUD, no anon access.
- Save button (results view, SignedIn-gated), account-page list (rename, delete, run), full-params deep-link encoding.
- **Schema-versioned params:** store a `params_version` so form-shape changes (3.3 unified origin) don't strand old rows; a loader that migrates-on-read. Post-decision, `params` must capture the **origin region** (required tier) + optional finer point + the **two-leg structure** (gateway + leg-2 destination, stay duration) so a re-run reproduces the full multi-leg search, not just a single-leg query.
- **Profile carryover (extends the home-airport note in §2):** alongside attaching the localStorage home airport at signup, optionally store the user's **preferred origin region** on the profile — it seeds the geo-default override on return visits. One field, trivially idempotent.

## 4. Success criteria

1. Save → appears in account list → re-run reproduces the identical search (params round-trip tested, including dates/flex/region).
2. RLS verified: user A cannot read/write user B's rows; anon gets nothing.
3. A saved search from before a form change still loads (params_version migration path exercised in a test).
4. No regression to anonymous search flow.

## 5. Open questions

1. Cap per user (recommend: 20, soft).
2. Should saving be offered to signed-out users as a sign-up hook ("Sign in to save this search")? (Recommend: yes — it's 3.4's best conversion surface.)
3. Label auto-generation ("LIS · Jul 23–Aug 6 · from NYC") vs. user-typed.
