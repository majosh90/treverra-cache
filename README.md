# Treverra — Post-Generation Pipeline

Restored 2026-05-30 after a factory reset. The pipeline **skills are intact**; the posts live in Supabase and were exported here.

## Layout (canonical, 2026-06-01)

`skills/` (one current skill per subfolder) · `outputs/` (per-destination working folders, `outputs/<City>/`) · `tools/import-post/` (the importer CLI) · `reference/` (templates, dossier format, design/handoff docs) · `data/db-export/` (DB export). Imports stay **dev-only**; prod is a manual Terminal step.

## Pipeline (skills, in order)

`destination-researcher` (or `satellite-researcher`) → `editorial-planner` → `post-brief-builder` → `post-drafter` → `post-polisher` → `post-qa-reviewer` → `post-import` → `post-publish-flow`. Supporting: `kiwi-cache-enricher` (fills `search_cache` with flight data).

## What was restored

- `research/destination_research_dossier_template.md` — the dossier input format `post-brief-builder` consumes (Drive backup).
- `outputs/Porto/3-days-porto-portugal-starter_draft_v2.md` — a pre-publish draft with image markers (Drive backup).
- `db-export/posts/*.md` — all **8 published posts** exported verbatim from `treverra-dev` (frontmatter + body). High fidelity.
- `db-export/post_destinations.json` (16), `subscribers.json` (2), `admin_emails.json` (1).

## Database

- `treverra-dev` (Supabase, ACTIVE) — source of the exports above. Tables: posts (8), post_destinations (16), search_cache (119, not exported — cache), airports (436, not exported — reference), subscribers (2), admin_emails (1).
- `treverra-prod` (Supabase, INACTIVE) — not exported. Reactivate in Supabase if a prod copy is needed.

## Importer

- **`tools/import-post/import-post.js`** — the CLI tool the `post-import` skill wraps (moved here from `Import-Post/` in the 2026-06-01 reorg). Run `npm install` in `tools/import-post/` once, keep a `.env` with the dev service-role key, and always `--dry-run` first.
- `.env` / Supabase keys live in `tools/import-post/.env` (gitignored) — recreate from the Supabase dashboard if lost; do not reconstruct from memory.

> Caveat: the dossier template and Porto draft came through a lossy Google-Docs conversion and were auto-cleaned; spot-check formatting. The DB-exported posts are verbatim.
