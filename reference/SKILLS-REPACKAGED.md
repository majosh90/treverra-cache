# Repackaged Skills — path fixes (2026-05-30)

Three skills carried hardcoded old-machine paths. They've been copied, corrected, and repackaged as installable archives.

## What changed

Every path was moved from the old root to the restored root:

```
/Users/majoshua/Documents/Claude/Projects/Treverra/   →  /Users/jma/Documents/Claude/Treverra/
```

(The old layout had an extra `Projects/` level and, in a couple of places, a doubled `Treverra/Treverra/` — both collapsed correctly.) **Only path strings were touched; no skill logic was changed.**

| Skill | Path refs fixed |
|---|---|
| post-import | 9 (import-post.js, its .env, Outputs/<City>/, design handoff) |
| post-publish-flow | 13 (Outputs/<City>/, templates v2.1, qa-reviewer & import skill refs) |
| kiwi-cache-enricher | 1 (commented PARSER example in runbook) |

Verified: zero `majoshua` references remain; the import-script path now resolves to the rebuilt `Treverra/Import-Post/import-post.js`.

## Archives (in `Treverra/skills-rebuild/`)

`post-import.skill`, `post-publish-flow.skill`, `kiwi-cache-enricher.skill` — each is a zip archive of the skill directory (SKILL.md + references/scripts). They render with a one-click **Save skill** button. If you need a plain `.zip`, just rename the extension — the contents are identical.

To reinstall: remove/disable the old version of each skill, then install the corrected archive.

## Two caveats

1. **Cross-skill references.** `post-publish-flow` references the *other* skills' SKILL.md files by path (e.g. `…/Treverra/post-qa-reviewerv1.2/SKILL.md`, `…/Treverra/post-import/SKILL.md`). Those are informational — the skills actually resolve each other as installed plugins, not via the filesystem. The paths were normalized for consistency but don't need to exist on disk.
2. **`Outputs/<City>/` convention.** The corrected skills now look for per-destination working folders at `/Users/jma/Documents/Claude/Treverra/Outputs/<City>/` (dossier, brief, polished draft, QA report together). Create that structure going forward — e.g. `Treverra/Outputs/Porto/`. The restore put existing artifacts in `research/` and `drafts/`; move or re-generate them into `Outputs/<City>/` as you resume the pipeline.

## Related restores

- `Treverra/Import-Post/import-post.js` — rebuilt; see its README.
- `Treverra/treverra_content_templates_v2.1.md` — reconstructed (was missing); the skills hard-require it. Spot-check it against published posts.
