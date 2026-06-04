# Skills composition guide

How "invoking another skill" works in the Treverra pipeline.

A skill invocation means: the calling skill instructs the model to read the invoked skill's `SKILL.md`, perform the work it describes against the provided inputs, and use its output. There is no IPC, no subprocess, no separate context — it's the same conversation reading another rulebook and following it.

Inputs flow from caller to invoked skill via the prompt the caller emits. The invoked skill's outputs flow back as whatever artifacts it writes (audit reports, polished drafts, etc.) plus a return summary.

In practice for this orchestrator: `post-publish-flow` reads its own SKILL.md, then at Step 4 reads `post-qa-reviewer/SKILL.md` and runs the audit, then at Step 6 reads `post-import/SKILL.md` and runs the import. Each invocation is sequential. Failures in any invoked skill must surface to the orchestrator's verdict.
