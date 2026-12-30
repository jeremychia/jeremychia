---
name: dbt-pr-review
description: Review a dbt pull request the way the team's dbt reviewers do, by asking the questions they ask most often about grain, incremental windows, cost, layering, reuse, nulls, business logic, naming, docs, tests, downstream impact and Looker measures. Use when asked to review a dbt, LookML or dataverse PR, to self-review a branch before requesting review, to predict what reviewers will flag, or to answer review comments.
---

# dbt PR review

Ask each question below of every model the PR adds or changes. Answer what the repo shows yourself. Post a question only where the author or the data holds the answer. Sections run from the most-asked question to the least. Each question comes from real review comments. If `sources.local.md` sits next to this file, read it: it holds the comment behind each question and the reviewers to watch.

## Running the review in parallel

Split the review across subagents when the PR touches more than one model or more than about 200 lines. Run a small PR in one pass.

1. **Gather once.** Fetch the PR branch and check it out as a detached worktree in the scratchpad. Save the diff and the PR body there. Give every subagent these paths, so none of them re-fetches.
2. **Fan out by lens, not by file.** Launch these four in one message. Each reads the whole diff but asks only its own sections:

   | Agent | Sections | Also give it |
   | --- | --- | --- |
   | Grain and logic | 1, 6, 7 | the consumer macro or model the new rows feed |
   | Runtime and cost | 2, 3, 12 | the scheduler config and the prod query recipe |
   | Structure | 4, 5, 8, 9 | the repo's `REVIEW.md` rule files and `dataverse-dbt-shared` |
   | Docs and tests | 10, 11, 13 | the `data-test-review` skill |

   Add a fifth agent for sections 14 and 15 only when the PR touches LookML, Looker `meta:` or Python.
3. **Seed each prompt with the PR's risky spots.** Read the diff yourself first. Name the joins, windows and claims you want checked, per agent. A bare "review sections 1, 6 and 7" finds less.
4. **Ask for one output shape.** Each agent returns findings with file and line, section, label, the scenario and its consequence, the evidence it verified, and a draft comment. It also lists the checks that came back clean and what it could not verify. Tell it never to post to GitHub.
5. **Merge, then verify.** Drop duplicates across agents and keep the better-evidenced one. Re-check every blocking finding against the code yourself before you report it. Order the result by severity, with section 1 findings first among equals.

## 1. Grain and joins

- **Does this join fan out rows?** Find the key on each side. Check it is unique on the joined table.
- **Is this an unintended cartesian or self join?** Check whether a flag set by the join is true on every row.
- **Does a new row type double existing sums?** A seller row and a buyer row per transaction doubles every Look that sums.
- **Is a dedup hiding a join that explodes?** Ask for the join to be fixed, not deduplicated after.
- **Is the dedup deterministic, and is it needed?** Check the `order by` cannot tie, and that duplicates exist at all.
- **What happens when two rows could match?** Two campaigns on one route, or two batches with the same amount, can each pick the wrong partner. Check that the match uses the key that owns the row, not just an equal value. Ask for a mock row with both.
- **Do the filter and the dedup run in the right order?** Filtering deleted rows first lets a stale version survive. Filtering a period out before picking the latest row picks a row the business never used. Pick the row first, then filter on the row you picked.
- **Is the merge `unique_key` really unique?**
- **Can a column in a multi-column `unique_key` be null?** dbt merges with `=` on each column, so a row with a null key never matches. A re-run inserts it again and doubles it. Ask for one surrogate key column from a null-safe hash, such as `shared.generate_integer_surrogate_key`. Test that one column for uniqueness.
- **Is a validity join point-in-time, with the right bounds?** Check `>=` against `<`, and whether "current record" was meant.
- **Does a simpler join do the same?** Replace a cross join, or two inner joins plus a union, with one left join.

## 2. Incremental window

- **Does the date come from the scheduler, not the clock?** Use `data_interval_end` or `data_interval_start`, not `current_date()` or the first of `partitions_to_replace`.
- **Why this many partitions?** Ask for one day unless data arrives late. Ask whether one day misses late arrivals.
- **Is the window filter inside `is_incremental()`?** A filter on both sides of the block always applies, so a full refresh loads only the window.
- **Does an incremental model have a `unique_key` and an `is_incremental()` block at all?**
- **Does a widened lookback leak into the output?** Extra days read for a rolling window must not be written. A full refresh must not write days before the start date.
- **Do a full refresh and an incremental run give the same answer?** A `lag()` over rows differs when the window drops a month.
- **Does it work when run by hand?** Check the default of every interval var, and the empty data in CI.
- **Does a rerun give the same rows?**
- **Can a row in a closed month change after the close?** Imagine next month's run. If a date or amount for a closed month moves, fix the rule so the value is final once the month closes. A snapshot would only freeze the wrong value.
- **Does an incremental model list its columns and set `on_schema_change`?**
- **Does a removed or renamed column on an incremental model come with a custom query that drops or renames it?** `append_new_columns` never drops a column, so the old one stays in the prod table. The generated LookML PR then fails its schema check, and waiting for the daily run will not clear it.
- **Is the lookback long enough for late records**, such as credit notes or duplicates?
- **Is the usual pattern used?** Prefer `date(x) in ({{ partitions_to_replace | join(",") }})` or `shared.get_partitions_to_replace`.

## 3. Cost

- **Does every read of a big table filter on its partition column?**
- **Is a big source scanned once, not in three models?**
- **What does a full refresh cost?** Name the terabytes. Ask for `full_refresh=false` on a huge source.
- **Should a large table be incremental?** Measure how late each input arrives and what changes in a row after it is written. Then dry-run a narrow window against the full build, and quote both figures.
- **Is the table big enough to partition?** Under 10 GB, cluster instead.
- **Does the logic cost a lot per row?** A date or minute array per row can explode. Ask for direct arithmetic.
- **Do clustering columns match how people filter?** Check the column order too.
- **Does the config take effect?** A view ignores partitioning, clustering and unique keys.
- **Is the materialization right?** Keep staging as a view. Make a pass-through model a view.
- **Is there a dry run for a risky scan?** Ask for one where pruning could fail.
- **What do the extra runs cost in bytes and in alerts?** Twelve runs a day means up to twelve alerts when a source is down. Put a test on the snapshot that gets booked, not on a daily rebuild whose result cannot change.

## 4. Layering

- **Is a mart reading a mart, or a prep reading a mart?** Point to the fact or dim to use instead.
- **Is it reading another project's intermediate model?**
- **Is cleaning in staging?** Dedup, cast and rename there, not in a mart.
- **Is a source imported where the domain already imports it?**
- **Should this be a Looker measure or table calculation instead?**
- **Should the source be fixed upstream instead of remapped here?**

## 5. Reuse

- **Does a model, macro or pattern already do this?** Link the existing one at a pinned commit.
- **Is the same rule now defined in two places?** Move a repeated constant to `vars:`. Join the shared dim instead of keeping a copy. Drifted copies have already caused bugs.
- **Is a constant in `vars:` read by one model only?** Ask for a `{% set %}` at the top of that model instead. A project var is for a value two models share. Drop the unit test's var pins with it.
- **Is the same column list or join condition written out several times?** Ask for the key columns in one `{% set %}` list. Loop over it for the select lists, the unions and each null-safe join.
- **Is a block repeated?** Ask for a jinja loop, an `unpivot` or a macro.
- **Is this column already on the fact?**

## 6. Nulls and edge cases

- **Can this column be null, and what happens then?** Check `concat`, `not in`, `unpivot` and joins on it.
- **Does a default invent data?** Keep null rather than `9999-12-31`, `false` or an empty string. Handle an open end in the join, with `valid_to is null or ...`.
- **Does a coalesce merge "no" with "not found"?**
- **Does an `else` or a `not in` send every unlisted value to a real group?** Name every known value on both sides. Send the rest to `other`, keep null as null, and warn on `other`. A list of only the exceptions has the same flaw.
- **Does `safe_divide` hide a case to handle?** Decide what a zero denominator means, and write that case out.
- **What about a group with no rows, a late record or a fix the next day?**
- **Does an aggregate pick the right value?** `max()` on a version string ranks `2.9.0` above `2.10.0`.

## 7. Business logic

- **Does the definition match the real event and its sibling metrics?** Check creation date against publication date, and add against subtract.
- **Has the assumption been checked against the data?**
- **Does it still hold after a product change?**
- **Where does this number, threshold or start date come from?** Ask for the business reason in the description, and the measurement behind it in the PR.
- **Is the boundary as precise as the rule?** Ask why a start date is truncated to its month when the rule names a day. A truncated boundary quietly lets in extra rows.
- **Will a hardcoded list break when a market, city or category is added?** Prefer a seed, a mapping or the source column.
- **Are test users, deleted records and suspicious users handled on purpose?**
- **Does the column mean the same across every source or channel?** Check that ids that join to users go through id consolidation. When a consumer's table has a column with the same name, join the two on prod. A matching name can hide a different id.
- **Does a string match survive casing and format?** Check the value actually occurs on prod.

## 8. Unused and redundant code

- **Is each column, CTE and constant used downstream?**
- **Is this filter already applied upstream, or true of every row?**
- **Does every column earn its place in the mart?** Drop segments nobody will slice by.
- **Is the config line just the default?**
- **Is code commented out?** Delete it, because git keeps the history.
- **Is a CTE identical to the one before it?**

## 9. Naming and style

- **Does the name follow convention?** Use `num_` for counts, `is_` or `has_` for booleans, `_at` for timestamps and plural model names.
- **Does the name say what the column holds, and match sibling tables?** Avoid abbreviations. Never reuse an input's name for a derived value.
- **Does each CTE name say which rows it keeps?** A `_source` suffix tells the reader nothing. Name a filtered import for the rows its filter keeps. Name a CTE after the value it produces, such as `outbound_` when the column says `outbound`. Avoid a word that fits two cases: return shipments are delivered too. Name a reshaped CTE for what was done to it, such as `live_unpivoted`, not `live_long`.
- **Does a name or description use a term the company has retired?** Use the current term in new names and descriptions, for example the fee name finance uses now, not its retired abbreviation. Ask the source owner in their channel to rename their columns. Check who else still uses the old term.
- **Are there table aliases?** Use full names for lineage. Drop the prefix when a CTE reads one table.
- **Does the SQL follow the style guide and linter?** Use import CTEs, CTEs not subqueries, `group by all`, lowercase and explicit columns. The lint job passes even when it finds warnings. Read its log for "Found issues in", and ask for a fix to each warning on a changed model.
- **Does an amount or duration name its currency, unit or timezone?** Use suffixes such as `_eur`, `_invoice_currency` or `_utc`.
- **Could the model name be confused with another domain's model?**
- **Is the data type right?** Use booleans not ints, and a string for ids too long for a float.
- **Is a hardcoded project id or date a var or `{{ target.database }}`?**
- **Will the name read well in Looker?**

## 10. Docs

- **Does the description match the SQL?** Check the comparison operators, the windows and the configs it claims.
- **Does it state the grain and partition first, in plain words?**
- **Was the yml copied from another model and left wrong?**
- **Does it reuse the existing doc block, worded the same as upstream?** Change a shared description everywhere it appears.
- **Does the description link the document that defines the rule?** Link the Confluence page or decision. Don't paraphrase it.
- **Is every new term defined, and every limit stated?**
- **Does a comment say why, not restate the SQL?** Ask for one on any filter or constant whose reason is not obvious. Ask to move history and temporary notes to the PR.

## 11. Tests

- **Can this data test fail, and what does it scan?** Drop one that upstream tests already cover or the model guarantees.
- **Are tests kept in one layer?**
- **Is the test enforced by the model code it claims to check?**
- **What warns when this assumption breaks?** Ask for a warn test on a new mapping value or a rising "unknown" share.
- **Does each unit test cover a branch, with readable rows?** Add nulls, zero, a second group and each filter on its own. Avoid "foo" values.
- **Does the unit test fail when the new branch is removed?** Delete the branch and run it. Check that no mock row lets two causes give the same output.
- **Does each test say what to do when it fires?** Name the action, who acts, and whether the warning clears after the next run. A test with an empty description tells the person on watch nothing.
- **Does the description list values that no test checks?** When the values come from a source or a mapping, add `accepted_values`, so a new value warns instead of landing in a default bucket. When the model writes the literal itself, the data test can never fail, so cover the value in a unit test.
- **Does a test scoped with `where` say what it asserts?** Give it an `assert_` name for the rows it checks. One example is `assert_return_shipments_have_shipment_id` on a `not_null` limited to returns.
- **Are the unit test's vars pinned?**
- **Was it run?** Expected rows equal to input rows give it away.
- **Could the PR's validation catch the bug?** A comparison against a model that shares the rule only proves the copy matches. Ask for a check against an independent source. Check whether each unit test fixture is a case that occurs on prod.

For test placement, windows and limits, use the `data-test-review` skill.

## 12. Downstream and deployment

- **Does a changed value or removed measure break Looker?** Check the casing of values that dashboards filter on.
- **Who else reads the changed column?** Check other domains.
- **Is a needed full refresh in the to-do list?** A clustering change needs one.
- **Does a drop remove the model as well as the table?**
- **Will the deploy order work?** A custom query runs in CD, so split it into its own PR. Back up before a destructive migration.
- **Does the merge build a model before a table it reads exists?** Read the CD deployment plan on the PR. Exclude a model whose parent is excluded. A post-hook export runs inside the model build, so a test cannot stop the file, and a `+` selector can trigger it by accident.
- **Does the schedule wait for every table the model reads?** Check the scheduler waits, the assets and the retries.
- **Are the exposure, grants, owner and schedule right?**
- **Did the review find bad data in another team's table?** Tell the owner in their channel. Include the query and a few example rows.
- **Is the PR one logical change, with a title that matches?**

## 13. Personal data

- **Does a new column hold personal data?** Then use the pii model, policy tags, partition expiry and a view.
- **Was it privacy-reviewed?**
- **Does personal data stay out of the non-pii models**, staging included? Prefer tags and `access-level` to grants.
- **Does the retention period have a legal basis?**

## 14. Looker

- **Is the measure defined in the dbt yml `meta:`, not hand-written in the `.lkml`?**
- **Is a manual `.lkml` edit covering for a generator that did not run?**
- **Does hand-written LookML carry the `custom_content` tag**, so the generator does not overwrite it? Keep `dbt_exposure` on the model.
- **Does the measure name match its type?** `total_` reads as a sum, so name a count `count_` and a sum `sum_`.
- **Does every measure have a description, a `group_label` and, where casing matters, a `label:`?**
- **Is rounding left to `value_format_name`?** Store unrounded values.
- **Is a ratio built as a measure from its parts**, not stored per row? Reference the measures it divides, so each sum is defined once.
- **Does a filtered measure use `filters:`** rather than a `case` in `sql`?
- **Does an explore on a partitioned table set `always_filter`?**
- **Who still uses a field or explore before it is hidden or dropped?** Check usage and tell the users.
- **Does an edited dashboard keep its `preferred_slug`?** A new slug reads as a new dashboard in the metadata.
- **Does a timestamp state its timezone**, and use the same one as its siblings?

## 15. Python ingestion code

- **Does it follow the house pattern?** Extend the base downloader, read values from config and use enums or constants over magic values.
- **Will a failure show up?** Avoid a broad `try`/`except` and an open `while` loop.
- **Will the scraper selector survive a page update?**

## Writing the comment

- **Ask when the author knows the answer.** Open with "why", "can we" or "did you check".
- **State the scenario and the consequence when the code shows it.** Name the row that breaks and the number it changes.
- **Link the pattern to copy**, at a pinned commit.
- **Name the rule and the reason.** Link the style guide or linter rule where one exists.
- **Label each comment** with "suggestion:", "question:", "nit:" or "praise:".
- **Say in the review summary what blocks the merge** and what does not.
- **Explain the mechanism in plain words, right after the question.** Say what the data does, what the model does with it, and what the reader sees. Then give how often it happens, the fix, and what the fix changes.
- **Use a GitHub `suggestion` block for a wording fix**, so the author can apply it in one click.
- **Show the evidence for every number.** Put the query that produced each quoted figure in `<details>`, with its result table under the query. Make each query run on its own, with no "cte as in the comment above". Re-run the query exactly as posted, and quote only what that run returned. Point to the author's query when the figure is theirs. Put the scan size in the summary.
- **Break each comment into short paragraphs.** Give each point its own line: the question first, then what is wrong, the number, the consequence and the fix.
- **Give the fix and the test request a paragraph each.** Say what the fix does to the rows, not that it "matches the doc". Name the case the mock row adds, not "a mock row would cover it". For example, "adding the carrier check matches the macro doc. a mock row would cover it." became "add the carrier check. these rows then get the checkout label, as the macro doc describes." and "can we add a mock row where the checkout matches a mapping row with no carrier? no unit test covers that case yet."
- **Check every finding against the PR's own sources before posting.** Read the RFC, the request document and every link in the PR description. Run each finding against the author's assumption checks. Drop or reword a finding that the design doc already decides. Flag a place where the doc, the PR body and the code disagree. Reproduce one of the author's figures, so both sides are shown to measure the same rows.
- **Trace a claimed rule to its source.** Ask where it came from when the linked thread does not hold it.
- **On your own PR, leave review notes** that point to the real change and away from reordering.
- **Post one finding per comment**, on the line it concerns. Where a finding repeats on several lines, post the full comment once. On each other line, name the case in one sentence and link the full comment.
- **Post as a pending review.** Leave out `event`, so only the reviewer sees the comments until they submit. Fetch the head commit first, and re-check each line anchor against it.

## My blind spots

- **Hold the rules above even where an older comment of mine said otherwise.** That means null over sentinel dates, the zero case written out instead of `safe_divide`, and dead code deleted.
- **Split a comment that holds two findings.** Post each on its own line, so the author can resolve them one at a time.
- **Give the reason with every request to remove something.** "Remove this comment" alone does not tell the author what to avoid next time.
- **Never let a batch of prod-run notes stand in for the review.** Ask the questions in sections 1 to 7 on the same PR as well.
- **Ask the grain questions in section 1 first**, before cost, docs and naming. Fan-out and cartesian joins are where the real bugs are.

## Worked case

A pull request added a rolling 7-day active-user count to a mart of opt-in toggles. One human pass and one bot pass found these:

- **Grain.** Every user in `joined` was active on the target date, so the 7-day join matched all of them. `is_active_7d` was true on every row, and users active earlier in the week were lost.
- **Reuse.** Three `union all` blocks differed only in a hardcoded toggle. An `unpivot`, copied from a sibling model, replaced them. A date spine from the same model replaced `select distinct`.
- **Window.** The end date came from `partitions_to_replace`, so a run with more partitions would shift it. `data_interval_end` fixed it. A full refresh wrote days before the start date until a filter was added.
- **Nulls.** `unpivot` drops null values, so users without a settings row lost their third-party row. A `coalesce(..., false)` fixed it.
- **Downstream.** `user_type` changed from `new` to `New`, which would have emptied Looker filters. It went back to lowercase.
- **Deployment.** The clustering change needed a full refresh, so it went into the to-do list.
