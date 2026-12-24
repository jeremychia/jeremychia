---
name: build-only-what-was-agreed
description: after proposing several changes or a rollback plan — build only the options explicitly agreed, and never make deleting a team's shared record the outcome of a failed gate
metadata:
  type: feedback
---

build only what i explicitly agree to. a next message that asks for a ticket or a pull request does not approve every option i was offered.

- **list what was agreed before building.** ask about any proposal that wasn't, or build only the agreed ones and say what was left out.
- **never propose deleting a shared record.** in a rollback plan or a decision gate, what gets withdrawn is the automation: stop the job, drop the read. the team's page, sheet or case log stays either way.

**Why:** a proposal i did not answer is not a yes. once, two fixes were proposed and the reply asked for a ticket and a pull request. both got built, the second had not been agreed, and it had to be reverted. a team's page is their own account of what they concluded. it is worth keeping by hand whether or not a bot reads it.

**How to apply:** before the first commit, write the agreed list in chat. phrase a gate as "stop the handover, drop the read; the page stays either way". Related: [[draft-before-posting]], [[tickets-for-others-leave-design-open]].
