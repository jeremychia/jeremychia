---
name: declare-data-tests-on-the-model
description: Write a data test as a generic test declared on the model, not a singular sql file; reach for package tests first, then a small generic test of our own
metadata:
  type: feedback
---

**Declare every data test on the model it checks, as a generic test.** Write a singular test file only when no generic test can express the rule. I asked "is there no generic dbt test that could do this?" about two singular tests on a new pair of facts. One of them split into three package tests, and the other became a small generic test of our own.

**Try these before writing sql:**

1. **A filtered core test.** "A refund is paid at most once" is `unique` on the refund id with `config: where: "status = 'paid'"`.
2. **A package test with conditions.** "Every paid refund has a payment" and "every payment's refund is paid" are each `dbt_utils.relationships_where`, with a `from_condition` and a `to_condition`.
3. **A generic test of our own**, when the rule needs something no package test does. "A payout's amount and currency match its refund" compares several columns across two models, so it became `columns_match_related_model(to, key, columns, field)`. It returns both sides of each mismatched column, and compares with `is distinct from` so a missing value counts as a mismatch.

**Reframe the rule until a package test fits.** I wrote a new generic test five times where `dbt_utils` or `dbt_expectations` already had one:

- **"non-zero on at most one row per group"** is uniqueness of the group key among non-zero rows: `expect_column_values_to_be_unique` with a `row_condition`. **"one value per group"** is `expect_column_distinct_count_to_be_less_than` with `value: 2` and a `group_by`.
- **a ratio, share, sum or count per period** is `dbt_expectations.expression_is_true` with an aggregate `expression` and `group_by_columns`. `dbt_utils.expression_is_true` has no group-by.
- **totals of one thing against totals of another, by a key,** is `equal_expression`. Leave out `compare_model` to compare a model with itself. A null group key forms its own group and fails, so exclude nulls in both `row_condition`s. With `tolerance_percent`, a group missing on the model side passes, so use an absolute `tolerance` when a missing day is the failure to catch.
- **a row count or aggregate equal to another model, per group,** is `expect_table_row_count_to_equal_other_table` or `expect_table_aggregation_to_equal_other_table`.
- **"every value in table B appears here"** is `relationships_where` declared on table B.
- **a pair of columns in a fixed list** is `dbt_utils.expression_is_true` with an `or` chain, not a new seed plus generic test.
- **not packaged:** a percent change between consecutive rows (the moving-stdev test fires on tiny moves in a pegged series), a one-sided floor over the last N periods, and a comparison that must skip when the other side has no rows yet.

Two yml traps: quote a group-by expression that contains a comma, or the flow list splits it; quote any value containing `!`.

**Name a data test `assert_<subject>_<assertion>` with no filler.** No articles, 'every', or adjectives such as 'valid'. Example: `assert_vat_rate_period_has_end`, not `assert_every_vat_rate_period_has_an_end`.

**Why:** a singular test is a sql file next to no model, so a reader of the model's yml cannot see it exists. One file with a `case` that labels several problems fails under one name, so the alert does not say which rule broke. Generic tests sit under the model, fail under one name per rule, and can be reused.

**How to apply:**

- Split a multi-rule singular test into one generic test per rule, and give each a `name` that states its assertion.
- Put each under the model whose rows it lists, in a `data_tests:` block. `tests:` is the older alias.
- Pass a custom generic test's inputs in an `arguments:` block, and keep its name about the assertion, not the first caller.
- Give each instance its own description: what a failure means, what it costs, who acts, and whether it clears by itself.
- Render the generic test against prod and against made-up failing rows before pushing, as for any new test.
- Before creating a new generic test file, name in the reply which package test was checked and why it does not fit.
- Prove a swap to a package test is output-neutral: compile old and new against prod and compare the rows. Matching zeros prove nothing, so also loosen both sides the same way (lower the threshold, drop one filter) and compare again.

Related: [[search-for-an-existing-implementation]], [[building-a-new-dbt-model]], [[an-assertion-needs-a-test]].
