---
name: tickets-for-others-leave-design-open
description: writing a ticket a teammate will pick up, or a message to the team that owns a tool — facts and open questions, no worked-out solution; done is an outcome
metadata:
  type: feedback
---

when a ticket is for someone else to pick up, give the facts, the reference material and open questions. leave the solution design to them.

- **write the definition of done as outcomes.** "a rule would have caught the bug in that pull request", not the steps of my preferred design.
- **turn "proposal" and "timeline" into questions.** facts that inform a question stay inside it, but no recommended answer.
- **keep the problem, the evidence, the sizing and any precedent**, such as how a similar rule was rolled out before.
- **the same holds for a message to the team that owns a tool, about a behaviour that may be by design.** an error from their tool takes [[reporting-a-problem-to-another-team]] instead. come with the problem, not a fix list. main message: symptom, impact, our workaround, and "could you help us understand whether this is expected". thread: what i was trying to do, what i set up, what i expected, what happened, then questions. where their code seems to cause it, say "it looks like…", never "change x".

**Why:** a prescribed design takes the thinking away from the person who owns the work. it reads as a spec to implement rather than a problem to solve.

**How to apply:** before saving a ticket for someone else, scan it for "should", "will" and numbered steps, and turn each into a fact or a question. worked case: i asked to "leave some open questions to give her the autonomy to think through the solution design". Related: [[reporting-a-problem-to-another-team]], [[build-only-what-was-agreed]].
