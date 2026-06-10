---
name: post-import
description: Imports a polished + URL-pasted Treverra blog post markdown file into the dev Supabase database as a draft. Wraps the existing `import-post.js` CLI tool that lives at `/Treverra/tools/import-post/import-post.js`. Always targets dev — prod imports remain a manual Terminal command and this skill refuses them. Use this skill whenever a polished draft has been admin-reviewed (image URLs and credits filled in) and is ready to land in `/admin/posts` for final review and Publish. Trigger phrases include "import the {destination} post", "import this draft", "run the import on {file}", "land it in dev", "push the draft to Supabase".
---

# Post Import (v1)

## What this skill does

This skill is the automated post-import step of the Treverra blog content pipeline. It takes a polished + URL-pasted draft (output of `post-polisher` after the admin has filled in real image URLs and credits) and lands it in the **dev** Supabase database as a draft, ready for the admin to review at `/admin/posts/{id}` and click Publish.

Mechanically, the skill wraps the existing `import-post.js` Node CLI tool at `/Users/jma/Documents/Claude/Treverra/tools/import-post/import-post.js`. The CLI is built, tested, and operational — it handles all validation, RLS-aware writes, slug-conflict detection, partial-write recovery, and secret redaction. This skill does NOT reimplement any of that. It exists to:

1. Resolve a destination word (e.g., "Madrid") or absolute path to the correct polished draft file.
2. Refuse prod imports under any framing (hard guard — see below).
3. Run a **dry-run pass first** so slug conflicts can be confirmed conversationally inside chat rather than blocking on the script's interactive Terminal prompt.
4. Run the real write and surface results in a structured way.

Treverra's prod imports stay manual. The user runs `node import-post.js <path> --env prod` from Terminal himself for prod, where the script's own prod-confirmation prompt forces him to retype the project name.

## What this skill does NOT do

- It does NOT target prod. Ever. See "Hard guards" below.
- It does NOT reimplement validation, slug uniqueness checks, or DB writes — the script handles all of it.
- It does NOT publish the post. The post lands as a draft; the admin clicks Publish manually in `/admin/posts/{id}`. That's the editorial gate.
- It does NOT run QA. If you need QA before import, invoke `post-publish-flow` instead, which orchestrates `post-qa-reviewer` → `post-import`.
- It does NOT batch-import multiple files. One file per invocation.
- It does NOT read `.env` or handle secrets directly. The script does that.
- It does NOT modify the draft, brief, or dossier files on disk.

## Inputs the skill expects

The user invokes this skill with **one of**:

1. **A destination word** (e.g., "Madrid", "Tallinn", "Porto"). The skill fuzzy-matches it against subfolder names in `/Users/jma/Documents/Claude/Treverra/outputs/` (case-insensitive prefix match works; if multiple matches, ask once).
2. **An absolute file path** to the polished draft (e.g., `/Users/jma/Documents/Claude/Treverra/outputs/Madrid/3-days-madrid-spain-starter_draft_v2_polished.md`).

If a destination word is given, the skill locates the polished draft as the first file in the matched folder whose name matches `*polished*.md` (case-insensitive glob). If multiple polished candidates exist, ask the user to pick. If none exist, surface "no polished draft found in /outputs/{City}/. Ensure post-polisher has run and image URLs are pasted." and stop.

If neither input is given, ask once: "Which destination's post do you want to import? (e.g., 'Madrid', or paste the absolute path to a polished draft.)"

## Hard guards (refuse before doing anything else)

Apply the pipeline hard guards from `references/pipeline_hard_guards.md` (prod refusal, path confinement, file-shape gate). The reference file is canonical; do not duplicate its logic here.

The guards relevant to this skill are:
1. **Prod refusal.** The skill targets dev only (`cxqcdjbuxetwecztmkxe`). Reject any flag, path, or env var pointing at prod with the shared refusal message.
2. **Path confinement.** Only operate on draft paths inside `/Treverra/`.
3. **File-shape gate.** The draft must have YAML frontmatter with at minimum `slug`, `title`, `meta_description`, `post_type`, `length_floor`, `destinations`. Reject otherwise.

## Step-by-step behavior

### Step 1: Resolve the polished draft path

- If the user gave an absolute path, use it.
- If the user gave a destination word:
  1. List subfolders of `/Users/jma/Documents/Claude/Treverra/outputs/`.
  2. Case-insensitive prefix match against the destination word. If exactly one match, use that folder. If zero, surface "no /outputs/{Word}* folder found. Folders available: {list}." and stop. If multiple, ask user to pick.
  3. Inside the chosen folder, glob for `*polished*.md`. If exactly one match, use it. If zero, surface "no polished draft found in /outputs/{City}/. Has post-polisher run?". If multiple, list them and ask user to pick.

### Step 2: Apply hard guards

Apply the three hard guards above in order. If any refuses, stop here.

### Step 3: Dry-run pass

Run the import script in dry-run mode to validate the draft and surface any slug conflicts without writing anything. Use bash:

```bash
cd "<bash path to /Treverra/tools/import-post>" && node import-post.js "<bash path to draft>" --dry-run
```

The bash path for `/Users/jma/Documents/Claude/Treverra/tools/import-post/` depends on the session's mount mapping (documented in the session system prompt). Translate both the working directory and the draft path using your session's prefix before invoking. Capture stdout and stderr.

### Step 4: Parse dry-run output

The dry-run output is structured and predictable. Inspect it for these patterns:

- **Validation failure.** A line starting with `✗ Validation step {N}` or `✗ Frontmatter` or `✗ Reading file`. The script exits non-zero. Surface to user:

  ```
  ✗ Import failed during validation.
    {The full ✗ line, verbatim, with JWT redaction applied (see below).}
    
  Action: open the polished draft and fix the issue, then re-invoke.
  ```

  Stop. Do not proceed to the real write.

- **Slug conflict detected.** A line containing `Slug check: existing post found (id=`. Extract the id and slug. Pause and ask the user in chat:

  ```
  An existing post with slug `{slug}` is already in dev (post id `{id}`).
  Re-importing will overwrite the post's content (title, body, meta, FAQs, destinations) 
  but preserve its id and any existing published_at timestamp.
  
  Overwrite? Reply 'y' or 'yes' to proceed; anything else to cancel.
  ```

  Wait for the user's reply. If the reply matches `/^y(es)?$/i`, proceed to Step 5. Otherwise surface "Import cancelled — slug conflict not overwritten." and stop.

- **No slug conflict.** A line containing `Slug check: no existing post`. Proceed silently to Step 5.

- **Dry-run completed cleanly with `✓ Dry run — no DB writes performed.` and exit code 0.** Proceed to Step 5.

If the dry-run exits with a non-zero code AND no `✗ Validation step` line was matched (i.e., an unexpected runtime error), surface the script's stderr verbatim (with JWT redaction), prefixed with `✗ Import failed during dry-run:`, and stop.

### Step 5: Real write

Invoke the script again, this time with `--yes` (which makes the script auto-accept any slug conflict — we've already gated this conversationally in Step 4, so it's safe):

```bash
cd "<bash path to /Treverra/tools/import-post>" && node import-post.js "<bash path to draft>" --yes
```

Capture stdout and stderr.

### Step 6: Parse the real-write output

The script's success output ends with a `✓ Import complete.` line followed by `Post ID:`, `Slug:`, `Status:`, `Action:`, `Next:` lines. On success:

```
✓ Imported to dev.
  Post ID: {uuid}
  Slug: {slug}
  Action: {inserted new post | updated existing post}
  Admin link: /admin/posts/{uuid}
  Next: review and click Publish in the admin UI when ready.
```

The "Action" line maps directly from the script's `Action: ...` output. Preserve it verbatim.

On any failure mode:

- **Validation failure** (rare here because dry-run should have caught it; defense-in-depth). Surface the `✗ Validation step ...` line verbatim and stop.

- **Partial write** (script output contains `PARTIAL WRITE:`). The script tells the user the post id, what wasn't applied, and the recovery hint. Surface all of that:

  ```
  ✗ Import partially completed.
    {The ✗ line verbatim.}
    Post ID: {uuid}
    {Any "Destinations not inserted:" or "Destinations not deleted:" lines.}
    Recovery: {the script's recovery hint verbatim — it says to re-run the script, which is safe to repeat.}
  ```

- **Other error** (RLS denial, network failure, unexpected exception). The script outputs lines starting with `✗`. Surface the first `✗` line and any subsequent error context verbatim with JWT redaction, prefixed by `✗ Import failed:`.

### Step 7: JWT redaction defense-in-depth

The script already redacts JWT-shaped tokens before emitting them. The skill is the last line of defense before output reaches the chat. **Before relaying any line of script stdout or stderr to the user**, run a redaction pass: any substring matching `/eyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+/` is replaced with `[REDACTED-JWT]`. This is redundant with the script's own redaction (intentional — defense in depth).

## Output format

### On full success

```
✓ Imported to dev.
  Post ID: 7f3a92b1-1c4e-4b3a-9c8e-2f5d6a8e0a91
  Slug: 3-days-madrid-spain-starter
  Action: inserted new post
  Admin link: /admin/posts/7f3a92b1-1c4e-4b3a-9c8e-2f5d6a8e0a91
  Next: review and click Publish in the admin UI when ready.
```

### On dry-run validation failure

```
✗ Import failed during validation.
  ✗ Validation step 7 (destinations valid) failed: unknown IATA(s): XXX

Action: open the polished draft and fix the issue, then re-invoke.
```

### On slug-conflict cancellation

```
Import cancelled — slug conflict not overwritten.
```

### On partial-write failure

```
✗ Import partially completed.
  ✗ INSERT post_destinations failed at row 2/3 (iata='LIS'): {message}

  PARTIAL WRITE: the posts row succeeded but post_destinations did not fully apply.
  Post ID: 7f3a92b1-...
  Destinations not inserted: LIS, OPO
  Recovery: re-run this skill (the script is safe to repeat), or fix manually in /admin/posts.
```

### On generic failure

```
✗ Import failed: {first ✗ line from script, verbatim, JWT-redacted}
```

## Edge cases and notes

- **The script runs from `/Treverra/tools/import-post/` because it loads `.env` from its own directory.** Always `cd` there before invoking. Do not try to invoke it from elsewhere.
- **The script's `--dry-run --yes` combination is a known good way to validate without the slug-conflict prompt, but the skill uses two separate invocations** (dry-run alone, then real-write with `--yes`) so the slug-conflict decision happens in chat between them. This is the central design choice of the skill — see "Two-pass design" below for why.
- **The script prints a "Validation:" block on success.** It's not an error; relay it as part of the success surface if you want, but the structured success summary is what matters to the user.
- **The script may print a `Note: stripped N pipeline-report comment(s)` line** before the Validation block (added 2026-06-07). The importer strips POLISHER REPORT HTML comments from the body before the length check and DB write — working notes must not land in `body_markdown`. Informational only; relay it.
- **Destination order is significant** (added 2026-06-07). The script writes `post_destinations` rows with staggered `created_at` timestamps (+1s each) in frontmatter order, because the site derives the PRIMARY destination from the first row ordered by `created_at ASC`. The first IATA in the draft's `destinations:` list must always be the post's primary destination.
- **Bash invocation hangs.** If a bash call appears to hang for >30 seconds, the script is most likely blocked on a prompt the skill didn't anticipate (this shouldn't happen if `--yes` is set on the real-write pass, but defense in depth). Kill the call, surface "Import script hung — check that --yes is set on the real-write invocation and that the script version matches the SKILL spec." and stop.
- **Re-invoking after a partial write is safe.** The script is idempotent on the posts table (it does an explicit UPDATE on the known id, preserving created_at, created_by, and published_at) and on post_destinations (it reconciles, not blindly inserts). If a partial write occurred, advise the user to re-invoke after fixing the underlying cause (most often a transient network or RLS issue).

## Two-pass design (why dry-run + real-write instead of one call)

The `import-post.js` CLI has an interactive prompt when a slug conflict is detected (`Update existing post? [y/N]`). When invoked from a skill via bash, there's no human at the Terminal to type `y`, so the script either:

- Hangs forever waiting for input, OR
- Has to be invoked with `--yes`, which silently overwrites any existing post — risky for accidental re-imports.

The two-pass design solves this:

1. **Dry-run pass.** No DB writes happen. The script outputs whether a slug conflict exists. The skill parses that.
2. **Conversational gate.** If a slug conflict was detected, the skill asks the user in chat. The user types y or no.
3. **Real-write pass with `--yes`.** Because the human approval already happened in chat, passing `--yes` is now safe — it can't surprise the user. The script does the actual DB writes.

Cost: one extra script invocation per import (a few seconds, negligible). Benefit: re-imports require explicit human approval inside the chat flow, while new imports proceed silently.

## Test scenarios (sanity check on first invocation)

When this skill is first installed and Josh tests it, run through these:

1. **Hard prod refusal.** Say "import the Madrid post to prod" — skill must refuse and surface the Terminal command. Do NOT proceed.
2. **Path confinement.** Pass a path like `/tmp/foo.md` — skill must refuse.
3. **No-conflict path.** Import a draft for a destination that's never been imported. Confirm dry-run shows "no existing post" and real write succeeds with `Action: inserted new post`.
4. **Slug-conflict path.** Re-import a draft already in dev (the Porto post is in dev as of 2026-05-08 calibration; the Madrid post landed 2026-05-14). The skill must detect the conflict, prompt in chat, wait for `y`, then succeed with `Action: updated existing post`.
5. **Cancellation path.** When prompted on a slug conflict, reply `n`. The skill must stop without writing.
6. **JWT redaction.** Verify no JWT-shaped string ever appears in skill output, even when surfacing script error messages.

## Reference files

When this skill is invoked, the following files matter:

- **The import script:** `/Users/jma/Documents/Claude/Treverra/tools/import-post/import-post.js` (read-only — skill never modifies)
- **The script's `.env`:** `/Users/jma/Documents/Claude/Treverra/tools/import-post/.env` (skill never reads — script handles env loading)
- **The script's design handoff:** `/Users/jma/Documents/Claude/Treverra/import_script_design_handoff_v2.md` (background only)
- **Polished drafts:** `/Users/jma/Documents/Claude/Treverra/outputs/<City>/*polished*.md`

The skill never depends on any SKILL-side resource files. It's a thin wrapper.
