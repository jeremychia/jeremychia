# Finom: Key Accounting Processes and Where the Risk Is

**Prepared:** 8 December 2026

**Note on sources:** Finom does not publish how its finance team works. Everything here is worked out from Finom's products and its licence, which are described in [competitive-analysis.md](competitive-analysis.md). Treat each point as a guess to check in the interview.

The document uses international accounting standards (IFRS) terms. Finom may use Dutch accounting rules instead, so ask which.

---

## Summary

The biggest risks are where customer money, regulation and large volumes meet. There are four such processes:

- keeping customer money protected (safeguarding)
- keeping each customer's balance correct
- settling payments
- the new lending products

A data error in any of these can cost money or lead to a report to the regulator. These are also the areas where good data work reduces risk the most. Talk about these four first in the interview.

---

## 1. Risk overview

**How the risk is scored:**

- **Impact:** how much money or regulatory trouble a mistake could cause.
- **Likelihood:** how often a mistake might happen. This is higher when volumes are large or the process is new.
- **Detection:** how likely it is that a mistake gets caught before the month-end close. The detection column is my guess.

Overall risk combines impact and likelihood. I raised it by one level where detection is weak.

| # | Process | Impact | Likelihood | Detection | Overall risk |
|---|---|---|---|---|---|
| 1 | Safeguarding reconciliation | Very high | Medium | Medium | **Very high** |
| 2 | Customer balance ledger | Very high | Medium | Medium | **Very high** |
| 3 | Payment settlement | High | High | Weak | **High** |
| 4 | Lending: loans, interest and loss provisions | High | High, because it is new | Weak, because it is new | **High** |
| 5 | Reporting to the Dutch central bank | High | Medium | Medium | **High** |
| 6 | Card income, disputes and fraud | Medium | High | Medium | **High** |
| 7 | Month-end close | High | Medium | Medium | **High** |
| 8 | Interest account offers and money market funds | Medium | Medium | Medium | **Medium** |
| 9 | VAT on bundled products | Medium | Medium | Weak | **Medium** |
| 10 | Subscription revenue | Medium | Low | Good | **Medium** |
| 11 | Group companies and internal charges | Medium | Medium | Good | **Medium** |
| 12 | Foreign currency | Medium | Low | Good | **Low to medium** |
| 13 | Cashback and rewards | Low | Medium | Good | **Low** |
| 14 | Supplier bills, payroll and staff share options | Low | Low | Good | **Low** |

---

## 2. The high-risk processes in detail

### 1. Safeguarding reconciliation (very high risk)

**What it is:** Finom holds an electronic money licence. This means it must keep customers' money separate from its own money. It does this through a foundation that holds accounts at BNP Paribas. Every day, the total Finom owes its customers must match the money in those accounts.

**What can go wrong:**

- If there is too little money in the accounts, customer money is not fully protected. That breaks the rules.
- If there is too much, Finom's own money is probably mixed in with customer money.
- Timing differences, such as weekends, cut-off times and payments still on their way, cause differences that are not real errors. These false differences can hide the real ones.

**Why it matters now:** Finom used to rely on a partner bank, Solaris, for its accounts. It now runs its own accounts, for more than 300,000 customers.

**Data checks to have:**

- [ ] Each day, compare the total owed to customers with the bank balance. Do this for each account and currency.
- [ ] Label every difference by its cause: timing, fees, failed payments or unknown. Record how old it is and who is responsible.
- [ ] Send an alert when an unexplained difference is too large or too old.
- [ ] Keep a record of which data and which code produced each day's figure, so it can be produced again later.

### 2. Customer balance ledger (very high risk)

**What it is:** the record of how much Finom owes each customer. It is the basis for the safeguarding check above.

It also sets how much capital Finom must hold. Electronic money firms usually must hold capital equal to 2% of the average amount they owe customers. Check which method the Dutch central bank applies to Finom.

**What can go wrong:** a transaction that is counted twice, or missed, makes a customer's balance wrong. Across 300,000 customers, small errors add up. They change both the amount that must be protected and the capital Finom must hold.

**Data checks to have:**

- [ ] For each customer, every day: opening balance plus movements must equal closing balance.
- [ ] Each transaction ID must appear only once across all systems, so nothing is counted twice.
- [ ] The total in the product database must equal the amount owed to customers in the accounting system.

### 3. Payment settlement (high risk)

**What it is:** different payment types reach their destination at different speeds. These include euro bank transfers (SEPA), instant transfers and card payments. Until a payment arrives, the money is "in transit".

**What can go wrong:**

- Money can stay in transit and never be cleared.
- Payments can be returned days later.
- Card payment totals from the card network may not match what customers approved.

These are the most common reasons why unexplained differences build up.

**Data checks to have:**

- [ ] Match each card payment in three places: the customer's approval, the card network's settlement file and the bank statement.
- [ ] Track how long each payment has been in transit. Flag anything that is taking longer than it should.
- [ ] Link every returned or recalled payment to the original payment.

### 4. Lending: loans, interest and loss provisions (high risk, and new)

**What it is:** in November 2026, Finom launched overdrafts of €500 to €20,000 and a credit card with limits of €500 to €40,000. These are available in Germany and the Netherlands. The finance team now needs to record several things:

- interest and fees earned
- expected credit losses, which is money set aside for loans that may not be repaid
- write-offs

**What can go wrong:**

- Under IFRS 9, the money set aside depends on how risky each loan is. Measuring that needs a history of late payments and credit-limit use. A new lending book does not have this history yet.
- Interest on credit that customers can draw and repay at any time is easy to calculate wrongly.
- Finom has not said who funds the loans. If a partner provides the money, the income and the risk must be split correctly between Finom and the partner.

**Data checks to have:**

- [ ] Keep one table with a row per loan. It should show the credit limit, amount used, days late, risk stage and money set aside.
- [ ] Recalculate interest from daily balances and compare it with what customers were charged.
- [ ] Each month, explain how the money set aside changed: new loans, loans that became riskier, and write-offs.

### 5. Reporting to the Dutch central bank (high risk)

**What it is:** Finom must send regular reports to the Dutch central bank (DNB). They cover:

- its capital
- how it protects customer money
- payment volumes
- fraud

Under EU rules on digital resilience (DORA), it must also report major IT incidents.

**What can go wrong:** reports can be late or wrong. The Dutch central bank has fined other firms, such as bunq and Modulr, for weak customer checks and late reporting. A reported number that cannot be produced again later is a problem in itself.

**Data checks to have:**

- [ ] Build every reported number from the same data used for internal reports, never from a separate spreadsheet.
- [ ] Save a copy of the data exactly as it was reported, so the number can be produced again.
- [ ] Keep a calendar of reporting deadlines, with checks that run several days before each deadline.

### 6. Card income, disputes and fraud (high risk)

**What it is:** Finom earns a small fee on every card payment, called interchange. It also pays fees to the card networks, handles disputed payments and absorbs some fraud losses.

**What can go wrong:**

- Income can be recorded when a payment is approved instead of when it is settled.
- Disputed payments can be recorded too late.
- Expected fraud losses can be left out of the accounts.

**Data checks to have:**

- [ ] Record card income from the settlement files, and check it against the card network's invoice.
- [ ] Set aside money for each open dispute until it is resolved.

### 7. Month-end close (high risk)

**What it is:** turning millions of transactions in the product into entries in the accounts.

**What can go wrong:** each type of transaction is linked to an account in the accounts. When Finom launches a new product, a new transaction type can appear with no link. It then goes missing or lands in a general "miscellaneous" account.

**Data checks to have:**

- [ ] Link every transaction type to an account. Send any unknown type to an "other" group that triggers a warning.
- [ ] Check that the total of the accounting entries equals the total from the product, for each day and product.
- [ ] Run close checks every day, not only at month-end.

---

## 3. Medium and lower risk processes

- **Interest account offers and money market funds (medium):** customers' savings go into money market funds. These funds are not on Finom's own balance sheet. However, Finom offers new customers up to 5% interest for 5 months. Finom may pay part of that itself. If so, that cost must be recorded correctly each month. This is close to your Vinted work on Treasury interest.
- **VAT on bundled products (medium):** financial services are usually exempt from VAT, but accounting software is not. If Finom sells both in one package, it may need to split the price between them. It may also be able to reclaim only part of the VAT it pays on its costs. This is my guess; ask how Finom handles it. It is close to your Vinted work on EU VAT rules.
- **Subscription revenue (medium):** customers change plans, get refunds, and prices changed in September 2025. This happens across several countries. It is mostly routine once billing data is clean.
- **Group companies and internal charges (medium):** Finom has a licensed Dutch company and companies in other countries. Charges between them must cancel out in the group accounts. Your LucaNet work on group accounts fits here.
- **Foreign currency, cashback, supplier bills, payroll and staff share options (low):** these are standard processes with good tools.

---

## 4. What to build first

If they ask what you would build first, give this order. It is based on risk and on what other work depends on.

**First, find out what already exists.** Vladimir's central data team already covers regulatory and safeguarding reporting. So you probably would not build safeguarding reporting from scratch. Map what the central team owns first. Then make sure Finance's reconciliations and the regulatory reports use the same balances. See section 2a of [hiring-manager-prep.md](hiring-manager-prep.md#2a-the-likely-state-of-things-today) for what probably exists today.

1. **The customer balance ledger and the safeguarding reconciliation.** Everything else depends on balances being right, and these carry the regulatory risk. Build on the central team's work rather than next to it.
2. **Settlement matching and tracking of differences.** This removes most manual reconciliation work. It also reduces false differences in step 1.
3. **One shared finance data model.** Define customers, accounts, transactions, accounting entries and loans once, in the central data model. Regulatory, month-end and investor reports should all use it.
4. **Lending data for loss provisions.** Build it while the lending book is still small.
5. **Automating the month-end close and adding AI agents.** Do this only once the data underneath can be trusted.

**One sentence for the interview:** "I'd first map what the central team already covers, so Finance and regulatory reporting use the same balances. Then I'd start on the most manual reconciliation."

---

## 5. Questions to check these guesses

- "Who runs the daily safeguarding reconciliation today, and how many differences are fixed by hand each week?"
- "How are the loans funded, and does Finance have loan-level data for loss provisions yet?"
- "Where are new transaction types linked to accounts, and who notices when one is missed?"
- "Does Finom report under international standards (IFRS) or Dutch accounting rules?"
- "Which reports to the Dutch central bank take the most manual work?"

---

## 6. Your experience for each process

| Process | Your evidence |
|---|---|
| Safeguarding reconciliation and customer balances | You reconciled cash positions and found 1.5 million missing UK payment rows. |
| Interest account offers | You matched Treasury's interest to the cent for each country. |
| Month-end close | You automated 5 exports, turned 3 manual checks into automated tests, and kept about €1.5m of double-counted cost out of the August close. |
| Tracking and catching differences | You built a daily status view across more than 1,500 finance checks. |
| VAT on bundled products | You built one VAT rate table in line with EU rules, approved by the Tax team. |
| Group companies and internal charges | You built group accounts systems in LucaNet for 11 listed companies. |
| Lending and regulatory reporting | These are gaps. Say so, and explain how you would learn them. |
