---
name: draft-before-posting
description: nothing goes to another person without my review first — slack messages as drafts, review replies drafted in chat, new pull requests opened as drafts, pending reviews never submitted by accident
metadata:
  type: feedback
---

never send anything another person will read before i have reviewed it. this holds even when i say "post it".

- **slack:** create a draft (the draft tool, with the thread timestamp for a reply) and give me the channel link. never use the send tool. if a draft already exists in that channel, tell me rather than working around it.
- **review and re-review requests go in a thread.** read the code review channel first, then draft the request as a reply in that pull request's review thread. if it has none, reply in my latest review-request thread for the same kind of change. never start a new top-level message for it.
- **replies to review comments on a page, ticket or pull request:** draft every reply in chat, one per comment, and post nothing until i give input. split the comments into decisions and factual fixes. post only the group i approve, and leave decision threads open for the person who decides. never write "i don't know" in a reply; state what the repo shows.
- **new pull requests:** open them as drafts on the create command itself. never mark one ready, request reviewers or enable auto-merge unless i ask. converting afterwards leaves the pipelines it already started running.
- **pending github reviews:** never `PUT` a pending review to change its summary. that submits it and notifies the author. edit pending inline comments with the graphql `updatePullRequestReviewComment` mutation, and check the review's state is still `PENDING` after every call.

**Why:** a sent slack message cannot be deleted through the connector, and a submitted review cannot be unsubmitted. i reword drafts often: i take positions on open questions, remove proposals and change phrasing. posting first removes that step.

**How to apply:** treat "post it" as "draft it where i can send it". worked case: asked to "post it in the thread as instructions", i sent a slack message directly. the reply was "can you just post it as a draft? never just send it without my review please". Related: [[build-only-what-was-agreed]], [[working-on-my-own-pull-request]].
