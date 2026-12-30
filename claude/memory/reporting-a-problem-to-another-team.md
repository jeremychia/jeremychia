---
name: reporting-a-problem-to-another-team
description: the shape for a slack message to another engineering team's support channel about a failure in their tool — what i see, the error, links, one ask; about 80 words
metadata:
  type: feedback
---

write a report to another engineering team's support channel in this shape, in about 80 words:

1. **what i see, in the first person, with the ask in the same breath.** "hi, i'm getting these errors periodically from the same call in <step>:", then the error string verbatim in a code block.
2. **how bad it is, then the proposal as a question.** "the task passes on a re-run, but i wanted to check if we can get <tool> to retry when <service> returns a 5xx?"
3. **the evidence as a numbered list of bare links**, each labelled with one word (ci, cd). one shared note covers them all ("please see attempt 1 for all of them"), never a column per link.
4. **one closing question** about what only they know ("do we know of an outage since <date>?").
5. **urgency in a follow-up reply, not the message.** once the ticket bot answers, reply with how urgent it is: "raising for awareness, but i don't think action is needed now, since retries pass."

leave out:
- the file, function, line and call chain. the team owns the code and reads the log from the link.
- the tool version, timestamps, branch names and a table of runs.
- what-ifs about the consequence ("if the next failure lands on…"). say only what has happened.
- numbered questions. one ask in the body and one closing question are enough.

**Why:** i rewrote a ~230-word draft (a headline, a call chain, a five-column table of runs, a consequence paragraph and two numbered questions) into ~80 words in this shape. the owning team needs the symptom, the links and the ask. everything else is in the logs they can open, and a long report reads as more urgent than it is.

**How to apply:**
- this is for an error from a tool another team owns. a follow-up about wrong rows in their table, from a dbt alert, takes the dbt-alert-diagnosis shape instead. a behaviour that may be by design takes [[tickets-for-others-leave-design-open]].
- the bare links are deliberate here: the owner opens every one, and the one-word label is the source.
- a question to finance or other non-engineers takes [[structured-questions-to-business-stakeholders]] instead.
- soften the register: "periodically", "i wanted to check", "do we know of". the report asks, it doesn't diagnose.
- keep the verbatim error string and the links. those are what the owner searches and opens.
- [[writing-concise-and-lowercase]] and [[links-carry-where-it-was-said]] still apply.
