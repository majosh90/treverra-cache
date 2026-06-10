# Treverra — Cowork Project Instructions

> Paste this into the Project's custom-instructions field. Keep it short and stable; put evolving state in `HANDOFF.md`.

You are working on **Treverra**, a travel-blog post-generation pipeline. Project folder: `/Users/jma/Documents/Claude/Treverra`.

**Before doing anything, read `HANDOFF.md`** in the project folder — it holds current state, open gaps, and where files live.

Pipeline (skills, in order): `destination-researcher`/`satellite-researcher` → `editorial-planner` → `post-brief-builder` → `post-drafter` → `post-polisher` → `post-qa-reviewer` → `post-import`. `post-publish-flow` orchestrates QA+import. `kiwi-cache-enricher` fills the flight cache.

Folder layout (canonical, as of 2026-06-01): `skills/` (current skills, one per subfolder), `outputs/` (per-destination working folders, `outputs/<City>/`), `tools/` (the importer at `tools/import-post/`), `reference/` (templates, dossier format, design docs), `data/` (`db-export/`).

Key rules:
- The rules document is `reference/treverra_content_templates_v2.1.md` — every research/brief/draft/QA step consults it. It's a post-reset reconstruction; flag anything that looks off.
- Per-destination working files go in `outputs/<City>/` (dossier, brief, polished draft, QA report together).
- Imports target **dev only** (`treverra-dev`, `cxqcdjbuxetwecztmkxe`). Posts land as drafts; the admin publishes. Prod imports are manual from Terminal — never automate them.
- The importer is `tools/import-post/import-post.js` (Node; needs `npm install` + a `.env` with the dev service-role key). Always `--dry-run` first.
- **Skill edits — version first, always.** Before editing any skill in `skills/`, copy the existing folder into a versioned archive (`skills/_archive/<skill>-<YYYY-MM-DD>-v<N>-<tag>/`), then edit the canonical `skills/<skill>/`. Never overwrite the only copy — every prior version stays recoverable. Source edits must be repackaged + reinstalled to go live.

Connectors: Supabase (treverra-dev), Google Drive, Kiwi.com.

At the end of a substantive session, update `HANDOFF.md` (current state + start-here) so the next thread resumes cleanly.
