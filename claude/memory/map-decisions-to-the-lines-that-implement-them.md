---
name: map-decisions-to-the-lines-that-implement-them
description: opening a pull request that implements answers from a stakeholder thread or ticket — one review comment per decision on the line that implements it, linked to the message behind it
metadata:
  type: feedback
---

when a pull request implements decisions from a slack thread or ticket, leave one review comment per decision on the exact line that implements it. quote what was decided and link the message.

- **label and number each comment as the thread did**, with a bold label such as `**[3] free orders:**`, and link the exact message.
- **mark choices made in the pull request as "not discussed"**, so they get reviewed. flag anything that deviates from what was asked.
- **anchor on a changed line.** github rejects an unchanged one.
- **when code moves, delete the outdated comments and repost on the new lines.** edit a review summary that points at them, since summaries cannot be deleted.
- **cross-check at the end.** walk every decision from the thread and the session against the description and the comments, and list what is still ambiguous.

**Why:** reviewers and the requester can audit each rule against its source without reading the thread. choices nobody asked for become visible.

**How to apply:** this is a comment on my own pull request that documents a decision, not a review finding. worked case: "where are these being decided? reply to the specific part of the code and leave review comments". Related: [[working-on-my-own-pull-request]], [[links-carry-where-it-was-said]].
