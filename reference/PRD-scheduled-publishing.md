# PRD — Scheduled Publishing (admin)

**Status:** SIGNED-OFF (2026-06-09) — ready to build on `feature/scheduled-publishing`. All four product decisions closed; implementation map re-verified against the restructured `site/` (2026-06-09).
**Date:** 2026-06-08 · **Depends on:** none (model-independent; can build now — no queue position required) · **Decision:** native-admin path + in-admin calendar (decided 2026-06-08)

## 1. Problem

The content pipeline now produces posts faster than they should go live. Publishing today is binary and immediate — admin sets `published_at = now()` (Publish) or `= null` (Unpublish). There's no way to queue a finished post to go live on a chosen future date, and no view of what's lined up. We want: (a) set a publish date/time when finishing or importing a post, and (b) a calendar to see the schedule.

## 2. Key insight — the scheduling engine already exists

There is **no `status` column**; publish state is entirely `published_at`. Every public read gate already filters:

```
published_at IS NOT NULL AND published_at <= now()
```

— in the RLS policy ("Published posts are publicly readable") **and in every public read hook**: `useBlogList`, `useBlogPost`, `useDestinationCards`, `useLatestGuides`, and `usePostsByDestination` all apply `.not("published_at","is",null).lte("published_at", now)` (verified 2026-06-09 against the restructured `site/`). No public surface leaks a future-dated post. The site is a Vite SPA querying Supabase live on every load (no SSG/build step to invalidate); the sitemap is a dynamic edge function.

**Consequence:** setting `published_at` to a *future* timestamp already produces correct scheduled-publish behavior for free — the post is hidden from the public until that moment, then appears on the next read. **No cron, scheduled task, pg_cron, edge function, or external poller is needed.** This build is UI + the import flag, not new infrastructure.

This is why the Cowork/Code-scheduler path was rejected: it would poll Supabase to "flip a post live" at time T, but the `now()` comparison already does that on every read. An external scheduler would be redundant, would only fire if the environment is awake at publish time (silent misses — the lesson from migrating the Kiwi enricher off the Cowork scheduler), and would mean an automated process writing to **prod** on a cadence — against the "never auto-publish to prod" guard. Native keeps the human setting the date by hand; the DB does the reveal.

## 3. Must-fix: three-state model (latent bug)

Admin currently computes `isPublished = post.published_at !== null` in **four spots** (verified 2026-06-09): `PostEditForm.tsx:101`, `PostRowActions.tsx:51`, **`PostListItemMobile.tsx:14`** (the mobile admin row — easy to miss), and implicitly `useAdminPostsList` ordering (`.order("published_at", {ascending:true, nullsFirst:true})`, which puts drafts first and would interleave Scheduled with Live). Once a future `published_at` is allowed, a post scheduled for next week reads as **"Published"** in admin while invisible to the public — misleading. Scheduling **requires** replacing the boolean (in all four spots) with three states, compared against `now()`:

- **Draft** — `published_at IS NULL`
- **Scheduled** — `published_at > now()` (set, but in the future)
- **Live** — `published_at <= now()`

This is the load-bearing change; the picker and calendar sit on top of it.

## 4. Scope

**Admin edit form / row actions**
- Keep the existing Publish-now and Unpublish mutations (don't regress the common path). **Note there are two publish code paths** (verified 2026-06-09): hook-based `usePublishPost`/`useUnpublishPost` in `useAdminPostsList.ts` (used by `PostRowActions`), and inline mutations in `PostEditForm.tsx:261/284`. The Schedule action must be added to **both** so the list/row and the edit form stay consistent.
- Add a **date+time picker** → "Schedule" sets `published_at` to a chosen future timestamp. Reuse the existing publish mutation pattern (validate-first, then update). The shadcn day-picker at **`src/components/ui/calendar.tsx` already exists** — reuse it for date selection; add the time control alongside. Timezone: display/select in `America/Argentina/Buenos_Aires`; store UTC. **Time granularity:** half-hour marks only (`:00` / `:30`). **Future-only:** the picker rejects past/now times with a clear message ("To publish immediately, use Publish") — no back-dating in v1.
- Surface the three states (Draft / Scheduled / Live) in the edit header, the row badge, and the list filter. A Scheduled post shows its target time and is editable/cancellable (set back to Draft).

**Import tool (`tools/import-post/import-post.js`)**
- Add optional `--publish-at <ISO>` flag *and* frontmatter `published_at` passthrough, so a publish time can be set at import. Default behavior unchanged: no value → imports as Draft (still hardcoded `published_at: null` at `import-post.js:299`, prints `Status: draft` — verified 2026-06-09). On update, the tool already preserves an existing `published_at`, so re-importing a scheduled post keeps its schedule.
- Validate it parses to a valid future timestamp; reject past values with a clear error (past = "just publish normally"). Dev-only target unchanged; prod stays the manual Terminal command.

**Calendar (in admin)**
- **Standalone admin route** `/admin/calendar` — net-new; slots into the existing `createBrowserRouter` admin block in `App.tsx` (currently `/admin/login`, `/admin`, `/admin/posts`, `/admin/posts/:id`), gated by the same `AdminGate`. The posts list stays the workhorse. Month view listing posts by `published_at` (Scheduled in one treatment, already-Live in another). Click-through to the post's edit page. Reads the same `posts` rows admin already has access to — no new table, no new policy. **Note:** `ui/calendar.tsx` is a single-date day-picker; the month *overview* needs day-cell markers/modifiers (or a light custom month grid), not a new calendar dependency.

**Out of scope (v1):** active publish-time side-effects (cache purge, social cross-post, newsletter blast, SSG rebuild). None exist today. **If any of these is ever added, the answer changes** — that's the trigger that would justify a real scheduled job, and it should reopen this decision.

## 5. Data / infra

- **No schema change required.** `published_at timestamptz` already exists and already carries the semantics. (Optional, low priority: a comment or CHECK documenting the three-state convention — not required to ship.)
- **No new RLS.** Existing policies are already correct for future timestamps (public gate uses `<= now()`; admin sees all).
- **No new edge function / cron / scheduled task.**

## 6. Success criteria

1. Setting a future `published_at` in admin hides the post from the public blog list and direct URL; it becomes publicly visible after that time with no manual action (verified by setting a +2-minute time and re-querying as anon).
2. Admin clearly distinguishes Draft / Scheduled / Live; a future-dated post never reads as "Published/Live" in admin.
3. Scheduling is reversible from admin (Scheduled → Draft, or reschedule) with no public exposure in the interim.
4. `import-post.js --publish-at` / frontmatter sets the time at import; omitting it imports a Draft exactly as today (no regression).
5. Calendar shows scheduled + live posts by date and links to edit.
6. No regression to immediate Publish / Unpublish.

## 7. Decisions (resolved 2026-06-08)

1. **Calendar surface** — ✅ standalone admin route (`/admin/calendar`); posts list stays the workhorse.
2. **Picker granularity** — ✅ date+time, time limited to half-hour marks (`:00` / `:30`).
3. **Past-time guard** — ✅ disallow past/now times in the picker (no back-dating in v1); immediate publish stays on the Publish button.
4. **Bulk scheduling** — ✅ out for v1; revisit if the queue gets deep.

All four open questions are now closed. No open product decisions remain — PRD is ready for sign-off.

## 8. Working-rules adherence

- PRD sign-off before code. Build on `feature/scheduled-publishing` after Josh pulls dev; Josh pushes/merges PRs; Lovable deploys dev.
- No DB migration expected; if the optional CHECK/comment is added, mirror SQL in `site/supabase/migrations/`.
- Prod publishing remains manual — this build does not introduce any automated prod write.
- Open product decisions (§7) surfaced, not resolved unilaterally.
