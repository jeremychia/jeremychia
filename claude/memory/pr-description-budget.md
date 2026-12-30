---
name: pr-description-budget
description: The countable procedure for cutting a PR body to length, the categories to delete, and why editing an existing draft keeps all its content
metadata:
  type: feedback
---

[[writing-concise-and-lowercase]] states the rule and I keep breaking it anyway, so this
is the mechanical version. Asked for a third time after a 948-word body, with a pointer to
a plugin that pipes assistant messages through a local model to rewrite them in plain
english. The point of that link was the diagnosis, not the tool: my drafts read as
over-structured, over-evidenced and over-explained, and need a rewrite pass before they
are fit to post.

**Write short first.** Do not draft the full version and trim. Drafting long then cutting
produces a compressed essay; drafting short produces the right thing.

**Budget, countable before posting.** `sed '/^#* *Checklist/,$d' body.md | sed '/<details>/,/<\/details>/d' | wc -w` ≤ **200**, aiming ~150. No section over 5 lines. Summary ≤ 3 sentences. One table at most, and only where it replaces more prose than it costs. A big change with distinct parts is the exception, below. One `<details>` per validation query, and nothing else collapsed. The count skips `<details>`, so a collapsed query never buys back prose.

**Delete by category, not by sentence.** These all went in one 948-word body, ~6x over:

- **count tables.** A "change / count / where" table of five fix types, plus a
  before/after count table → one sentence: "13 test arguments moved under `arguments:`, 38
  properties under `config:`, 2 duplicate keys removed."
- **evidence for a claim the reviewer wasn't going to dispute.** Two source citations
  proving two settings were already the tool's defaults → "both were already defaults."
  Keep the proof for the chat reply, where it was actually asked for.
- **what I decided *not* to do, and why.** A "what is not included" section with a 7-row
  table and two paragraphs on tool false positives → one line, or nothing: it is already
  in the ticket.
- **the tool's behaviour.** Which autofix flags I passed, what it got wrong, what I
  reverted. A note for the ticket and for memory, never for the PR body.
- **validation method.** "deep diff of every node, source, exposure and macro", node-count
  inventories → the one number that means something: "930 test nodes resolve identically;
  manifests differ only in post-hook timestamps."

**Bullets are the first draft in every repo, template or none.** A ~150-word body of four prose paragraphs was still rejected as "too wordy, just bullet points please". One fact per bullet, no connecting sentences, no prose block over 4 sentences. "none." is a whole section.

**Collapse each validation query, don't narrate it.** Under the short validation bullets, put one `<details>` per check, with a `<summary>` saying what the check proves, the sql and its output. A reviewer can re-run a query but not a paragraph. Show an old-versus-new comparison as a small table inside that `<details>`.

**On a big change, structure beats the word count.** ~500 words of structured prose was accepted where ~180 words of paragraphs was rejected. When the change has distinct parts:

- **a sub-heading per part** inside the summary, and `---` between top-level sections.
- **a table for any grouping**, the group bolded in the first column and its members stacked with `<br>`. One row per group. When the PR lists many similar things, add a category column.
- **a mermaid lineage graph colour-coded by group** when the change spans a chain of models, with a one-line legend under it. Use `classDef` with explicit `fill`, `stroke` and `color`. Use no edge labels, put `<br>` in long names, and order declarations so no lines cross.
- **one small diagram per alternative** (5–7 nodes) when comparing options, with a red class where each option's cost sits. End the options with what was prioritised, why the winner won, its main cost and when to switch.
- **table rows under ~70 characters**, because the description column is about 900 px wide. Put options as rows with three or four one-word columns.
- **a "how to review" box at the top** as `> [!TIP]`, with numbered steps: what to read first, where the logic sits, what to skim. GitHub renders only NOTE, TIP, IMPORTANT, WARNING and CAUTION.
- **collapse the evidence, expand the change.** Where the config blocks or the shared macro are the review surface, show them inline with one line above each.

**Editing an existing draft is not a rewrite.** When asked to improve a PR body or make it
"more readable", keep every piece of content already in it: all the examples, the ops
notes, the cost section, the checks list. Change the order, headings, sentences and casing,
and keep the template's section headings. Do not apply the budget or the delete-by-category
list. Suggest a cut in the reply instead of making it. Once I cut three of four example
alert messages, a log-colour tip, a no-backfill note and the cost section, and got "nonon,
include all the examples. just make it more readable."

**Reword a rule only after reading the code.** Tightening a sentence about behaviour can
invert it. "alerts only if it wasn't past the threshold in the prior week" became "alerts
only if it was below the threshold at some point in the last 7 days", which is the
opposite. Check the logic before rephrasing it.

**Why:** the PR body is not the record of the work — the ticket is. It is only what a
reviewer needs in order to approve.

**How to apply:** four short sections — what changed (a sentence or two), why (one, or just
the ticket link), what was validated (one number), manual actions. Keep template sections
that don't apply and write "none." under them; never delete one. Then count the words. If
a fact feels too good to cut, put it in the ticket and link it. If the reviewer later asks
for detail you cut, put it in a follow-up comment rather than growing the body.
