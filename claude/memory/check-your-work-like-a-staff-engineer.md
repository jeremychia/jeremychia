---
name: check-your-work-like-a-staff-engineer
description: asked to "check your work", or self-reviewing with parallel agents — not whether ci passes but whether each claim and each test would survive a staff review; report the defects, re-check every agent finding
metadata:
  type: feedback
---

"check your work" means: would each claim and each test survive a staff engineer's review. green ci is the start, not the answer. report the defects found, never a clean bill.

the passes that find things:

1. **would each new test ever fail?** a check that asserts what the sql itself derives can never fire.
2. **does the test bite?** break the logic on purpose and watch the test fail. a fixture with every row on one date cannot catch a date bug.
3. **is each claim in the description true of the code?** a `left join` cannot drop a row, whatever the description says.
4. **is the calibration built on enough history?** a threshold set on four months can be wrong over fifteen. a completeness control on a growing series needs a one-sided threshold, or it warns on a strong month.
5. **are the numbers measured or estimated?** a dry run's bytes are not the billed bytes.
6. **will it run at all, and when?** check the scheduler and the selection before calling a test live.
7. **read the reviewers' comments first.** on a page or pull request, list existing comments before each pass.

**with parallel review agents:** gather the diff once and seed each agent with the risky spots. tell them never to post, and to delete their scratch tables. re-check every finding that changes code by building the thing or recounting it. date every data figure, since counts drift during a review. list a suggestion that contradicts a decision i already made under "leaving as is", with the trade-off.

**Why:** i once asked three times in a row, and each pass found defects the previous one missed.

**How to apply:** push back on a fix aimed at the wrong thing. case: i relaxed a guard for an invented scenario, and the reply was "so is there a need to relax something?". the real problem was too little history. Related: [[verify-before-asserting]], [[four-review-steps-on-every-pr]].
