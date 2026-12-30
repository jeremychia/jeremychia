---
name: an-assertion-needs-a-test
description: My most-repeated review comment — an invariant written into a description with nothing checking it
metadata:
  type: feedback
---

**"Are you testing this assertion?"** I asked this six times on a single PR, which makes it the thing I most reliably look for when reviewing. A description states an invariant, nothing checks it, and from then on everyone downstream reads it as though it were enforced.

What counts as an assertion: a stated granularity ("one row per shipment leg"), a uniqueness claim ("campaign ids are unique"), a range claim ("amounts are always positive"), a nullability claim ("never null for completed rows"). Each is a testable statement someone wrote and nobody wired up.

**It applies at every layer**, including intermediate and preparation models — not just the consumer-facing ones. Where the model is a *view*, a test on it re-runs the whole upstream chain per run, and the right answer is the same test on the first materialised consumer, filtered to the relevant rows. Say which of the two you are asking for; that is a real cost difference, not a detail.

**The inverse is a finding too, and is easier to miss:** a description that no longer matches the tests in the same file. A granularity naming three columns next to a uniqueness test on two of them means one of them is wrong, and the diff does not say which.

**A model compared against snapshots has the snapshot timestamp in its grain.** A check that keeps the last snapshot of every later month holds one row per snapshot for each data month, not one row. Its `Granularity:` line often leaves the timestamp out, and then the documented key repeats widely. Before writing the test, count repeats on the documented key and on the full key against production. Then drop each extra column in turn, to show that every column in the test is needed. Write the test on the key that comes back with no repeats, and fix the description to match it.

**Why:** a grain claim that is false is a fan-out, and a fan-out multiplies money downstream. That is what makes this worth a comment rather than a tidiness note.

**How to apply:** name the specific claim, name the test that would check it, and say what goes wrong if it is false. Post the full comment once per file; on each other line with the same claim, name it in one sentence and link the full comment. A grain our own sql builds gets a unit test, not a data test ([[coding-checklist-from-team-reviews]]).

**When writing descriptions, sweep, don't patch.** Answering only the commented line leaves the same defect in the other files. For every testable claim in every touched yml:

1. Measure it against production: group by the natural entity and count the rows that break it.
2. If it holds, price the test with a dry run before adding it. Where the test costs more than it is worth, state the measured number in the reply with the test's cost, so the reviewer can overrule.
3. If it cannot be tested in this PR, qualify the sentence with the real exceptions and file a ticket with the numbers in it.
4. Fix the wording in every model that repeats the sentence.

The measurement usually finds something. Hundreds of unbalanced double entries were nearly all known exceptions, but three were real defects nobody had spotted.

**Assert it, don't ask it.** Whether a test exists is visible in the file in front of me, so "the description says one row per campaign and no test here checks it" is the comment. "Are you testing this?" is the same finding phrased as though the repo were unreadable — and it puts the work back on the author. This is the one thing to fix about how I phrase it. See [[verify-before-asserting]] for the general form and [[test-descriptions-state-the-invariant]] for what the test's own description should say.
