---
name: building-a-new-dbt-model
description: The faults an automated reviewer and the linter caught on a new pair of facts; check for them before pushing any new dbt model, especially in another team's repo
metadata:
  type: feedback
---

**Check these before pushing a new dbt model.** Each one was caught on a new pair of facts by the automated reviewer, the linter or the format hooks, after the model had passed its unit tests.

1. **Compare a mapped label null-safely.** A status label that comes from a left-joined mapping is null for any code the mapping does not know yet. `status != 'processed'` is not true for null, so an unknown status silently kept a refund's old paid time and it read as paid. Write `status is distinct from 'processed'`, and add a mock row with a null label that fails before the fix.
2. **A test that reads two models needs a task that builds both.** Under `indirect_selection: buildable` a test runs only where all its parents are built. Two facts built in separate tasks left both cross-fact tests unscheduled, with no error. Make one model depend on the other with a one-line `-- test depends on: {{ ref('…') }}`, and mock that ref in the model's unit tests.
3. **Run the repo's format hooks at their pinned versions before pushing.** sqlfmt and prettier failed the first CI run on whitespace alone. Run them through pre-commit on the files the branch changed since its merge base, not `git diff origin/main`: main had moved, and the hooks rewrote other teams' files.
4. **Follow the project's linter on materialisation.** A table-materialised fact was flagged for having no clustering. Cluster on the key consumers join on.
5. **A guard that no mutation can break is dead code.** Removing an `if(status = 'processed', …, null)` wrapper left every test green, because the logic above it already returned null in that case. Delete the guard rather than add a test that cannot fail.
6. **Do not repeat tests that staging already runs.** Status codes and new-row id checks belonged to the staging model. The fact's `unique` key test only re-checked its own dedupe, which a unit test covers.
7. **Reword a claim about data that cannot change, rather than test it daily.** "The amount equals the calculation" held on every row and is set once at import. Say "set at import and never changed after", and keep the measurement in the pull request.
8. **Carry personal-data policy tags from staging onto the fact's columns.** Copying the column list does not copy its `policy_tags`.
9. **Read a failed CI log before changing code.** One failure was a credentials 503 from the cloud provider, not the change.
10. **Use the host repo's conventions, not mine.** Test tags that my own repo requires were noise in another team's repo.

**Why:** the unit tests passed on the first push, and every item here still needed another round. Points 1 and 2 would have shipped silently wrong data or tests that never run.

**How to apply:** go through the list after the unit tests pass and before the first push. For point 1, search the new sql for `!=` and `not in` on any column that comes from a left join. For point 2, list each data test's parents and check that one task builds them all. Put every ref on that one line, `-- test depends on: {{ ref('a') }}, {{ ref('b') }}`, with no comment explaining it. dbt records a `ref()` inside a sql comment, so the wording does not matter. Prove it with `dbt ls --resource-type test --indirect-selection buildable --select <task>`. Related: [[coding-checklist-from-team-reviews]], [[an-assertion-needs-a-test]], [[unit-test-fixtures-use-the-fewest-rows]], [[name-every-value-no-catch-all-else]].
