# Interview Prep: Lead Analytics Engineer, Finance Data at Finom

**Application folder:** 2026-11-30_finom_lead-analytics-engineer-finance-data

**Interviewers:**

- Vladimir Beloborodov, Head of Central Data and BI. He is probably the hiring manager.
- Aleksander Małaszewicz, Senior Data Engineer.

**Interview date:** not yet known

**Prepared:** 8 December 2026

**Related documents:**

- [competitive-analysis.md](competitive-analysis.md): Finom's market and competitors.
- [accounting-risk-map.md](accounting-risk-map.md): Finom's accounting processes and their risks.

---

## 0. Three things they should remember about you

People usually remember about three things from an interview. Choose them in advance. Mention each one at least twice, in different stories.

1. **"The accountant who writes the tests."** You understand the accounts the way the finance team does, and you build the checks the way an engineer does. Say this at the start, and again when you describe how you work with Finance.
2. **"To the cent."** At Vinted you did three things that show this:
   - You matched Treasury's interest figures to the cent for each country.
   - You found and reconciled 1.5 million missing UK payment rows.
   - You kept about €1.5m of double-counted cost out of the August month-end close.

   Their job description says they choose precision over speed. These examples prove you do too.
3. **"Checks before the close, not after."** This matches their goal of handling differences automatically rather than by hand. Three examples show it:
   - You built a daily view of more than 1,500 finance checks.
   - You turned 3 manual checks into automated tests.
   - You recovered €1.6m by building controls into the data.

**A sentence to leave them with:** "I turn accounting rules into data rules that Finance approves, and then I make the data prove it every day."

---

## 1. Who the interviewers are

### Vladimir Beloborodov, Head of Central Data and BI

**At Finom (since June 2023, about 3.5 years):**

- He built and leads the central data team, including its strategy, how it works and who it hires.
- He led the move of the company's data from Google BigQuery to Databricks.
- He is building one shared set of business definitions in Databricks, called a "semantic layer" and "unified ontology". It controls the data used for business reports, regulatory reports and reports on protecting customer money.
- He built an AI assistant that answers business questions using those definitions.
- He hired junior and mid-level "AI analysts" so the team can grow its output without hiring many more people.

**Before Finom, he worked in finance at banks:**

- **Bank Otkritie, Head of Analytics and Performance (2018–2023).** He brought data and reporting together across 4 business lines and built a team of 20. He cut reporting delays to 1–2 days. He also cut data storage costs by 26% through better data management.
- **VTB24, Head of Unit in the Finance Division (2015–2018).** He worked on customer lifetime value, pricing and a model for sharing out costs.
- **Banca Intesa.** He worked on management reporting and on a system for internal fund pricing. He also ran the yearly business plan and quarterly forecasts.
- **TransCreditBank and Raiffeisen Bank.** He worked in planning and analysis.

LinkedIn lists his top skills as data visualisation, accounting and business analysis.

**Education:** a master's degree in economics, an economics degree from Finance University in Moscow, and a banking diploma from a college run by the Central Bank of Russia.

**What this means for you:**

- He is a banker who became a data leader. He has done planning, management reporting and internal pricing himself.
- Using finance words will not impress him, but using them wrongly will stand out.
- He thinks in shared definitions: each business measure defined once and approved, with AI tools reading from them. He will want to know that your finance data would fit inside his shared definitions, not sit next to them as a separate version.
- Start with the business result, then explain how the data is controlled.

**Public information:** I found nothing about him online beyond LinkedIn. His team's own job advert gives a sense of how he thinks ([job advert](https://job-boards.eu.greenhouse.io/finom/jobs/5041538101)). It says the team owns "the central data model, the certified metrics and the rails through which the company and its AI agents use data". It also says that "evaluating output quality is part of delivery". Check his LinkedIn activity yourself, as it needs a login.

### Aleksander Małaszewicz, Senior Data Engineer

**At Finom (since June 2024, about 2.5 years):** he builds data pipelines in Apache Airflow, writes SQL data transformations in Google Dataform and stores data in BigQuery. He also builds Power BI reports. He has recent Databricks certificates.

**Before Finom:** he was a Senior Data Analyst at Weby Corp from 2019 to 2024. There he worked with Airflow, Power Automate, Power BI and Python forecasting. Before that, he was a physics researcher at Belarusian State University.

**Education:** a bachelor's and a master's degree in physics from Belarusian State University.

**What this means for you:**

- He will test your technical skills.
- Your tools match his well. dbt does the same job as Dataform, and you have used both BigQuery and Snowflake.
- He probably worked through the move to Databricks, so he knows where the problems are. This is my guess from his certificates.
- He will want to know four things:
  - whether you write the SQL yourself
  - how you load only new or changed data
  - how you load a data source from start to finish
  - whether your pipelines run without his help
- His physics training suggests he values careful reasoning over buzzwords.

**Public information:** I found nothing beyond LinkedIn.

---

## 2. What they need from this hire

**Vladimir:** Finance is his team's main partner. Today he probably handles many of Finance's requests and problems himself. He needs someone who can:

- take ownership of the data for Treasury, Reconciliation and Accounting
- disagree with Finance constructively, without needing him in the room
- build data that fits inside his shared definitions

Two recent changes make this more urgent:

- Finom no longer uses Solaris, so it must check its own records against the bank accounts that hold customer money.
- It launched lending in November 2026.

Both mean more reconciliations. He wants these handled by data, not by people. This is the same thinking behind his AI analysts: more output without more staff.

**Aleksander:** he needs a lead who builds pipelines that run without constant attention. The job description names this as one of two things that need approval. He also needs someone who documents and tests their work well, so he is not called in to fix Finance data.

**What they most fear:**

- **Vladimir:** someone from the finance side who builds a separate version of the numbers outside his shared definitions, and who still passes every Finance disagreement back to him.
- **Aleksander:** a "lead" who designs solutions on slides and leaves him to build and run them.

---

## 2a. The likely state of things today

**Summary:** if you are Finom's first dedicated finance data hire, Finance probably runs mostly by hand, on a data platform that has only just changed. This section is worked out from the job description's wording, so treat each point as a guess to check.

**Be careful with "first".** The job description says you would support an existing "corporate finance data partner". So someone already works on finance data for corporate finance and investor reporting.

### What probably exists today

1. **Reconciliation is done by hand.** The job description wants matching, breaks and exceptions "handled systematically rather than by hand". That means they mostly are not today. Finom also has a whole Reconciliation team. Teams are rarely staffed for work that is automated. Expect spreadsheets, bank portals and perhaps a basic vendor tool.
2. **Treasury data barely exists.** The job description says "build out treasury data: positions, cash flows and liquidity". "Build out" usually means little is there today. Treasury probably works from bank statements and spreadsheets, without a trusted daily view of cash.
3. **The month-end close runs on manual exports.** You would support Accounting with "data, checks and integrations behind their close", and build "integrations with the systems Finance uses". This suggests the accounting system is not yet connected to the data platform. Accountants probably download exports and rebuild numbers in Excel.
4. **Different teams use different numbers.** The job description asks for "one shared model and set of definitions" with the corporate finance partner. Companies usually ask for this when investor reports and the accounts do not quite agree.
5. **The data platform is still settling.** Vladimir moved the company's data from BigQuery to Databricks. Aleksander's profile still lists Airflow, Dataform and BigQuery. Finance data may sit on the old platform, the new one, or both.
6. **History is split across the Solaris switch.** Customer accounts used to sit with Solaris and now sit on Finom's own system. Trends, balances and reconciliations must join two systems with different formats. This is a common source of differences nobody can explain.
7. **New products arrived before the finance data did.** Lending, the interest account and the US dollar fund all launched in 2026. The finance work for each was probably set up by hand to meet the launch date. Lending carries the most risk, because loss provisions need loan-level history.
8. **Some of this already belongs to the central team.** Vladimir's profile says his shared definitions already cover regulatory and safeguarding reporting. Finom has also advertised a separate regulatory reporting role. So you probably would not build safeguarding reporting from scratch. You would connect Finance's reconciliations to what exists, without creating a second version.
9. **The finance team may be unsettled.** This is weak evidence. A few Glassdoor reviews mention weak management in Finance. Finom also plans to grow with AI agents rather than more staff, which suggests a small, busy finance team. Processes may depend on one or two people who know how things work.
10. **The role may have changed shape.** A "Senior Analytics Engineer, Finance Data" listing appeared earlier, and this role is advertised as "Lead". Either the earlier role went unfilled, or the scope grew, perhaps with lending. Ask about it.

### What this means for how you present yourself

- **Lead with Tourlane as well as Vinted.** At Tourlane you were the only finance data person. You owned the roadmap and worked as product manager, analyst and engineer at once. That is the closest match to this job. Vinted proves precision; Tourlane proves you can start from nothing.
- **Use your consulting years.** At LucaNet you worked with 11 finance teams. You learned how their processes ran and took each project from requirements to go-live. That matches their wish for someone who works "like a consultant to the business".
- **Have a first 90 days answer that does two things at once:**
  - **One quick, visible win** to earn trust, such as automating the worst manual export in the close or one painful reconciliation.
  - **The foundation, built alongside it:** one model of accounts, transactions and accounting entries, connected to Vladimir's central model rather than built next to it.
- **Do not open with AI agents.** On top of manual processes, agents only automate the mess.

### Risks for you

- **Too much demand on day one.** Treasury, Reconciliation, Accounting and corporate finance will all want your time. You will need to say no early, with reasons. Unclear, shifting requests drain you, so ask how priorities are set.
- **Two sides to answer to.** You would report to the central data team but serve Finance. Ask who decides when the two disagree.
- **No peer.** You may have nobody to debate finance data design with, and you work best with one or two peers.
- **Pressure to add AI agents too early.** Finom talks about agents a lot. Ask what is expected in the first six months.

### Questions that confirm the state

- "Who reconciles today, with what tools, and how many differences are fixed by hand each week?"
- "Where does Finance data live after the move to Databricks, and is the accounting system connected?"
- "What does the central team already own in safeguarding and regulatory reporting?"
- "This role was advertised as Senior before. What changed?"
- "What has the corporate finance data partner already built, and where do the numbers disagree?"

---

## 3. What they will test

### Understanding of finance processes (Vladimir)

He has worked in planning, internal pricing and management reporting at banks. He will test whether you understand why a number matters. Expect topics such as:

- the general ledger and the month-end close
- the difference between cash balances and cash flow
- how long payments take to settle
- how customer money is protected

A good answer explains what a data error would do to the accounts, not just that the data was wrong.

### One definition for each measure (Vladimir)

His team's main asset is its shared definitions and approved measures. Expect questions such as "How would you model treasury or reconciliation data?" and "How should Finance and the central data team share definitions?"

A good answer covers five points:

- shared core records, such as account, transaction, customer and accounting entry
- one clear level of detail per table
- tests
- a record of where the data came from
- each measure defined once and reused

### Hands-on engineering (Aleksander)

Expect questions on:

- SQL
- loading only new or changed data
- scheduling pipelines
- bringing in a new data source from start to finish
- handling data that arrives late or is corrected

A good answer names specific decisions and why you made them. Examples are which key you match records on, how far back you reload data, and how you make sure a rerun gives the same result. Also say what you test at the source and what you test later.

### What "lead" means: hands-on or managing people (both)

The recruiter raised this. The job description does not include managing people. It asks you to own the plan for finance data and to coach others.

Say you are a hands-on lead. You write most of the code, set the standards, and help others grow through code review. Two examples prove this:

- You raised automated test coverage from under 1% to over 50% in four weeks.
- At Tourlane, you owned the finance data plan as the only finance data person.

### Hard questions the recruiter flagged

- **"Your Vinted dates show a break from March to August 2026. What happened?"** Give the true reason in two sentences, then say what brought you back. Expect a follow-up: "Why leave again so soon?"
- **"Where would you work from?"** The job is listed in Spain, and Vladimir is in Valencia. Know your answer on Berlin, remote work and travel.

---

## 4. Your stories for this interview

This is not a screening call, so your stories need more depth. Use the STAR format: Situation, Task, Action, Result. Spend most of the time on the Action, and explain your reasoning.

Start with the finance problem, then the technical solution, then the result. The recruiter asked for exactly this.

### Story 1: Reconciliation and accuracy for Treasury

**Resume line:** "Gave Treasury numbers they trust: interest matched to the cent by country, and 1.5m missing UK payment rows reconciled."

**Prepare answers to:**

- What did Treasury need, and what would have happened if the interest was wrong?
- How did you match the records? Which keys, tolerances and timing differences did you use?
- How did you find the 1.5 million missing rows, and what caused them?
- How does a difference show up now, and who deals with it?
- What would you change if volumes were ten times larger?

**Why Vladimir will care:** this is the closest thing on your resume to Finom's daily check of its own records against the bank accounts that hold customer money.

### Story 2: Turning a manual finance process into an automatic one

The recruiter asked for one detailed project example. Use this one.

**Resume line:** "Recovered €1.6m in carrier overcharges by embedding a risk-based control framework into core datasets to detect billing discrepancies."

**Prepare answers to:**

- What was the manual process before, and what did it cost?
- What did you decide personally? Which risks did you test first, and why?
- Which checks became automated tests, and which stayed as reconciliations?
- What happened when a check failed, and who dealt with it?
- What was the €1.6m, and how was it measured?
- What did you learn?

**Backup example:** the daily view across more than 1,500 finance checks.

**Why Vladimir will care:** it shows the business cost and value of data work, which his team's job adverts ask for.

### Story 3: One definition that Finance approves (working with stakeholders)

**Resume line:** "Aligned VAT with EU place-of-supply rules at the source, approved by Tax, by auditing every VAT rate and proposing one rate table."

**Backup line:** "Turned accounting and tax judgment into data rules that five finance teams agreed, most traced to their standard (IAS 37, EU VAT)."

**Prepare answers to:**

- How did you find out what was needed?
- Where did you disagree with Tax or Finance, and what evidence did you use?
- What options did you offer, and who made the decision?
- How is the rule now built into the data so it cannot drift?
- What would you do differently with a team that disagrees?

**Why Vladimir will care:** a rule based on an accounting standard and defined once is exactly how finance data fits into his shared definitions.

### Story 4 (for Aleksander): A technical decision under cost and time pressure

**Resume line:** "Cut pipeline runtimes by 75% and query volume by 1.5TB a day through incremental model redesign, maintaining SLAs."

**Prepare answers to:**

- What did the model do before?
- Why did you choose to load only new or changed data? What key did you match on, and how far back did you reload?
- How did you handle rows that arrived late or were corrected?
- How did you prove the new results matched the old ones before switching over?
- What went wrong?

**Why Aleksander will care:** it shows you build pipelines that are cheap and run without help, which affects his own workload.

---

## 5. Questions to ask them

Choose two. The first two will tell you the most.

### What Vladimir needs from this hire

> "Finance is your team's main partner. In six months, which Finance conversations would you most like to no longer be part of?"

**Why ask:** it shows you understand his workload. It also tells you what "working independently" really means to him.

### The state of the data (for Aleksander)

> "After the move from BigQuery to Databricks, where does Finance data live today, and what still runs in Airflow and Dataform?"

**Why ask:** it tells you how much is new building and how much is clean-up after the move.

### Vladimir's own career

> "You ran planning and internal pricing at banks before building a data team at a fintech. What from your banking years do you bring to Finom, and what did you have to unlearn?"

**Why ask:** it invites him to tell his own story. It also shows you see him as a finance person, not just a data leader.

### How decisions get made

> "The job description says anything that feeds high-stakes decisions needs approval. For a change to the safeguarding reconciliation, who approves it, and how long does that usually take?"

**Why ask:** it tests whether the freedom described in the job advert is real. It also shows how Finance, Compliance and the data team work together.

### Spare questions, if there is time

- "Your AI assistant answers questions from your shared definitions. How do you check its answers on finance or safeguarding numbers before anyone relies on them?" This links to his team's line that "evaluating output quality is part of delivery".
- "Now that lending is live in Germany and the Netherlands, which reconciliation is still done most by hand?"

---

## 6. How to open and close

### Opening (first 60 seconds)

Start with one fact about their business and one statement about what you do. Do not repeat your CV.

> "Finom now runs its own accounts after leaving Solaris, and you launched lending last month. Every new product adds reconciliations. I'm an accountant by training, and I build the data checks that make those reconcile every day. At Vinted, I matched Treasury's interest to the cent and moved 1,500 finance checks from after the close to every day."

### Closing

> "You'd get someone who speaks Finance's language and also writes the SQL and tests behind it. I want to own Treasury, Reconciliation and Accounting data from start to finish. I'm ready for the next step. What does it involve?"

---

## 7. Topics to review before the call

**Safeguarding reconciliation**

- **Your experience:** reconciling cash positions at Vinted.
- **What to review:** electronic money firms must keep customer money separate. They must regularly check their records against the account that holds it, usually every day. This is general practice; check the Dutch central bank's exact rules. Be ready to sketch the check:
  - the balance owed to each customer
  - the bank balance
  - differences grouped by cause, how old they are, and who owns them

**Cash flow and liquidity**

- **Your experience:** a gap.
- **What to review:** a cash position is the balance at one moment. Cash flow is the money moving between those moments. Liquidity is the money available to pay out. Be ready to sketch a model with three parts:
  - daily balance per account
  - money in and out by type
  - a forecast

**Payment settlement**

- **Your experience:** partly covered, through Stripe and carrier invoices.
- **What to review:**
  - how long card and euro bank-transfer (SEPA) payments take to arrive
  - money that is still in transit
  - why these delays cause differences that are only about timing

**Databricks and Unity Catalog**

- **Your experience:** a gap.
- **What to review:** in Databricks, "metric views" define each business measure once, and you query them with `MEASURE()`. Compare them with tools you know, such as the dbt semantic layer and Looker measures. Say plainly: "I haven't used it in production. Here's how I'd learn it."

**Regulatory reporting**

- **Your experience:** a gap.
- **What to review:**
  - EU rules on digital resilience (DORA) have applied to electronic money firms since January 2025.
  - A new EU payments law (PSD3) is coming.
  - The Dutch central bank has fined similar firms for late reporting.
- **The data angle:** you must be able to show where every reported number came from, and produce it again.

**Connecting accounting and business systems**

- **Your experience:**
  - automating SAP tasks at Keppel
  - group accounts work in LucaNet
  - loading data from many sources with Fivetran
- **What to review:** ask which accounting system Finance uses.

**A plan for finance data**

- **Your experience:** you owned the finance data plan at Tourlane.
- **Suggested order:**
  1. Reconciliations that carry regulatory or cash risk.
  2. One shared model for accounts, transactions and accounting entries.
  3. Support and checks for the month-end close.
  4. AI agents, built on data that can be trusted.

  Rank the work by how much a difference costs and how often it happens.

---

## 8. Finom and its competitors

**Summary:** Finom is growing fast, but it is still a challenger. Its closest rival, Qonto, has just become a full bank. Large accounting software groups, Cegid and Visma, now sell business accounts too. Finom also now has more products to reconcile on its own records.

**Finom today** (sources: [TechCrunch](https://techcrunch.com/2025/06/23/smb-focused-finom-closes-e115m-as-european-fintech-heats-up), [Börsen-Zeitung](https://www.boersen-zeitung.de/banken-finanzen/finom-koedert-selbstaendige-und-kmu-mit-buchhaltungsangebot), [The Paypers](https://thepaypers.com/fintech/news/finom-launches-sme-overdraft-and-credit-card-in-germany-netherlands)):

- **Customers:** more than **300,000 businesses** in autumn 2026. This is up from 125,000 in June 2025 and 200,000 in April 2026. The CEO has said reaching 1 million will take longer than the end of 2026.
- **Revenue:** it has roughly doubled each year. The amount is not published.
- **Staff:** about 600 in April 2026. The CEO plans to add AI agents rather than more people.
- **Funding:** about €300m in total. I found no new funding round in 2026.
- **New products in 2026:**
  - an interest-earning account, using money market funds (March)
  - an AI assistant (summer)
  - access through Claude and ChatGPT (October)
  - a US dollar money market fund (November)
  - **overdrafts and a credit card in Germany and the Netherlands** (November)

  The bookkeeping product is now also sold on its own.
- **Licence:** Finom is a Dutch electronic money firm. A foundation holds customer money at BNP Paribas. Finom has closed its accounts with Solaris, its former partner bank. The exact closing date is not confirmed.

**Competitors:**

| Company | Customers | Licence | Main selling point |
|---|---|---|---|
| Finom | More than 300,000 | Electronic money | Account, invoicing and AI bookkeeping in one app |
| Qonto | More than 750,000, in 8 countries | **Full bank (since November 2026)**; profitable | Closest rival; lending from 2027 |
| Cegid's Shine group (Shine, Kontist, sevDesk) | Over 400,000 direct (claimed) | Shine: payment firm; Kontist: account at Solaris | Account and bookkeeping in Germany, France, the Netherlands and Spain |
| Visma (Holded, Accountable) | Holded: almost 1 million in Spain (claimed) | Accounts through partners | Accounting software with a built-in account |
| Revolut Business | 767,000 worldwide (end of 2025) | Bank | International payments and many currencies |
| Pennylane | Not confirmed; over 55,000 use its account | Own business account | Bookkeeping recommended by accountants, mainly in France |
| Indy | 650,000–700,000 users (claimed) | Account through Swan | Free account and bookkeeping for French freelancers |
| Tide | 1.5 million worldwide | German accounts through Adyen | UK company moving into Germany |
| Lexware | Not known | Account at Solaris | Account sold only with its German bookkeeping software |

**The market has changed:** accounting software groups now sell business accounts too, so the account-plus-bookkeeping bundle is no longer rare. Finom's edge is the combination of its own licence, bookkeeping in five countries, and lending. See [competitive-analysis.md](competitive-analysis.md) for every competitor by country.

**What this means for the role (my judgement):**

- Finom now runs its own accounts, offers lending and money market funds, and has more than 300,000 customers. That means more records to keep and more reconciliations to run.
- Qonto's banking licence may push Finom to get one too. That would bring stricter reporting and a higher standard for tracing every number.
- Finom plans to grow without many more staff. So automating finance work is a priority for the business.

**How to use this:** mention one fact in your opening and one in a question. Do not lecture them about their competitors.

**A warning:** Finom scores 3.1 out of 5 on Glassdoor, from only 20 to 30 reviews. Some reviews mention weak management in the finance team and poor teamwork between departments. I could not open these reviews to check them. Ask about it gently: "How mature are Finance's own processes today, and who owns them?"

---

## 9. Tips for the interview itself

- **You have two audiences.** Give Vladimir the result first. When Aleksander asks a question, go one level deeper into the decision. Look at whoever asked the question.
- **Use this order:** the finance problem, then the technical solution, then the number. The recruiter asked for both the finance and the technical side.
- **Be ready to draw.** You should be able to sketch a reconciliation on screen in 2 minutes. Show the sources, the matching, the differences, who owns them and the status view.
- **Say "I", not "we".** Say what you decided, and what other people did.
- **Be honest about gaps.** Say plainly that you have not used Databricks or done regulatory reporting, then explain how you would learn them. Vladimir's team values honesty about quality.
- **Pause for 2 seconds before answering.** It stops you from talking too much.
- **Salary and notice period:** decide your salary range and check your notice period before the call. If they ask, state them clearly.
- **Check which resume version they have.** Your notes say the €1.5m double-counted cost line was removed on 2 December, but it is still in the current file. Only quote numbers that are on the version Finom has.
