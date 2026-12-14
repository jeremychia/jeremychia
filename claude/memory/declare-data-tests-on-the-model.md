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

**Why:** a singular test is a sql file next to no model, so a reader of the model's yml cannot see it exists. One file with a `case` that labels several problems fails under one name, so the alert does not say which rule broke. Generic tests sit under the model, fail under one name per rule, and can be reused.

**How to apply:**

- Split a multi-rule singular test into one generic test per rule, and give each a `name` that states its assertion.
- Put each under the model whose rows it lists, in a `data_tests:` block. `tests:` is the older alias.
- Pass a custom generic test's inputs in an `arguments:` block, and keep its name about the assertion, not the first caller.
- Give each instance its own description: what a failure means, what it costs, who acts, and whether it clears by itself.
- Render the generic test against prod and against made-up failing rows before pushing, as for any new test.

Related: [[search-for-an-existing-implementation]], [[building-a-new-dbt-model]], [[name-for-the-assertion-not-the-caller]], [[an-assertion-needs-a-test]].
