---
name: four-review-steps-on-every-pr
description: reviewing any data pull request, my own before requesting review or a colleague's — follow documented procedures literally, walk a row across the incremental window, find the expected zeros, ask which layer stops scaling
metadata:
  type: feedback
---

run these four steps on every pull request, my own and others'. each needs data to answer, so measure before commenting.

1. **follow every documented procedure literally.** for each readme or runbook step ("to add a provider, …"), grep for every hard-coded list of the values it touches. list every file that must change, and say whether a full refresh is needed for rows the incremental window will not rewrite. case: an "add a provider" step named only a variable, and missed a `case` statement, an accepted-values test and a full refresh.
2. **walk one row across the edge of every incremental window.** take a key whose inputs straddle the lookback. ask whether a weaker row inside the window can overwrite a better row outside it, and count how often. rare cases get a line in the description; common ones get a code fix.
3. **for every mapping with a fallback bucket, ask where a zero is expected.** if a population should never land in the fallback, propose a warn test on it, after checking it really is zero today.
4. **ask which layer stops scaling, and who pays.** name the next extension and count what it adds to each model. list that model's readers. compare the cost of the next option using the pull request's own numbers.

**Why:** these are the questions that find bugs a passing ci run hides. each one has caught a real defect that the author's own validation missed.

**How to apply:** as a prompt: "review this pr as the engineer who will own it after merge. follow every documented procedure for a new value; walk a row across each lookback; propose a warn test for each expected zero; say which layer stops scaling and the real cost gap. keep each comment to 1–3 short paragraphs and mark nits." Related: [[what-colleagues-catch-on-my-prs]], [[check-your-work-like-a-staff-engineer]].
