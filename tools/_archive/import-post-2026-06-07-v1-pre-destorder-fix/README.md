# Import-Post

`import-post.js` — lands a polished + URL-pasted Treverra draft into Supabase as a **draft** (status: unpublished). Targets **dev** by default; the admin clicks Publish in `/admin/posts/{id}`.

> **Rebuilt 2026-05-30** from the `post-import` skill contract after the original was lost in a factory reset. It reproduces the CLI surface, the exact output strings the skills parse, and the documented DB behavior — but it is a reconstruction, not the original. **Run a `--dry-run` and confirm against the skill before trusting it for real writes.**

## Setup

```bash
cd Import-Post
npm install
cp .env.example .env      # then fill in the service-role keys
```

## Usage

```bash
node import-post.js <path-to-polished-draft.md> [--dry-run] [--yes] [--env dev|prod]
```

- `--dry-run` — validate + slug-check only, no DB writes. The skills always run this first.
- `--yes` — auto-accept an existing-slug overwrite (skips the interactive prompt).
- `--env` — `dev` (default) or `prod`. Prod requires retyping the project name and is meant to be run manually from Terminal, never by the skill.

## What it does

1. Reads the draft and parses YAML frontmatter.
2. Validates (7 steps): file readable → frontmatter parseable → required fields (`slug`, `title`, `meta_description`, `post_type`, `length_floor`, `destinations`) → slug/post_type shape → body meets `length_floor` → faqs/tags shape → **destinations valid** (IATA codes checked against the `airports` table).
3. Slug check against `posts`. On dry-run, reports conflict and stops.
4. Real write: INSERT a new post, or UPDATE an existing one **preserving `id`, `created_at`, `created_by`, `published_at`**. New posts land with `published_at = null` (draft).
5. Reconciles `post_destinations` (delete-then-insert the IATA rows). On a partial failure it prints a `PARTIAL WRITE` block and is safe to re-run (idempotent).
6. Redacts any JWT-shaped tokens from output (defense in depth).

## Frontmatter contract (expected in the polished draft)

```yaml
---
slug: 3-days-porto-portugal-starter
title: "3 days in Porto: a perfect Portugal starter"
meta_description: "..."
post_type: gateway-primer-itinerary   # one of the 5 known types
length_floor: 1500                     # min body word count
destinations: [OPO]                    # IATA codes (validated against airports)
tags: ["gateway", "itinerary"]
faqs:
  - question: "..."
    answer: "..."
hero_image_url: "https://..."
og_image_url: "https://..."
---
(body markdown here)
```

`post_type` and `length_floor` are validated but not stored. Everything else maps to `posts` columns.

## Reconstruction notes & known gaps

- **DB client:** uses `@supabase/supabase-js` with the **service-role** key. If the original used direct Postgres or the anon key under RLS, behavior is equivalent for a trusted server-side import but the connection detail differs.
- **Validation-step numbering** matches the one example the skill documents (step 7 = destinations valid); the intermediate step messages are reconstructed and may differ in wording from the original.
- **Env var names** (`SUPABASE_DEV_URL`, etc.) are this rebuild's convention — adjust if the original `.env` used different names.
- **Path mismatch:** the `post-import` / `post-publish-flow` skills still reference the OLD machine layout (`/Users/majoshua/Documents/Claude/Projects/Treverra/Import-Post/...`). This script now lives at `/Users/jma/Documents/Claude/Treverra/Import-Post/`. See `../../SKILLS-PATH-AUDIT.md` for the full list of skill paths that need updating before the skills can resolve this script and the drafts.
- **Missing dependency:** `treverra_content_templates_v2.1.md` (hard-required by several pipeline skills) was not recovered. Restore it before running the research/brief/draft skills.
