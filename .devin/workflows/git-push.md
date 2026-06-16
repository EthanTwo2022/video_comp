---
description: Stage, commit, and prepare git push for the videocomp repo
---

# Git Push Workflow

Stage all changes and commit with a dated message. Push is left for the user to run manually.

## Steps

// turbo
1. Check current git status:

```bash
git status --short
```

Working directory: `~/code/github/videocomp`

If no changes are shown, inform the user and stop.

// turbo
2. Stage all changes:

```bash
git add .
```

Working directory: `~/code/github/videocomp`

// turbo
3. Commit with a dated message. Summarize the key changes in the commit message:

```bash
git commit -m "$(date +%Y.%-m.%-d) <summary of changes>"
```

Working directory: `~/code/github/videocomp`

Replace `<summary of changes>` with a brief description of what was changed (e.g. "add crf preset option", "fix batch compression bug").

4. **DO NOT push.** Show the user the commit result and remind them to run:

```bash
git push
```
