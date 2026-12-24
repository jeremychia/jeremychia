---
name: what-to-lead-a-review-with
description: deciding the order of findings on someone else's pull request — values-changing findings first, a new naming scheme over existing ids as a lead point, nits labelled and non-blocking
metadata:
  type: feedback
---

on someone else's pull request, lead with the findings that change the numbers it reports. then post the rest, labelled.

- **value-changing findings first.** rows, amounts, flags, shares. make the biggest one the headline of the review summary.
- **a second naming scheme is a lead point.** when a change adds new ids or codes for things that already have names (rule codes, column names), flag it first. never propose a fix that adds another mapping table of ids.
- **nits are welcome, labelled `nit:`.** descriptions, comment wording, mock values, test docs. one finding per comment, and say in the summary that nits do not block.
- **a stale body claim counts when it hides a value change.** "existing rows unchanged" when they do change is a finding, not a nit.

**Why:** the author's time goes to what the summary leads with. a review that opens on wording buries the one finding that moves a reported figure. a second id scheme makes every reader translate between two names forever.

**How to apply:** sort the findings before drafting, and write the summary last. worked case: i once said "don't nit the description anymore, just focus on the ones which change the values", then later "i'm ok to post nit comments as well". both hold: values first, nits after and labelled. Related: [[four-review-steps-on-every-pr]], [[review-comment-tone-and-placement]], [[verify-before-asserting]].
