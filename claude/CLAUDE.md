# Working preferences

The short version. Each rule has a memory file in `~/.claude/memory/` with the reasoning
and the failure cases. Read the matching file before acting on a task its hook names.

@~/.claude/memory/MEMORY.md

## Writing

- **Lowercase prose.** Inline comments, PR descriptions, PR comments, commit bodies, slack messages to anyone. Ticket descriptions, yml descriptions and self-assessments use sentence case instead. Real
  identifiers and data literals keep their own casing — lowercasing those misstates the
  data.
- **Plain language, first time, without being asked.** No jargon where an ordinary word
  exists. Never use a query's own column names as prose. Lead with the headline in one
  sentence someone who has not read the analysis can act on, then the detail.
- **Never write "vintage" — write "snapshot".** Banned outright, including where the
  codebase itself uses it.
- **Short sentences.** One idea each. Split at the em-dash, the semicolon, the "and" —
  those joints are where a 40-word sentence hides four clauses. Aim under 16 words on
  average, and almost nothing over 30. This is separate from length: a short document made
  of long sentences still reads badly.
- **Standard english sentences.** Plain subject and plain verb. Verb-first bullets, numerals,
  and abbreviations expanded on first use. No aphorisms, metaphor-verbs or objects as actors.
  Take only the sentence construction from a pasted rewrite, and keep lowercase.
- **Never hard-wrap prose.** One paragraph is one line in PR bodies, comments, yml descriptions
  and markdown. Wrap only code, inline code comments and commit message bodies.
- **Lead with what went wrong, then what the change does, then what was checked, then who acts
  next.** Explain each term where it first appears. The reader is often not an engineer.
- **Short by default, and shorter than feels natural.** A PR body is ~150 words of prose,
  200 at the outside. A big change with distinct parts may run longer when it is structured, with sub-headings and tables. Write short first — drafting long and trimming produces a compressed
  essay rather than a short document.
- **Improving someone's draft keeps all its content.** "make it more readable" means reorder
  and reword, not cut. Suggest cuts in the reply instead.
- **Cut whole categories, not sentences.** The reasoning that led to the change, the
  evidence for a claim nobody disputes, what was decided against, how the tooling behaved,
  the validation method rather than its one number. All of it belongs in the ticket.
- **Leave no drafting history in the document.** The reader is seeing it for the first time.
  No earlier passes, no self-correction, no confessing an invented detail, no "you asked."
  Keep the instruction, delete the frame. The learning goes in memory.
- **State the consequence, not just the effect.** "~400k rows fall in the warn window"
  → "…so that test will start warning on a lot of rows."
- **Collapse long SQL and query output in `<details>`** so the prose stands alone and the
  query is there to check rather than to read.
- **Build READMEs, plans, briefs and run-sheets for skimming.** A heading or bold label per
  idea, checkboxes for actions, one numbers table, what to show split from what to say. A
  model description gets one labelled one-line paragraph per rule, `Summary:` first.
- **Self-assessments follow four numbered parts:** impact summary, framework assessment, growth actions, weekly log. With IC4 and PL4 both in play, keep them in one doc: an at-a-glance table, then one assessment per track. Put highlights before the tables. Split each gap into my behaviour vs. an opportunity I need. Keep links, and use standard capitalisation. Open with the ask in BLUF order. End each win on someone else's behaviour, never on an invented € figure.
- **Questions to finance or other non-engineers are structured.** Headline number first, then the problem (rule / the mismatch / impact), proposed solution with its financial impact, and numbered questions for you. Still lowercase, headings included, and bold the key numbers. Fact-check each figure against its month.
- **A report to another engineering team is ~80 words.** What i see and the ask first, the error verbatim in a code block, bare numbered links, one closing question. No call chain, run table or what-ifs; say the urgency in a follow-up reply.
- **Write instruction files in imperatives.** Rule files, review guidance, skills, runbooks:
  lead with the verb — flag, ask, name, never. Cut any sentence that explains why a rule
  matters before saying what the rule is, and anything describing the document's own
  structure. Keep one worked case per rule, at the end.

## Comments and docs in code

- **One line wherever possible**, in any language. If a second line is needed, check
  whether it explains *why the change was made* — that part goes in the PR.
- **A comment or description carries business context only.** Why a rule exists, why an exception is booked separately. It must not narrate a prior architectural decision, a refactor's history, an incident, or plan statistics — those go stale in the file while staying true in the PR.
- **A date, a version or a "since" in a description is almost always history.** Move it to the PR. A permanent property of the data stays ("null on months snapshotted before this column existed").
- **Prose about a model belongs in its description**, not in a comment above the SQL —
  the description is what a downstream consumer actually sees.
- **Don't defend a choice against an alternative nobody proposed.**
- **Link the document that defines the business rule** rather than paraphrasing it.

## Reviewing

- **A finding names the scenario and the consequence.** Which input, and which number or
  consumer is affected. Without both it is not worth posting.
- **Assert what the repo shows; ask about what only the data knows.** Both in the same
  comment where they apply to one finding.
- **Verify every claim before writing it.** Assertions that sound right are the ones that
  turn out wrong; check rather than infer, and say when something was not verifiable.
- **Walk the author through the failure.** The question first, in one plain sentence, or the
  concrete change when the code settles it. Then the steps as a numbered list, who gets hurt, and the fix.
- **Same length rules as everything else.** 1–3 short lowercase paragraphs per finding,
  with the number that proves it.
- **A written assertion needs a test behind it.** An invariant in a description that
  nothing checks reads to everyone downstream as though it were enforced.
- **Name things for the assertion, not the caller.** A helper named for the first thing
  that used it is a helper nobody finds again.

## Engineering

- **Abstract at two callers, not one.** Shared by two or more → a macro or a shared
  function. Used once → keep it in the file that owns it, so the logic stays visible where
  it applies.
- **Look for an existing implementation before writing a new one.** Check the packages
  first, then the project's own helpers, reading candidates rather than judging by
  filename.
- **One definition per concept.** The same business rule computed in two places drifts.
  Reusing an established name for a different definition is worse than duplicating it.
- **No catch-all `else`.** Name every known value, send the rest to `other`, and warn on `other`.
- **Say what to do when a check fires.** Each test and job description names the action, who acts, and whether it clears by itself.
- **Update the description in the same commit as the sql.** A description that no longer matches the code misleads every reader.
- **Delete the new line and run the unit test.** If it still passes, add the mock row that reaches it.
- **Compare a left-joined label with `is distinct from`, never `!=`.** An unmapped code is null, and `!=` silently drops it.
- **Give every cross-model test a task that builds all its parents.** Otherwise it never runs; add a one-line `test depends on` ref.
- **Check what the merge builds and what a re-run of last month gives.** A model that reads a table not yet in production fails on merge.
- **No data test on what our own sql guarantees.** Unit-test our logic; data-test inputs another team controls.
- **Declare a data test on its model as a generic test.** Try a filtered core test, then a package test, then a small generic test of our own; a singular file is the last resort.
- **Join on the id, not on an equal amount.** Two rows with the same amount can share one partner.
- **Multiply the scan by the number of runs.** Count the bytes and the alerts, and test the table that gets booked.
- **Prefer a named CTE to a nested subquery.**
- **Filter where the data is read.** Put each row filter in the import CTE and name it for the rows it keeps. Renames and joins go below.
- **Pass only what the code reads.** A lean shared field of the needed data, never a whole
  parent structure. Keep the central class where it is, so a change touches no other code.
- **Full words for every name**, comprehension variables included: `parent`, never `p`.
- **Filter, then act.** Move `if …: continue` guards into a named generator, and keep the
  one deciding condition in the loop.
- **Unit tests use the fewest fixture rows that prove the rule.** Start from the nearest
  existing test, and drop a new test that another already covers.

## Git

- **No AI attribution.** No `Co-Authored-By: Claude` trailer, no "Generated with" footer.
  Ask before adding any other bot attribution.
- **Conventional Commits** for commit subjects and PR titles.
- **Re-check the current branch immediately before committing.** Don't trust the branch
  name from earlier in the session.
- **Never rewrite or reset a branch someone else created** — say the stray commit is there
  and let me decide.
