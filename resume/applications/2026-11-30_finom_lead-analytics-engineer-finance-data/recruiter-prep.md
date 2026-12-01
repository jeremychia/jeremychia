# Recruiter Call Prep — Lead Analytics Engineer - Finance Data at Finom

**Application folder:** 2026-11-30_finom_lead-analytics-engineer-finance-data
**Prepared:** 2026-11-30

---

## 1. What the recruiter is screening for

### Viability checklist
- **Finance domain:** clearly covered (accounting background, finance data roles).
- **Close, cash and reconciliation:** close and reconciliation are covered. Cash positions are covered; cash flows and liquidity are a gap.
- **Expert SQL and modelling:** SQL and data models are on the resume. "Dimensional or semantic modelling" is not named, so have a concrete example ready.
- **Data products others depend on:** covered (finance models, controls, check status view).
- **ETL and warehouse, end-to-end onboarding:** Tourlane ingestion is the best evidence.

### Soft skill and culture fit signals
They want autonomy, precision over speed, and a consultant to the business. Mirror this by stating the business problem first, then what you did, and stopping.

### Likely hard question
**"Your resume shows Vinted ending in March 2026 and starting again in August. What happened?"**
*Suggested response frame:* State the true reason in one or two sentences, then what brought you back. Prepare this yourself; I do not know the reason. Expect "Why leave again so soon?" next.

Also prepare for:
- **"This is a Lead role. What have you led?"** Point to scope: accounting rules adopted by Finance teams and controls others use. Be clear about what you led and what you contributed to.
- **"Where would you work from?"** The role is listed in Spain. Know your country of residence and work authorisation.

---

## 2. Your Peak moment

> "Before our August close, I removed 1.45 million euros of double-counted carrier cost, so it did not reach that month's close."

*Why this works:* It shows precision in accounting data, with money at stake. Check you are comfortable sharing the figure outside Vinted.

---

## 3. STAR story prompts

Use situation and task (20%), your action with "I" (60%), a result with a number (20%) and one lesson. Aim for 70% of the detail that feels complete.

### Theme 1: Cash reconciliation and precision
**Source bullet:** "Reconciled cash positions and matched a new balance-based interest accrual to Treasury to the cent."
**Prompt:** What did Accounting need, how did you check your figures against Treasury's, and how did you handle differences? What would you do differently?

### Theme 2: Systematic controls instead of manual work
**Source bullet:** "Recovered €1.6m in carrier overcharges by embedding a risk-based control framework into core datasets."
**Prompt:** How did you decide which risks to test, and what happened when a check failed? What did you learn?

### Theme 3: Consultant to Finance
**Source bullet:** "Got 16 proposed accounting rules adopted by Finance, Tax and Treasury teams, 14 as written."
**Prompt:** Pick one rule. What options did you give, what was the business cost of each, and who decided? Include one where priorities shifted. What would you change?

---

## 4. Company research findings

### Business model and unit economics
Finom sells an all-in-one business account with invoicing and accounting ([job posting](https://job-boards.eu.greenhouse.io/finom/jobs/5041560101)). A competitor's blog reports plans from €0 to €339 a month, limited by transfer volume, users and cashback; check [Finom's pricing page](https://finom.co/en-es/pricing/pricing-compare/?pricing=kmu) ([Vivid](https://vivid.money/en-de/blog/finom-business-account/)). I found no reliable revenue split. My inference: reconciliation of money movements and correct fee accounting are high stakes.

### Competitive position
Named SME fintech and neobank peers include Qonto and Revolut ([Börsen-Zeitung](https://www.boersen-zeitung.de/banken-finanzen/finom-koedert-selbstaendige-und-kmu-mit-buchhaltungsangebot)). Revolut's own comparison page, which is marketing, stresses multi-currency, cards and payment acceptance ([Revolut](https://www.revolut.com/en-BE/business/comparison/revolut-business-vs-finom/)). Finom presents invoicing and accounting as part of its offer ([job posting](https://job-boards.eu.greenhouse.io/finom/jobs/5041560101)). I read it as a challenger.

### Data stack and engineering culture
A closed Data Platform posting said Finom was building on Databricks, with Kafka sources and OpenMetadata ([posting](https://portfolio.northzone.com/companies/finom/jobs/54354778-senior-analytics-engineer)). A central data team posting for regulatory reporting names Databricks and n8n ([posting](https://freehire.me/jobs/analytics-engineer-regulatory-reporting-finom-cceduz5g)). I could not confirm dbt in production. I found no engineering blog.

### Data team size and structure
Postings describe a small central team serving every function ([posting](https://freehire.me/jobs/analytics-engineer-regulatory-reporting-finom-cceduz5g)), and a separate new Data Platform team ([posting](https://portfolio.northzone.com/companies/finom/jobs/54354778-senior-analytics-engineer)). No team headcount found. The company reported more than 500 staff in June 2025 ([FinTech Global](https://fintech.global/2025/06/23/finom-secures-e115m-to-expand-financial-tools-for-smes/)). A [Senior Analytics Engineer (Finance Data)](https://jobs.generalcatalyst.com/companies/finom/jobs/98503226-senior-analytics-engineer-finance-data) listing also appeared in search; I did not open it or confirm it is still live.

### Recent news and growth signals
- €115m Series C in June 2025, with a target of one million business customers by the end of 2026 ([FinTech Global](https://fintech.global/2025/06/23/finom-secures-e115m-to-expand-financial-tools-for-smes/)). Funding totals differ between this source and the job posting.
- An AI-compiled directory reports 200,000 customers (September 2026), the last Solaris-issued accounts closed in February 2026, and extra payment permissions from August 2026 for credit-funded transactions ([Elucidate](https://elucidate.co/directory/finom-payments-b-v-7ecfa2a3b1c5)). Verify before quoting.

### Role-specific insight
Finom describes itself as a Dutch-licensed electronic money institution, not a bank. It says customer funds are safeguarded through a separate foundation, with BNP Paribas as partner bank ([Finom FAQ](https://finom.co/en-es/faq/about-finom/)). My inference: safeguarding reconciliation may be relevant to this role. I found nothing on their internal reconciliation process.

### Suggested opening hook
> "Your posting asks for reconciliation that handles breaks and exceptions systematically rather than by hand. I have built finance controls and reconciled cash positions, and I am an accountant by training."

---

## 5. Opening and closing

### Opening (first 60 seconds)
Use the hook above, then stop.

### Closing statement
> "I bring accounting judgement and the data engineering to turn it into controls Finance can rely on. I'm ready to take the next step; what does it involve?"

---

## 6. Questions to ask

### Impact / success definition
> "By month six you expect independent scope and design calls. Which treasury or reconciliation outcome should be working by then?"

### Team problem
> "Where do reconciliation breaks still get handled by hand, and what causes the most of them?"

### Business / strategy
> "As Finom grows its own licensed accounts and adds credit-funded payments, which Finance processes are under the most strain?" (Verify the permission change first; otherwise ask about growth.)

### Ways of working
> "Sign-off applies to anything feeding high-stakes decisions. Who signs off, and how long does it usually take?"

---

## 7. Call mechanics

- Stand up if it is a phone call.
- Wait two seconds after a story. Lead with the conclusion.
- Use "I", not "we", and credit others where the work was shared.
- Do not share Vinted-confidential detail beyond what you have cleared.
- **Salary and notice:** `profile/logistics.md` has no values filled in. Decide your base salary range and check your contract's notice period before the call. If pushed early: "I'm flexible depending on the full package. Can you share the budgeted range?"
- Ask whether Lead means mentoring only or line management, and what the Spain listing means for someone in Berlin.
