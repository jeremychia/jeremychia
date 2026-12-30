---
name: review-comments-walk-through-the-sequence
description: How to write a review comment so the author understands it on first read — question first, the failure as numbered steps, who gets hurt, then the fix
metadata:
  type: feedback
---

**Write each review comment as: the question in one plain sentence, then what happens step by step, then who gets hurt, then the fix.**

I posted four review comments that were correct but dense. Jeremy said he did not understand them. The rewrite he approved did this:

- **Open with the question, in words the author would use.** "can a retry make the job say an entry failed when the vendor actually booked it?", not "can a retried post report a booked entry as rejected?".
- **Put the question mark in the first sentence.** The scenario, the numbers and the suggested fix come after it, and the query goes in a collapsed `<details>` block. A question buried at the end makes the comment read as long and hard to follow.
- **Number the steps of the failure.** One action per step, in the order it happens: the post gets a server error, the lookup finds nothing yet, the second post gets "already exists", the code counts that as a rejection. The reader follows the sequence rather than rebuilding it from line numbers.
- **Say who gets hurt, in a separate short paragraph.** "Someone reading that message could book it again by hand, and the month would hold it twice."
- **End with the fix, or point to the comment that holds it.** Each comment still explains its own point. It never consists only of "same case as above".
- **Explain why the obvious answer isn't enough.** For example, logs aren't a record because they expire and the input view changes after the next run. Unit tests use made-up answers, so they can't prove the vendor still answers that way.
- **Spell out jargon:** "a 5xx" becomes "a server error (5xx)", "read-back" becomes "asks the vendor where each entry was booked". List several items as bullets, not a comma chain.

**Why:** the author often wasn't in my analysis. A dense, correct comment gets a "can you explain?" reply, or a wrong fix, and that costs a round trip each time.

**How to apply:** draft every review comment in this shape before posting. When the code settles the point and there is nothing to ask, open with the concrete change instead ([[review-comment-tone-and-placement]]). A finding that repeats on other lines gets the full comment once; on each other line, name the case in one sentence and link the full comment. Keep it lowercase and short, with each step one sentence. Shape governs here. [[plain-language-in-writeups]] governs vocabulary, and [[explain-to-a-reader-who-was-not-there]] governs longer write-ups.
