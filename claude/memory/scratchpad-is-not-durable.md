---
name: scratchpad-is-not-durable
description: a long-running or scheduled session keeps scripts, state or a worktree in the temporary scratchpad — it gets emptied without warning, roughly daily
metadata:
  type: feedback
---

treat the session scratchpad under `/private/tmp` as disposable. it gets emptied without warning, worktrees and helper scripts included, and recently files written less than a day earlier.

- **commit before files get old.** committed work survives, because the branch ref lives in my own checkout.
- **guard every scheduled command with `cd <worktree> && …`.** a failed `cd` otherwise runs the rest in my own checkout.
- **keep long-lived helpers and their state in the repo**, not the scratchpad. suggest moving them when a session starts relying on them.
- **recover a worktree** by comparing surviving files with the branch, then `git worktree prune` and `git worktree add <path> <branch>`.
- **recover a lost script** by replaying its write and edit calls from the session transcript.

**Why:** a scheduled run failed with "not a git repository" after the scratchpad was wiped overnight. losing a scan's state file means every item looks new on the next run.

**How to apply:** at the start of any session that will run for more than a day, decide which files must survive and put them in the repo. Related: [[git-hygiene-in-shared-checkouts]].
