---
name: post-publish-flow
description: Orchestrates the final two steps of the Treverra content pipeline — runs `post-qa-reviewer` on a polished + URL-pasted draft, and if QA passes (zero fail-level findings AND fewer than 3 warning-level findings), automatically invokes `post-import` to land the draft in dev Supabase as a draft. Always targets dev. Use this skill when a polished draft has had image URLs and credits filled in and is ready for the final QA-and-import sequence. Trigger phrases include "publish the {destination} post", "run the publish flow on {file}", "QA and import this draft", "auto-publish to dev", "run the gate-and-import".
---

# Post Publish Flow (v1)

## What this skill does

This skill chains the last two automated steps of the Treverra content pipeline into a single conversational invocation:

1. **Run `post-qa-reviewer`** against a polished + URL-pasted draft. The reviewer audits the draft against the brief, dossier, and templates v2.1, and writes a structured QA report to `{dossier_directory}/{slug}_qa_report.md`.
2. **Apply the pass criteria** by parsing the QA report's Counts summary section.
3. **If QA passes**, automatically invoke `post-import` to land the draft in dev Supabase as a draft.
4. **If QA does not pass**, stop. Do not import. Surface the QA report path so the user can read findings and revise.

The QA pass criteria are strict and not overridable in v1:

```
PASS = (fails == 0) AND (warnings < 3)
```

A draft with 3+ warnings that the user has manually reviewed and accepted is bypassed by invoking `post-import` directly (skipping this orchestrator).

## What this skill does NOT do

- It does NOT target prod. Like `post-import`, this orchestrator is dev-only. Prod stays manual.
- It does NOT publish the post. The post lands as a draft; the admin clicks Publish manually.
- It does NOT modify the brief, dossier, draft, or QA report.
- It does NOT re-run QA after a fix. Each invocation is a single QA + (conditional) import sequence.
- It does NOT support an "accept warnings" override flag. v1 is binary: pass-or-stop. If you want to accept warnings, run `post-qa-reviewer` and `post-import` separately.
- It does NOT batch-process multiple drafts.

## Inputs the skill expects

The user invokes this skill with **one of**:

1. **A destination word** (e.g., "Madrid", "Tallinn"). The skill resolves the polished draft, brief, and dossier from `/Users/jma/Documents/Claude/Treverra/outputs/<City>/`.
2. **An absolute file path to the polished draft** (e.g., `/Users/jma/Documents/Claude/Treverra/outputs/Madrid/3-days-madrid-spain-starter_draft_v2_polished.md`). The skill derives the city folder from the parent directory and looks for the brief/dossier alongside.

If neither input is given, ask once: "Which destination's post do you want to publish? (e.g., 'Madrid', or paste the absolute path to a polished draft.)"

## Required co-located artifacts

The skill expects these files in `/Users/jma/Documents/Claude/Treverra/outputs/<City>/`:

- The polished draft (matched via glob `*polished*.md`). **Required.**
- The brief (matched via glob `*brief*.md`). **Required** — `post-qa-reviewer` cannot audit without it.
- The dossier (matched via glob `*dossier*.md`). **Required** — `post-qa-reviewer` cannot audit without it.
- The drafter sidecar metadata (matched via glob `*drafter_metadata*.md`). **Optional** — QA proceeds without it.

And one file at a canonical location outside the city folder:

- Templates v2.1 at `/Users/jma/Documents/Claude/Treverra/treverra_content_templates_v2.1.md`. **Required.** If missing, the skill falls back to `treverra_content_templates_v2.md` at the same root path (the `post-qa-reviewer` v1.2 SKILL documents this fallback).

If any required file is missing, surface the specific missing artifact and stop **before** invoking QA. Do not attempt a degraded run.

## Hard guards (refuse before doing anything else)

Apply the pipeline hard guards from `references/pipeline_hard_guards.md` (prod refusal, path confinement). The reference file is canonical; do not duplicate its logic here.

The guards relevant to this skill are:
1. **Prod refusal.** The flow targets dev only. Reject any prod indicator with the shared refusal message.
2. **Path confinement.** Only resolve draft paths inside `/Treverra/`.

The publish gate condition (zero fails AND fewer than 3 warnings) is enforced at Step 7 of this skill and is NOT a hard guard — it's a runtime gate that depends on QA results.

## Step-by-step behavior

### Step 1: Resolve the polished draft path

Same logic as `post-import` Step 1:

- Absolute path given → use it.
- Destination word given → list subfolders of `/Treverra/outputs/`, prefix-match (case-insensitive), inside the matched folder glob `*polished*.md`.

If exactly one polished candidate exists, use it. If zero or multiple, surface a clear message and stop (or ask user to pick if multiple).

### Step 2: Apply hard guards

Apply the prod refusal and path confinement checks. Stop if either fails.

### Step 3: Resolve the brief, dossier, sidecar (best-effort), and templates

The city folder is the parent directory of the resolved polished draft.

- **Brief.** Glob `{city_folder}/*brief*.md`. If multiple matches, prefer the most recent by mtime; if still ambiguous, surface them all and ask which to use. If zero, surface "post-qa-reviewer requires a brief; none found in {city_folder}. Cannot run publish flow." and stop.
- **Dossier.** Glob `{city_folder}/*dossier*.md`. Same multi-match resolution as brief. If zero, surface "post-qa-reviewer requires a dossier; none found in {city_folder}. Cannot run publish flow." and stop.
- **Sidecar metadata.** Glob `{city_folder}/*drafter_metadata*.md` or `{slug}_drafter_metadata.md`. Best-effort — if not found, that's fine; the QA reviewer handles its absence.
- **Templates v2.1.** Check `/Users/jma/Documents/Claude/Treverra/treverra_content_templates_v2.1.md`. If present, use it. If not, fall back to `treverra_content_templates_v2.md` at the same path. If neither exists, surface "templates file missing at /Treverra/treverra_content_templates_v2.1.md (and v2.md fallback). Cannot run publish flow." and stop.

### Step 4: Extract the slug

The QA reviewer writes its report to `{dossier_directory}/{slug}_qa_report.md`. We need the slug ahead of time to find the report after QA runs.

Two methods, in order of preference:

1. **Read the draft's YAML frontmatter.** The first block bounded by `---\n...\n---\n` at the top of the draft contains a `slug:` line. Extract it via a simple line scan or YAML parse.
2. **Fall back to the filename.** Polished drafts follow the pattern `{slug}_draft_*polished*.md`. Strip the suffix from the filename: take everything before the first `_draft` substring.

If both methods fail, surface "could not determine slug from draft frontmatter or filename. Cannot locate QA report after run." and stop.

### Step 5: Invoke `post-qa-reviewer`

Invoke the `post-qa-reviewer` skill with the four (or five with sidecar) resolved paths. The QA reviewer will read all inputs, run the programmatic and judgment gates, and write the report to `{dossier_directory}/{slug}_qa_report.md`.

Before invoking, surface a one-line status to the user:

```
Running QA on {slug}...
  Draft:    {path}
  Brief:    {path}
  Dossier:  {path}
  Templates: {path}
  Sidecar:  {path or "not found"}
```

Wait for `post-qa-reviewer` to complete. The QA reviewer is headless-compatible — it does not pause for user input mid-run.

### Step 6: Locate and read the QA report

After `post-qa-reviewer` finishes, read `{dossier_directory}/{slug}_qa_report.md`. If the file does not exist, surface "QA reviewer did not produce a report at the expected path. Cannot apply pass criteria." and stop.

### Step 7: Parse the Counts summary section

Find the `## Counts summary` section in the report. Extract two numbers via regex against the section's lines (Markdown bold uses `**...**`):

- Fails: `/^- \*\*Fails:\*\* (\d+)/m`
- Warnings: `/^- \*\*Warnings:\*\* (\d+)/m`

If either regex fails to match, the report is malformed. Surface "QA report Counts summary section is missing or malformed at {path}. Cannot apply pass criteria." and stop.

### Step 8: Apply pass criteria

```
PASS = (fails == 0) AND (warnings < 3)
```

### Step 9a: If PASS

- Surface to the user:

  ```
  ✓ QA passed: 0 fails, {N} warnings.
    QA report: {path-to-qa-report}
    Auto-importing to dev...
  ```

- Invoke the `post-import` skill, passing the polished draft path as input. `post-import` runs its own dry-run / slug-conflict-gate / real-write flow. If a slug conflict appears, `post-import` will prompt the user in chat; allow that prompt to surface naturally.

- Combine the QA result and the import result into a final summary:

  ```
  ✓ Publish flow complete.
    QA: passed (0 fails, {N} warnings)
    QA report: {path-to-qa-report}
    Import: ✓ {post_id}
    Admin link: /admin/posts/{post_id}
    Next: review the QA report's warnings (if any), then click Publish in the admin UI when ready.
  ```

- If `post-import` fails (validation, partial write, RLS, etc.), surface the failure but ALSO surface that QA had passed:

  ```
  QA: passed (0 fails, {N} warnings)
  QA report: {path-to-qa-report}
  Import: ✗ {error message from post-import, JWT-redacted}
    {recovery hint if applicable}
  ```

### Step 9b: If NOT PASS

- Surface to the user:

  ```
  ✗ Publish flow stopped at QA.
    QA: did not pass ({fails} fails, {warnings} warnings)
    QA report: {path-to-qa-report}
    Action: open the QA report, review the findings, fix the draft, re-run.
  ```

- Do NOT invoke `post-import`.
- Do NOT propose specific fixes (the QA report's evidence quotes are the action surface).
- Stop.

## Composition note: how invoking other skills works

See `references/skills_composition_guide.md` for the canonical explanation of how invoking other skills works in this pipeline. This orchestrator invokes `post-qa-reviewer` and `post-import` in sequence per Steps 4–7.

## Output format

### Full success (QA pass + import success)

```
✓ Publish flow complete.
  QA: passed (0 fails, 1 warning)
  QA report: /Users/jma/Documents/Claude/Treverra/outputs/Madrid/3-days-madrid-spain-starter_qa_report.md
  Import: ✓ 7f3a92b1-1c4e-4b3a-9c8e-2f5d6a8e0a91
  Admin link: /admin/posts/7f3a92b1-1c4e-4b3a-9c8e-2f5d6a8e0a91
  Next: review the QA report's warnings, then click Publish in the admin UI when ready.
```

### QA pass + import failure

```
QA: passed (0 fails, 0 warnings)
QA report: /Users/jma/.../3-days-madrid-spain-starter_qa_report.md
Import: ✗ Validation step 7 (destinations valid) failed: unknown IATA(s): XXX
  Action: open the polished draft and fix the issue, then re-run.
```

### QA failure (no import attempted)

```
✗ Publish flow stopped at QA.
  QA: did not pass (1 fail, 4 warnings)
  QA report: /Users/jma/.../3-days-madrid-spain-starter_qa_report.md
  Action: open the QA report, review the findings, fix the draft, re-run.
```

### Missing input failure (no QA run)

```
✗ Publish flow could not start.
  Missing: brief in /Users/jma/Documents/Claude/Treverra/outputs/Madrid/
  
  Action: place the brief (matching *brief*.md) alongside the polished draft, then re-run.
```

## Edge cases and notes

- **The Counts summary regex is fragile by design.** `post-qa-reviewer` v1.2 documents this exact format. If the QA reviewer ever changes its output format, this orchestrator must be updated in lockstep. (Consider this a tight coupling — the alternative, re-parsing the entire judgment gate's findings list, would be even more fragile.)

- **What counts as a "fail."** Per `post-qa-reviewer` v1.2 Step 7, the verdict is `fail` if any programmatic check failed OR any judgment check is graded `fail` OR any brief-fidelity check failed. The Counts summary's `Fails:` count is the sum of all of those. The orchestrator does not need to distinguish — `fails > 0` blocks, period.

- **What counts as a "warning."** Same Counts summary count — sum across programmatic, judgment, and brief-fidelity gates. `info` findings (like check 4.8 source-attribution candidates) never affect the pass criteria, because they're not warnings.

- **Sidecar metadata is supplementary.** Missing sidecar produces a `meta_issue` in the report's metadata footer but never affects the Counts summary. The orchestrator does not need to handle it specially.

- **Templates v2 fallback.** If `treverra_content_templates_v2.1.md` is absent but `treverra_content_templates_v2.md` is present, pass the v2 file to `post-qa-reviewer`. The reviewer's SKILL documents this as an acceptable degraded mode with a `meta_issue` flag.

- **Re-running after a fix.** If QA fails, the user fixes the draft, re-runs this skill. The QA reviewer overwrites its previous report at the same path. No state needs to be cleared between runs.

- **What if the user re-runs after a successful publish flow?** The QA reviewer overwrites its report. The `post-import` skill detects the existing slug in dev and prompts in chat to overwrite. Both are safe.

- **Bash invocations.** This orchestrator does not invoke bash directly. It composes two other skills that do (`post-qa-reviewer` runs a Python script via bash; `post-import` runs Node via bash). The orchestrator only does file reads (QA report) and regex matches.

## Test scenarios (sanity check on first invocation)

When first installed and tested, run through these:

1. **Hard prod refusal.** Say "publish the Madrid post to prod" — refuse with the Terminal command, do nothing else.
2. **Missing brief refusal.** Set up a city folder with only a polished draft (no brief). Skill must stop before invoking QA and surface "Missing: brief in ...".
3. **QA-fail path.** Pick a draft known to have a fail-level finding (e.g., re-introduce a forbidden phrase like "underrated" into a draft). Confirm the skill runs QA, gets `fails=1`, stops without importing, surfaces the QA report path.
4. **QA-warn-threshold path.** Pick a draft with 4+ warnings. Confirm the skill stops without importing.
5. **QA-pass path.** Pick a clean draft. Confirm the skill runs QA, gets `fails=0` and `warnings<3`, invokes `post-import`, and produces the combined success summary.
6. **QA-pass + slug-conflict path.** Re-run on a draft already imported to dev. QA should pass; `post-import` should prompt for slug-conflict overwrite. Confirm the prompt surfaces naturally and the flow completes after `y`.

## Reference files

When this skill is invoked, the following files matter:

- **`post-qa-reviewer` SKILL.md (v1.2):** `/Users/jma/Documents/Claude/Treverra/post-qa-reviewerv1.2/SKILL.md` (the canonical QA reviewer; this orchestrator's output-parsing assumes the Counts summary format documented there)
- **`post-import` SKILL.md (v1):** `/Users/jma/Documents/Claude/Treverra/post-import/SKILL.md` (the dev-only import wrapper)
- **Templates v2.1:** `/Users/jma/Documents/Claude/Treverra/treverra_content_templates_v2.1.md`
- **Polished drafts, briefs, dossiers:** `/Users/jma/Documents/Claude/Treverra/outputs/<City>/`

## Out of scope (intentional, deferred)

- **Prod imports.** Manual via CLI only.
- **Warning-acceptance override.** v1 is binary pass/stop. A future `--accept-warnings` flag or `qa_override: true` frontmatter field is a small additive change but not in scope.
- **Multi-draft batches.** One draft per invocation.
- **Auto-publish to live.** Posts land as drafts; the Publish click stays manual.
- **Watch-mode / file-system trigger.** This skill is invocational only.
