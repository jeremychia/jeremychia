## writing

- [Concise, lowercase writing](writing-concise-and-lowercase.md) — lowercase prose everywhere, and the categories to delete rather than trim
- [Plain language in write-ups](plain-language-in-writeups.md) — asked for repeatedly; no jargon (never "vintage" — say snapshot), no query column names as prose, lead with the headline
- [Standard english sentences](standard-english-sentences.md) — plain subject and verb, verb-first bullets, bold labels, numerals, no aphorisms or metaphor-verbs; words-to-avoid table; still lowercase
- [No hard-wrapped prose](no-hard-wrapped-prose.md) — one paragraph is one line in anything that renders as markdown; wrap only code and commit bodies
- [No drafting history in the output](no-drafting-history-in-the-output.md) — writing a document for someone reading it the first time; cut self-correction, invented-detail confessions, "you asked"
- [Explain to a reader who was not there](explain-to-a-reader-who-was-not-there.md) — the write-up shape: what went wrong / what this fixes / what was checked / what happens next, terms explained inline
- [Writing for specialist readers](writing-for-specialist-readers.md) — writing for finance, internal controls or risk readers, or explaining why a figure moved: professional register, explain only the data side, name a cause
- [Links carry where it was said](links-carry-where-it-was-said.md) — source every link and quoted phrase (channel, commit line, ticket field, bot comment); name the search and its blind spots
- [README built for skimming](readme-built-for-skimming.md) — writing or tidying a README, project doc, plan, brief, talk run-sheet or data model description; a heading or bold label per idea, checkboxes, one numbers table, show vs say
- [Write rules as imperatives](write-rules-as-imperatives.md) — rule files and skills lead with the verb; cut the framing that precedes the instruction
- [Charts show the whole set and the source](charts-show-the-whole-set-and-the-source.md) — building an analysis chart, table or page: rank among the full set, and put the quoted source beside every count
- [Look at what you render](look-at-what-you-render.md) — handing over a page, deck, diagram or interface change: screenshot it and look first, keep mermaid decisions short, one small pull request per interface fix
- [Formatting google docs](formatting-google-docs.md) — creating, editing or tidying any google doc: calibri, spacing, teal table headers, coloured status cells, dates as tables, pdf check before handover

## messages to people

- [Draft before posting](draft-before-posting.md) — about to send a slack message, ask for a review, reply to review comments, open a new pull request or touch a pending github review: draft it for my review, never send it directly
- [Structured questions to business stakeholders](structured-questions-to-business-stakeholders.md) — drafting a slack message or question to finance, accounting or any non-engineer; headline number, problem / proposed solution / numbered questions, in lowercase
- [Reporting a problem to another team](reporting-a-problem-to-another-team.md) — writing to another engineering team's support channel about their tool failing; what i see, the error verbatim, bare links, one ask, ~80 words
- [Tickets for others leave design open](tickets-for-others-leave-design-open.md) — writing a ticket a teammate will pick up, or a message to the team that owns a tool: facts and open questions, with done stated as an outcome
- [Documenting for downstream consumers](documenting-for-downstream-consumers.md) — link the consuming code, name a support channel and the real team, keep the sourcing out

## pull requests and git

- [PR description budget](pr-description-budget.md) — writing a PR body from scratch: ≤200 words and the five categories that creep back in; improving an existing draft: keep all its content, restructure only
- [Working on my own pull request](working-on-my-own-pull-request.md) — fixing or updating a pull request i own: search open PRs first, push fixes not comments, one commit per comment, read inline comments, update the body after every push
- [Map decisions to the lines that implement them](map-decisions-to-the-lines-that-implement-them.md) — opening a pull request that implements decisions from a stakeholder thread or ticket: one linked comment per decision on its line
- [What colleagues catch on my PRs](what-colleagues-catch-on-my-prs.md) — self-reviewing before asking for review; what to do when it fires, two matching rows, cost and alerts per run, merge side effects
- [No AI attribution in commits](no-ai-attribution-in-commits.md) — no Co-Authored-By trailer, no "generated with" footer
- [Git hygiene in shared checkouts](git-hygiene-in-shared-checkouts.md) — re-check the branch before committing, branch in place, never stash

## reviewing

- [Review comments walk through the sequence](review-comments-walk-through-the-sequence.md) — writing any review comment: question first, the failure as numbered steps, who gets hurt, then the fix
- [Review comment tone and placement](review-comment-tone-and-placement.md) — writing a review comment on a colleague's pull request: inline on the line, suggestion then principle then why not, full explanation with no "teaching point" label, the repo's own words
- [What to lead a review with](what-to-lead-a-review-with.md) — ordering findings on someone else's pull request: value-changing findings first, a new naming scheme as a lead point, nits labelled and non-blocking
- [Four review steps on every PR](four-review-steps-on-every-pr.md) — reviewing any data pull request, mine or a colleague's: follow documented procedures literally, walk a row across the lookback, find the expected zeros, ask which layer stops scaling
- [Verify before asserting](verify-before-asserting.md) — separate what the code shows from what only the data knows
- [Check your work like a staff engineer](check-your-work-like-a-staff-engineer.md) — asked to "check your work", or self-reviewing with parallel agents: test whether each claim and test would survive a staff review, and report the defects
- [An assertion needs a test](an-assertion-needs-a-test.md) — my most-repeated review comment, and to assert it rather than ask it

## code

- [One-line comments and docstrings](one-line-comments-and-docstrings.md) — business context only; refactor history belongs in the PR
- [Abstract at two callers](abstract-at-two-callers.md) — one caller keeps it inline; one definition per concept
- [Search for an existing implementation](search-for-an-existing-implementation.md) — packages first, then project helpers, reading candidates not filenames
- [Pass only what the code reads](pass-only-what-the-code-reads.md) — giving an object project-wide data: a lean shared field of the fields read; keep the central class in place so other code is untouched
- [Full-word names in code](full-word-names-in-code.md) — naming loop and comprehension variables: `parent`, never `p`
- [Filter, then act](filter-then-act.md) — a loop full of `if …: continue` guards: move scope into a named generator, keep only the deciding condition
- [Name every value, no catch-all else](name-every-value-no-catch-all-else.md) — writing a case, `not in` or var that sorts source values into groups; name each value, send the rest to other, warn on other

## dbt and tests

- [Coding checklist from team reviews](coding-checklist-from-team-reviews.md) — writing a dbt change, before opening the PR; nine checks from descriptions to scan × runs
- [Building a new dbt model](building-a-new-dbt-model.md) — writing a new fact or dim, before the first push: null-safe label comparisons, tests whose parents no task builds, pinned format hooks, dead guards, staging-duplicate tests
- [Filter where the data is read](filter-where-the-data-is-read.md) — writing or reviewing a dbt model with a `where` below the import ctes: move the filter into the import, name it for the rows it keeps
- [Declare data tests on the model](declare-data-tests-on-the-model.md) — about to write a singular dbt test: filtered core test, `relationships_where`, then a generic test of our own, declared under `data_tests:`
- [A failing test should triage itself](a-failing-test-should-triage-itself.md) — writing a data test's failure output: return what the bad column holds, the money at stake and example ids, and weigh the bytes against how often it runs
- [Test descriptions state the invariant](test-descriptions-state-the-invariant.md) — say why a fixture row exists, never what the expected output already says
- [Unit test fixtures use the fewest rows](unit-test-fixtures-use-the-fewest-rows.md) — writing a new unit test: start from the nearest existing test, cut rows to the minimum, drop a test another already covers
- [Restate as of the date the figure was struck](restate-as-of-the-date-the-figure-was-struck.md) — sizing an error in a frozen number; gate the source to the freeze date and prove the method on an untouched control period

## career documents

- [Self-assessment for a manager](self-assessment-for-a-manager.md) — writing a brag list, self-assessment, 1:1 update or promotion case; four numbered parts, highlights first, growth actions as a labelled list, links kept, standard capitalisation
- [Writing a promotion case](writing-a-promotion-case.md) — building a brag doc or promotion case; ask first in BLUF order, end each win on someone else's behaviour, log rejected alternatives, write down 1:1 promises

## how i work

- [Build only what was agreed](build-only-what-was-agreed.md) — after proposing several options or a rollback plan: build only what was explicitly agreed, and never make deleting a shared record the outcome
- [Scratchpad is not durable](scratchpad-is-not-durable.md) — a long-running or scheduled session that keeps scripts, state or a worktree in the temporary scratchpad: commit early, keep helpers in the repo
