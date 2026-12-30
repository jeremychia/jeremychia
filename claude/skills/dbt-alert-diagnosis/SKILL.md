---
name: dbt-alert-diagnosis
description: Diagnose a daily dbt warning alert posted in Slack, with one agent per failing test. Each agent reads the test's source and description, runs the failing rows in the warehouse, traces the lineage down to the source that is wrong, and drafts the follow-up message and the thread update. Use when asked to triage, diagnose, look into or clear the daily dbt alerts, or an on-duty alert thread.
---

# dbt alert diagnosis

The on-duty person answers each alert in its thread, with one reply per failing test. Each reply says whether the case is known, gives the cause in one sentence, links where the follow-up lives, and says when the warning stops. Every warning ends the day with an owner and a next action. A case that stakeholders accept as fine gets a rule change in the test, never an id list and never a "known issue" with no action.

Read the project's alert reference before step 1. It is a memory note whose name ends in `-alert-reference`. It holds the alert's channel, the warehouse locations and the case log. If there is none, ask the user for those values and write the note.

## 1. Find the alert and the failing tests

- [ ] Read the alert the user links, or else the latest one in the reference's channel. Search with `include_bots: true` and `sort: timestamp`.
- [ ] Read the alerts posted after it in the same channel that day, such as a failed deploy or a model error. Read each one's thread first: an owner who has replied with a fix PR needs no diagnosis, only a line saying what happens if the fix is not deployed before the next run.
- [ ] Read its thread. The alert lists tasks, which are models, not tests. Take the failing tests from the test-results table in the reference once the warehouse login works (step 2). Use a triage bot's list only as a fallback, because it is often cut off.
- [ ] Read the last two or three alert threads for the same tests. Note what people found, who they asked and what they promised. A test with a human reply that names a tracker and a stop condition is **known**.
- [ ] Read the case log once.
- [ ] Note the days with no human reply. Rows that entered and left a test's window on those days were never sent to anyone.
- [ ] Group tests whose description says they fail on the same rows. Treat each group as one issue.
- [ ] Check each earlier follow-up thread for replies before drafting. An owner may have answered, or moved the question to another thread. Read that thread too.
- [ ] For a test that is new today, find the PR that added it. A test merged the night before warns on its first run, and its PR usually says why.
- [ ] Match an alert task to its test through the test-results table. A test with `test_depends_on` runs in that model's task, not the declaring model's.
- [ ] Check a test whose count is unchanged yourself: compare its stored failures with yesterday's keys. Spawn an agent only for a test whose rows changed or are new.

## 2. Log in to the warehouse once, before spawning agents

- [ ] Test the login with `select 1`. If it has expired, start the login command in the background and tell the user to finish signing in in the browser.
- [ ] Build a throwaway client in the scratchpad, never in the project's own environment. Write a script that reads SQL from stdin and prints the rows. Hand its path to every agent.

## 3. Spawn one agent per issue

Spawn all agents in one message, so they run in parallel. Give each the brief below, filled in, with the reference's values. Tell it to return findings and never to post, edit or commit.

> Diagnose the failing test `<test>` on `<model>` from the `<date>` run. The triage bot reports `<count and summary>`. Earlier threads say: `<what is known, with links>`. Query with `<script> < query.sql`.
>
> 1. **Source.** Read the test from the default branch on the remote, never the local checkout. Read its yml declaration and any SQL file. Note the `where`, `severity`, `warn_if` and `meta`. Read the model's `meta` as well as the test's.
>    - **`meta.dashboard`.** Open it. It often lists rows the test leaves out, such as older rows or the last days, so compare its count with the test's.
>    - **`meta.provenance`.** Read every link. `was_informed_by` threads record what other teams already agreed, `was_attributed_to` names each team and its channel, and `was_generated_by` names the ticket. The user adds entries here, so treat each one as current. List the open PRs that touch the model or the test, because new context often sits in an unmerged PR.
> 2. **Description.** Quote it. It is the first authority on what to do. If it lacks the impact, the context, or who to contact, say which parts are missing.
> 3. **Rows.** Say what one failure counts: a line, a pair or a combination. Read the stored failures. An aggregate test returns one count row. In that case run the test's `where` against the model and break the rows down by the columns that explain them. Never materialise a view.
> 4. **Lineage.** Walk the failing rows down the refs and sources to the first table where the value is already wrong: a seed, a sheet, a vendor file, another team's table, or our own sql. Show one example key at each step. Check merges on that path in the last 7 days. Search Slack for incidents and releases on the source system in the same days.
> 5. **Never assume.** Separate what the query showed from what you infer. If the cause depends on a business decision or on another team's intent, write it as a question and name who can answer it.
> 6. **Next days.** Say which rows will warn in the next few runs, so the thread can say so before they do.
> 7. **Owners.** Take the threads in `meta.provenance.was_informed_by` and the people informed in earlier alert threads: the people tagged, the threads and channels linked, the tickets. Use the same people and the same thread. If neither covers it, use the owner the description names, then the channel of the team in `was_attributed_to`. If none of them names anyone, say so.
> 8. **Return:** known or new, the cause in one plain sentence, the evidence (rows, amount, one example key, the query in a code block), the source that is wrong, who to inform and the thread where they were informed before, when the warning stops, open questions, the missing parts of the description, the dashboard link or the lack of one, and the provenance to add (step 6).

## 4. Decide the follow-up for each issue

- Inform the people and threads the agent found in the provenance and earlier alert threads (brief step 7). If it found none, ask the user who to tell.
- Reply in an existing thread with another team rather than starting a new one. Send only the keys that are new since the last message.
- Before asking a vendor a question, check the test's provenance and the earlier thread. Do not ask what they already answered.
- Read the vendor's stated process in the thread, such as a retry window. Do not ask about rows still inside it. Note the date the window ends and send the rows still open then.
- When the vendor's window is longer than the test's, rows leave the test before they are due. Keep their keys, so they are not lost from the alert.
- Draft only for the team that must act. Leave out a consumer who is already waiting on the answer, unless the user asks.
- If stakeholders confirm a case is fine, propose a rule-based change to the test. Raise `warn_if` only for a case in the case log, with a one-line comment naming the case.

## 5. Draft the messages

Apply every writing rule from memory. Name the consequence, not only the count.

**Follow-up message, one per team.** Name the channel or thread above the draft. Lead with the question, then the rows (count, amount, one or two keys), then what happens if nothing changes, then what you need and by when.

**Every draft carries links.** Link the alert thread, the PR, the ticket or the earlier thread behind each claim. Fill in real URLs before showing the draft, never `<link>` placeholders. For a follow-up not sent yet, link the thread it will go in.

**Thread update, one reply for the alert thread.** Keep it to two lines per test at most:

```
`<test name>`: <known|new>. <cause in one sentence>. <link to the follow-up>. <when it stops>. <dashboard link, if meta.dashboard has one>.
```

- Leave out what the triage bot already said, and leave out the method.
- Name a person only to ask them something.

Show every draft in chat first. Create Slack drafts only once the user approves them. Never send. A channel takes one attached draft, so put all thread updates in one message.

## 6. Record what is left

- [ ] Add each test whose description lacks impact, context or who to contact to the project's description backlog memory. Give the test, the model, the missing parts, and draft wording.
- [ ] Write the provenance to add as a `meta` yml block the user can paste into the test, and put it in the same backlog entry. Use PROV-O style: `was_informed_by` for each thread where a rule or a fact was agreed (`description`, `url`, `at_time`), and `was_attributed_to` for each team that supplies or decides it (`agent`, `role`, `channel`). Name teams, never people, and give each team's own channel. Leave out the upstream sources. Check the open PRs first, so a link already proposed there is not added twice.
- [ ] Propose a `meta.dashboard` for a failing test that has none, when a dashboard already lists its rows. Name the dashboard and the test.
- [ ] Propose new case-log rows and changed stop conditions to the user. Do not write the case log yourself if another process owns it.

## Worked case

Two country checks warned on 7 rows each. Their description says they fail on the same rows, so one agent took both. The rows traced to transfers into test wallets, which have no country because test users are filtered out upstream, so the journal books them to a default country. Four of the rows were new, so the follow-up asked the payments team whether those were tests too. The thread update was:

```
`assert_..._buyer_country` and `..._seller_country`: known. all 7 are test wallet transfers. rule-based exclusion proposed in <ticket>. asked payments about the 4 new ones: <link>
```
