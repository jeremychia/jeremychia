---
name: working-on-my-own-pull-request
description: changing code on a pull request i own — search open PRs first, push fixes instead of commenting, one commit per review comment, read inline comments, update the body after every push, guard body edits
metadata:
  type: feedback
---

on my own pull request, fix things directly and keep the pull request in step with the code.

- **search before building a fix.** run `gh pr list --state open --search "<model or file>"` for each thing the fix touches, my own PRs included. do this during triage, not only before opening a PR. if one already covers it, point to it and offer to extend it.
- **push fixes, never comments.** a review of my own pull request reports problems in chat, then fixes them on the branch. no review findings as comments, pending or not. comments that document a decision are the exception ([[map-decisions-to-the-lines-that-implement-them]]).
- **one commit per review comment, or per numbered fix.** draft a reply for that comment's thread with the commit hash, and post it once approved ([[draft-before-posting]]). a comment that asks for follow-up work gets a ticket, linked in the reply.
- **read the inline comments.** `gh pr view --json comments` shows only top-level comments. list inline ones with `gh api repos/<owner>/<repo>/pulls/<n>/comments`, and reply using ids from that listing, never a guessed id.
- **update the body in the same turn as the push.** re-read each section against the diff to main, re-check every figure the change could move, and delete review comments that now point at moved or reverted lines.
- **guard body edits.** chain with `&&`, run `gh` from inside the repo, and size-check the file on the same line as `gh pr edit --body-file`. a failed `gh pr view >` leaves an empty file that blanks the body. recover a lost body from graphql `userContentEdits`.

**Why:** each of these cost a round trip once: a duplicate pull request rebuilt from scratch, nine inline comments never seen, a body that still described the previous push, and a body blanked for a minute.

**How to apply:** run the search before proposing a fix, and the body check after every push. Related: [[draft-before-posting]], [[git-hygiene-in-shared-checkouts]], [[pr-description-budget]].
