---
name: review-comment-tone-and-placement
description: writing a review comment on a colleague's pull request — anchor it on the line, suggestion then principle then why not, full explanation without a "teaching point" label, the repo's own words
metadata:
  type: feedback
---

post each finding as an inline comment on the file and line it concerns, and write it as candid prose between peers.

- **anchor on the line.** one inline comment per finding, never one top-level comment with a list. github rejects a comment on an unchanged line, so pick a changed line nearby.
- **suggestion, then principle, then why not.** open with the concrete change. give the principle in one clause, as a shared view. then give the scenario and the consequence of leaving it as is. let the order carry the structure: no bold labels for the three parts, one short paragraph each.
- **explain in full, label nothing.** a one-line comment lacks the context the author needs. end with the general habit as a plain sentence, never under a "teaching point:" or "lesson" heading.
- **talk about the code, not the author.** "this cte…", not "you…". use "we" or a question where the choice is theirs. keep praise to one specific line.
- **write to a fellow engineer.** don't define concepts they know or explain their own code back to them.
- **use the repo's own words.** call test inputs what the yml calls them (a "mock" where the key is `mocks:`). no idioms such as "takes the bite out of"; say what the test can no longer catch.
- **put the evidence query in a collapsed `<details>` block.**

**Why:** the author should be able to act on each comment where the code sits, and learn the habit behind it without feeling lectured.

**How to apply:** draft every comment this way before posting. A comment that asks a question still opens with the question ([[review-comments-walk-through-the-sequence]]). worked case: comments cut to 10–15 words were "too compact, and lacks the context", and the fuller rewrite under a bold "teaching point:" label got "remove the explicit mention of teaching points". Related: [[draft-before-posting]], [[standard-english-sentences]].
