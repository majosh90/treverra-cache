# Git Playbook — Treverra builds (non-technical)

> Plain-language, copy-paste commands for the Treverra site repo. **Claude can't run git for you** —
> this workspace has no GitHub login and can't write to the repo's git history. So git always runs in
> **your Mac's Terminal**, and Claude gives you the exact commands + tells you what success looks like.
>
> Open Terminal: press ⌘+Space, type "Terminal", hit Enter. Paste a whole block, press Enter.

The repo lives at: `/Users/jma/Documents/Claude/Treverra/site`
(The quotes in the commands matter — the path has spaces.)

---

## 1. Refresh to the live base — run this BEFORE starting any new build

Gets your computer's copy in sync with what's live, so new branches start from the right place.

```bash
cd "/Users/jma/Documents/Claude/Treverra/site"
git stash            # tuck away any stray local edits (recoverable — see glossary)
git checkout dev     # switch to the main shared branch
git pull             # download the latest live version
```

**Success looks like:** `git pull` says either "Already up to date." or lists files it updated. No red "error" text.

---

## 2. Start a build branch — one per build

A branch is a private workspace so changes don't touch the live site until you're ready.

```bash
cd "/Users/jma/Documents/Claude/Treverra/site"
git checkout -b feature/<build-name>
```

Claude tells you the exact `<build-name>` each time (e.g. `feature/search-form-phase1`).
**Success looks like:** `Switched to a new branch 'feature/...'`.

---

## 3. Save & upload your changes — commit + push

Run after Claude has written/edited files and you want them saved to GitHub.
Claude gives you the exact file paths and commit message each time.

```bash
cd "/Users/jma/Documents/Claude/Treverra/site"
git add <file paths Claude gives you>
git commit -m "<message Claude gives you>"
git push -u origin <branch name Claude gives you>
```

**Success looks like:** the push finishes and prints a GitHub link to "Create a pull request."

---

## 4. Open a Pull Request (PR) — ask to merge into the live branch

A PR is a request to fold your branch into `dev`. You review, then click Merge.

- Easiest: after `git push`, copy the GitHub link it printed and open it in your browser, then click
  **"Create pull request."**
- Or go to the repo on github.com and click **"Compare & pull request."**

**Never merge into `prod`** — prod stays a manual step you do deliberately. Builds go to `dev`.

---

## GitHub Desktop (button-based alternative to Terminal)

Josh's preferred path. Claude writes/edits the files; you do these clicks.

1. **Repo:** top-left **Current Repository** = `site`. (If missing: `File → Add Local Repository` → the
   `Documents/Claude/Treverra/site` folder.)
2. **Get current:** Current Branch dropdown → **dev** → **Fetch origin**, then **Pull origin** if it shows
   commits behind. This is the "base reflects live" step.
3. **New branch:** **Branch → New Branch** → name it exactly what Claude says (e.g.
   `feature/search-form-phase1`), based on **dev** → **Create Branch**.
4. **Commit:** in the **Changes** tab, confirm only the files Claude named are checked. Type the commit
   summary Claude gives you → **Commit to <branch>**.
5. **Publish branch** (or "Push origin").
6. **Create Pull Request** → base **dev** → confirm the changed-file count matches what Claude expects →
   create it. Merge when ready. **Never target `prod`.**

**Gotchas we hit (2026-06-08):**
- *"A lock file already exists…"* → a stale `.git/index.lock`. Claude can clear it from here (asks for
  delete permission), or in Terminal: `rm "/Users/jma/Documents/Claude/Treverra/site/.git/index.lock"`.
- If GitHub Desktop *stashes* your changes when switching branches (shows a `!!GitHub_Desktop` stash) and a
  new file "disappears," it's safe — Claude re-creates the file fresh on the correct branch. Drop the stray
  stash later via Branch/stash menu; it's harmless.
- Make sure a new branch is based on **current dev**, not an old commit — if it looks empty/stale, delete it
  and recreate from dev.

## Glossary (plain language)

- **branch** — a private copy of the code to work on, separate from the live version.
- **commit** — a saved snapshot of your changes, with a short label.
- **push** — upload your commits to GitHub.
- **pull** — download the latest version from GitHub to your computer.
- **stash** — set aside unsaved edits temporarily; they're *not deleted*. Bring them back with
  `git stash pop`, or list what's stashed with `git stash list`.
- **PR (pull request)** — a request to merge your branch into the shared branch, with a review step.

---

## If something looks wrong

Don't force anything. Copy the full Terminal output (the red/error text especially) back into the chat
and Claude will tell you the exact next command. Most git mistakes are recoverable.
