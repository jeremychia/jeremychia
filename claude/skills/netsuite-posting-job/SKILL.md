---
name: netsuite-posting-job
description: Write or review a batch job that posts records to NetSuite (journal entries, invoices, credit memos) through its REST and SuiteQL APIs, so a rerun, a retry or two runs at once never book twice and every failure shows. Use when building, reviewing or extending a job that sends data to NetSuite, when replacing an older NetSuite uploader, or when answering review comments on one.
---

# NetSuite posting job

Check every rule below before asking for review. A job that writes to the ledger must post each record exactly once, in the right period, and leave a trail. Cite the [Oracle NetSuite help](https://docs.oracle.com/en/cloud/saas/netsuite/ns-online-help/) for every NetSuite behaviour the code relies on. Where the docs say nothing, prove the behaviour in the sandbox and record the answer in the README.

## 1. Identify each record by its external id

- **Give every record a stable `externalId`** built from the flow, the key of the record and the month, e.g. `EUR_<flow>_2026-10`. An id that changes between runs books the month twice.
- **Read what NetSuite already holds before posting.** Select by the flow's id suffix, not by the ids still in the input, so a record the input dropped is found too.
- **Take the flow's suffix from configuration, never from the data.** Refuse an input id that does not end with it.
- **Prove that NetSuite refuses a second create with the same id.** The docs don't say so. Record the exact error in the README.
- **Never upsert by external id** (`PUT /record/v1/<type>/eid:<id>`). It overwrites a record that Accounting may already have approved.
- **Compare ids ignoring case, and refuse ids that differ only in case.** NetSuite keeps them as two records.

## 2. Compare a posted record line by line

- **Compare every line's debit, credit and ids** with what NetSuite holds, never only the total. Moving an amount between two lines keeps the total.
- **Skip a record NetSuite holds with the same lines.** Report a record it holds differently, and never post over it.
- **Treat an unknown approval status as not booked.** List the codes that count as booked, and stop on any other.

## 3. Hold the input to a contract

- **Read from one interface view per flow**, whose columns are the agreed contract.
- **Refuse an input that is empty or holds another month** than the one asked for.
- **Refuse a column the job does not send.** A new field would otherwise be dropped silently.
- **Make a new field a contract change** agreed with Accounting and the NetSuite owners before it is code.

## 4. Validate everything before posting anything

- **Build every payload before the first post,** so one bad record stops the run while nothing is booked.
- **Name every error in one message:** each record and each id. One fix and one rerun should be enough.
- **Check each record balances, to the cent.** Refuse amounts with more than 2 decimals: NetSuite rounds each line, and a record balanced on more decimals can stop balancing there.
- **Check the record columns agree on every line** of one external id.
- **Require the exchange rate and the customer.** Without them NetSuite uses its own rate or books the line against no one.
- **Look up codes in NetSuite on every run** (currency by symbol, list values by name). Refuse a code that is missing, inactive or there twice. A copied list goes stale, and sandbox ids differ from prod.
- **Read back every id the input sends:** account against its number, subsidiary, customer, class and segments. NetSuite rejects only an id that does not exist, so a stale id posts to the wrong record.
- **Check each customer has the record's currency.**

## 5. Post into the right period

- **Check the period of the date, and of the reversal date, is open** before posting. Use a select-options request on `postingPeriod`, which creates nothing ([selectOptions](https://docs.oracle.com/en/cloud/saas/netsuite/ns-online-help/article_0115100241.html)).
- **Read the period back after posting.** NetSuite can book a date in a closed or locked period into another one, depending on preferences and role ([journal entry approval](https://docs.oracle.com/en/cloud/saas/netsuite/ns-online-help/bridgehead_N1469122.html)), and the select-options answer may not show a lock.
- **Stop and name the record** when it or its reversal landed in another month.

## 6. Expect the approval status Accounting agreed

- **Ask Accounting where the review happens:** in NetSuite, so records land as Pending Approval, or before the data is frozen, so records land as Approved. Link the decision in the README.
- **Ask the NetSuite owners which approval workflow applies to the integration's records,** in the sandbox and in prod. A workflow or the posting role sets the status, not the payload ([journal entry approval](https://docs.oracle.com/en/cloud/saas/netsuite/ns-online-help/bridgehead_N1469122.html)). A workflow can approve small records and hold large ones.
- **List the statuses that count as booked, and fail on any other:** Rejected, Voided or an unknown code.
- **Read the status back after the first post of each subsidiary.** Stop that subsidiary's other posts if the status is not one the process expects. A workflow that rejects every post would otherwise use up every external id of the month.
- **Where the review happens in NetSuite, stop the whole run when the first record comes back Approved.** At most one record then reaches the ledger unreviewed.
- **Warn with the journal number of every record a workflow holds as Pending Approval,** so someone approves it before the close.
- **Find out how Accounting removes a misbooked record.** With "void transactions using reversing journals" on, a journal entry has no Void button and stays unvoided ([preference](https://docs.oracle.com/en/cloud/saas/netsuite/ns-online-help/bridgehead_N1469460.html)). A check that waits for `voided` would then never clear.

## 7. Retry what is safe to retry

- **Retry every read** (SuiteQL, select-options) on 429, 5xx, network errors and timeouts, with a capped exponential wait.
- **Retry a post on 429 as is.** NetSuite took nothing.
- **Look the record up before re-posting after a 5xx or a timeout.** The first try may have created it.
- **Treat a duplicate-id error on a retried post as posted,** after reading the record back. Otherwise the run reports as rejected a record NetSuite holds.
- **Never retry a 4xx other than 429.**
- **Set a timeout on every call.**

## 8. Isolate failures and fail loudly

- **Stop the whole month on an error in our own data:** a missing id, an unknown code, an unbalanced record. It usually means the build or a mapping is wrong for more than the records named.
- **Skip only the affected record** when NetSuite holds it differently or its period is closed. Post the rest, and still fail the run so it alerts.
- **Fail the dry run too** when any record would be skipped.
- **Never catch an error and carry on silently.** Every problem ends in a raised error that names the records.

## 9. Read back and keep a trail

- **Read back every record after posting,** including the ones whose post returned an error.
- **Log each record's NetSuite id and journal number,** posted or skipped, in a form Accounting can search.
- **Write one row per record and run to a table** (status, NetSuite id, number, period, error, dry run or not) before the first prod post. Logs expire, and the input view changes after the run.

## 10. Make it safe to operate

- **Require an explicit `dry_run` true or false, and the month.** Refuse anything else, so a misspelt trigger never posts.
- **Make the dry run show what it would post:** one line per record with subsidiary, currency, period, reversal, line count, debit and net amount per account.
- **Refuse a non-sandbox account outside prod.** Recognise the sandbox from the account id, and log the account every run posts to.
- **Plan for two runs at once.** If the scheduler can't limit the task to one run, prove the duplicate refusal covers it and say so in the README.
- **Run by hand first,** and schedule it only after a few clean closes.
- **Read credentials from the secret store,** and never log them or the auth header.

## 11. Write it like the other jobs

- **Use the HTTP client and the OAuth library the other jobs use** (`requests` + `requests-oauthlib`, HMAC-SHA256, realm with `_`, host with `-`). Never hand-roll the signing.
- **Keep payload building free of I/O,** and keep every NetSuite lookup in one module.
- **Carry amounts as `Decimal` end to end,** and send them with their exact digits (`simplejson` with `use_decimal=True`), never through a float.
- **Order every paged SuiteQL query by a unique key.** Pages are read by offset, so without a full order a row can come twice or never. Send `Prefer: transient` ([SuiteQL](https://docs.oracle.com/en/cloud/saas/netsuite/ns-online-help/section_157909186990.html)).
- **Use the documented lowercase record path,** e.g. `/record/v1/journalentry` ([journal entry](https://docs.oracle.com/en/cloud/saas/netsuite/ns-online-help/section_159886587653.html)).
- **Put "upload" in the folder name** when every other job in the repo pulls data in.

## 12. Test the code and the NetSuite behaviour

- **Unit-test each rule** above with the fewest mock answers that prove it, including each retry sequence: 429 then success, 5xx then found, 5xx then not found then duplicate.
- **Keep a marked sandbox test,** skipped in CI and run before a close. It should post one record, post it again, and read back its period and reversal. A NetSuite release that changes one of these behaviours otherwise only shows at a close.

## Worked cases

**Rule 1.** A job picked the flow's records in NetSuite by the longest ending all input ids shared. When only one id was left in the input, the ending became that whole id, so the records a re-freeze had dropped were never read. The fix took the suffix from the scheduler task, and refused input ids without it.

**Rule 4.** A job stopped at the first bad record. With three unbalanced records, the close needed three rounds of fix and rerun. It now builds every payload, collects every error and raises once.

**Rule 5.** The sandbox already held four October entries that NetSuite had booked in November. The job now reads each entry's period and its reversal's period back, before and after posting.

**Rule 6.** A job stopped after the first entry that came back Approved, because review was meant to happen in NetSuite. A sandbox entry for a cent came back Approved. The NetSuite owners explained that a workflow approves accruals under a threshold and holds larger ones, whoever posts them. Accounting then moved every check to before the freeze. The job now accepts Approved and Pending Approval, warns on each pending entry, and fails on Rejected or Voided.

**Rule 7.** After a 5xx, the job looked the record up, found nothing yet, and posted again. NetSuite answered that the record already exists, and the job reported it as rejected while it was booked. Reading back every record, not only the successful ones, corrects the report.

**Rule 8.** One record changed after posting stopped the whole month. A rejected record stays rejected in NetSuite, so every later rerun of that month would have stopped too. Only that record is skipped now, and the run still fails so it alerts.
