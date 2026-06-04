# Treverra — First-Thread Kickoff Prompt

> Paste this as the opening message of the first thread in the new Treverra Project.

This is the first thread of the rebuilt Treverra project after a factory reset. Before any new content work, get the environment verified and the known gaps closed. Please:

1. Read `HANDOFF.md`, then `treverra_content_templates_v2.1.md` and one or two posts in `db-export/posts/` to load the conventions.
2. **Verify the importer:** in `Import-Post/`, confirm `npm install` has run, that a `.env` exists with `SUPABASE_DEV_SERVICE_ROLE_KEY` and `IMPORT_CREATED_BY` set (tell me if not — I'll paste the key), then run `node import-post.js db-export/posts/3-days-porto-portugal-starter.md --dry-run` and report what it prints. (Note: that file is a published export, not a polished draft — expect a frontmatter-shape note; the point is to confirm the script runs and connects.)
3. **Spot-check the reconstructed templates file** against the 8 exported posts: do the length floors, FAQ counts, cliché list, and frontmatter fields match what the live posts actually use? Flag any drift; propose fixes before we rely on it.
4. **Confirm the 3 corrected skills** in `skills-rebuild/` have been reinstalled (or remind me to do it). They replace versions that point at the old machine's paths.
5. Then tell me the cleanest next action — e.g. set up `Outputs/<City>/` for the next destination, or take an existing draft through polish → QA → import.

Don't start drafting new posts until 1–4 are confirmed. Keep me in the loop on anything that needs my input (keys, skill reinstall, templates drift).
