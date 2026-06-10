# PRD — User Auth, Email/Password (Build 3.4)

**Status:** DRAFT — pending Josh sign-off
**Date:** 2026-06-08 · **Pivot exposure:** none (fully model-independent) · **Depends on:** nothing; prerequisite for 3.5

## 1. Problem

Treverra has no user accounts — only the admin magic-link path. Saved searches (3.5) and any future personalization (alerts, preferred origin) need an auth foundation. The handoff ranks this as the largest chunk of launch-critical, decision-independent work; that still holds, with one caveat for Josh: confirm auth is actually launch-critical under the current launch definition, since its only near-term consumer is 3.5.

## 2. Scope

- **Sign-up, sign-in, password reset** (email/password via Supabase Auth — mostly configuration + UI).
- **Account page** (minimal v1: email, password change, sign out; placeholder for saved searches).
- **SignedIn / SignedOut gate components** for conditional UI.
- **Nav integration:** sign-in affordance in `PublicLayout` header (new since the handoff — the header now exists on every page including home).
- **No OAuth in v1** (deferred to Phase 1.5, per handoff).

## 3. Success criteria

1. A visitor can sign up, confirm email, sign in, reset password, and sign out — all flows verified end-to-end on dev.
2. **Admin path untouched:** magic-link login + `AdminGate` + the `is_admin` check keep working exactly as today (regression-test explicitly — same `AuthProvider` serves both).
3. New users gain access to NOTHING admin-gated and no additional table reads (RLS audit: signing up must not widen `authenticated`-role access unintentionally — several existing policies grant to `authenticated`; review each).
4. Auth state survives refresh; no flash-of-wrong-state on the homepage (the existing race-safe `onAuthStateChange` handler extends, per handoff — verify, don't assume).
5. Email templates (confirm, reset) carry Treverra branding and the production domain.

## 4. Constraints & facts (verified)

- `AuthProvider` already wraps the whole route tree (`App.tsx`); session management exists from the admin work.
- **RLS caveat found during homepage work:** policies like "Admins can view all posts" are granted to role `authenticated` with an admin check in the policy body — pattern is sound, but item 3's audit is mandatory because public signups make `authenticated` a public-reachable role for the first time.
- Supabase email: default sender works on dev; production sender/domain config is a launch-checklist item, not this build.
- Redirect URLs must cover dev + treverra.com (Supabase Auth config).

## 5. Plan

1. Branch `feature/user-auth` (after Josh pulls dev).
2. Supabase config: enable email/password, confirm-email flow, redirect URLs.
3. RLS audit of all `authenticated`-role policies (before exposing signup).
4. UI: auth pages, account page, SignedIn/SignedOut, header affordance.
5. End-to-end verification on dev incl. admin regression; PR.

## 6. Open questions

1. Email confirmation required before first sign-in, or allow immediate session? (Recommend: require confirmation — cheaper than retrofitting.)
2. Header treatment when signed out: "Sign in" link only, or also a sign-up CTA?
3. Is auth launch-critical now, or does it slide behind the pivot/multi-leg work? (Sequencing call, not scope.)
