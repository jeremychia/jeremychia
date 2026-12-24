---
name: one-line-comments-and-docstrings
description: Code comments and docstrings are one line where possible; the reasoning goes in the PR
metadata:
  type: feedback
---

Keep code comments and docstrings to **one line** wherever possible, in any language. The
feedback that produced this was "are some of the function descriptions too verbose?"
followed by "everything is too verbose. keep comments not so verbose please".

What was too much, and what replaced it:

- a 4-line docstring explaining why a qualified table reference isn't a local reference →
  2 lines
- a 12-line docstring with a worked example → 4 lines, no example
- a 3-line comment above a CTE → 1 line
- an extra 15-line `Good:` example added to a rule docstring → deleted; the one-line rule
  text carries it

**Comments in production code are business context only.** A comment may explain a
*business* decision — why one fee is booked separately, why a charge carries a particular
tax treatment. It must **not** narrate a prior architectural decision or the history of a
refactor. Headers like "split out of X because the engine re-plans a CTE once per
reference … 1290 stages, 3.7tb spilled" were rejected: "the comments should only contain
context of a business decision, but doesn't need to explain a prior architectural
decision". Refactor rationale, plan statistics and before/after numbers belong in the PR
body.

Two more, from reviewing a set of new models:

- **prose describing the model belongs in its description**, not in a comment above the
  SQL. Where descriptions are published to the warehouse, the description is what a
  consumer sees and the comment reaches nobody.
- **don't explain your design decisions**, and don't defend a choice against an
  alternative nobody proposed.

**The no-history rule covers column and model descriptions too, and a dated clause is the tell.** A column description I wrote read "the attempt status … has carried no refund information since 2026-07". Jeremy asked "do i still need to write this into the descriptions?" — no. It is an incident, in a file every downstream consumer reads forever, and it is noise the moment the incident is old. The durable version says what the column holds and which neighbour to use instead: "the month-end accrual decides on this, not on the attempt status, which describes the checkout attempt only." Anything with a date, a version, a PR number or a "since" in a description is almost always history — move it to the PR. A permanent property of the data is not history and stays: "null on months snapshotted before this column existed" earns its place.

**Write the standing fact, not a narration of the edit.** Asked for as "add these as persisting documentation rather than trying to explain what you are doing". A comment must still read correctly years after the PR is forgotten. "one month beyond that is read so the prior-month column can lag into it" → "the prior-month column is the previous month's figure, so the read spans one month more than is written." The tells are *above*, *below*, *now*, *no longer*, *the extra …*, *this change*, and any verb describing what the code was made to do. Read the comment as someone who does not know a change happened.

**"Add a comment block" still means one line, two at most.** I heard "block" as "several lines" and wrote seven; the accepted rewrite was two: "views don't need the refresh gate, recreation is free. if this becomes a table, add the gate so it does not rebuild daily on static data - see PR #123". The recipe: put the reason in a parenthetical or a short clause, cut the justification of the current state, name the failure in the fewest true words, cite a PR by number rather than full URL, and write two sentences — what is true now, and what to do if that changes. Over two lines, delete the sentence explaining why the current state is acceptable.

**A data test's description is two short paragraphs.** One for the rule and what breaks without it, one for the likely cause and who to raise it with, the owner folded into the end of a sentence rather than given its own paragraph. A singular test's header comment is about 6 lines at most; the house style to match was 3.

**No live counts in dashboard text.** A text tile or note never quotes a count that grows with new data. Write 'some transactions' and put the measured figure in the PR or ticket. A fixed historical fact can keep its number.

**Why:** long rationale bloats the file and the review surface, and duplicates what belongs
in a ticket. Architectural history also goes stale in the file while staying accurate in
the PR.

**How to apply:** write the one-line version first. If it needs a second line, ask whether
the sentence is explaining *why the change was made* — that part goes in the PR. Keep only
what a future reader needs while editing the code. When splitting a file, add no header
comment explaining the split: the description carries what the thing is, the PR carries
why it exists. Link the document that defines a business rule rather than paraphrasing it —
a comment that still leaves a reader needing that page should carry the link.

Same instinct as [[writing-concise-and-lowercase]] and [[plain-language-in-writeups]], but
about comments in code rather than prose written for a person.
