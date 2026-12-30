---
name: adapt-resume
description: Fetches a job posting URL, adapts resume-base.json to match the role, and outputs a tailored JSON, HTML, and PDF inside applications/{base-name}/. Use when asked to tailor or adapt the CV or resume, or write a cover letter, for a job posting.
allowed-tools: WebFetch Read Write Bash
argument-hint: <job-posting-url>
---

Run from `~/Documents/Github/jeremychia/resume/`. `cd` there first, because every path below is relative to it.

`$ARGUMENTS` is a job posting URL. Work through these steps **in order**, completing each fully before the next. Steps marked **[BLOCKING]** require stopping to wait for user input.

---

## Step 1 — Fetch and analyse the job posting

Fetch `$ARGUMENTS` with `curl -sL` and extract the posting text. If the page needs JavaScript, use WebFetch and ask it for the full posting text verbatim. Do two layers of analysis:

### Layer A — Surface extraction
- **Company name** (slug: lowercase, hyphens)
- **Job title** (slug form)
- **Required skills and tools**
- **Preferred/bonus skills**
- **Domain context** — industry, team size, stack maturity
- **ATS platform** — infer from the posting URL domain: `greenhouse.io`/`grnh.se` → Greenhouse, `myworkday.com` → Workday, `personio.de`/`personio.com` → Personio, `jobs.smartrecruiters.com` → SmartRecruiters, `lever.co` → Lever. If the domain doesn't match a known ATS, ask the user once which ATS the company uses (or "unknown"). Record as `meta.atsPlatform`; it drives formatting in Step 8.

### Layer B — Behavioural and cognitive reading

**Signal ordering:** What's listed first in responsibilities/requirements is the top priority. Weight the resume to match.

**Repetition = fear or desire:** A theme appearing 3+ times signals a pain point (fear) or critical need (desire). Surface resume content that addresses it directly.

**Seniority signals:** Phrases like "take ownership", "champion best practices", "translating to senior leadership" signal they want an autonomous IC. Phrases like "manage stakeholders", "drive alignment", "own the roadmap" signal a manager-adjacent scope.
- Autonomous IC signal → lead with outcomes and scale, not tasks
- Manager-adjacent signal → lead with cross-functional influence and team multiplier effects

**Loss aversion:** Compliance, governance, and reliability language signals fear of failure. Frame achievements as risk reduction and reliability wins, not just speed.

**Culture signals:** Personality language ("energetic", "pioneering", "bravery to challenge") describes who the hiring manager identifies with. Mirror subtly — no copy-paste.

**Absence signals:** What the JD omits is also informative. No mentorship = they want a strong IC. No stakeholder management = collaborator, not project manager.

**ATS keywords:** Extract 10–15 distinctive phrases likely used as ATS filters (not generics like "SQL"). These must appear verbatim in the resume.

**Urgency signal:** Look for "immediately", "ASAP", short JD validity windows (≤30 days), "essential role", "critical hire", or re-post indicators. High urgency → they need time-to-value, not trajectory; frame achievements around fast onboarding and immediate delivery. Low urgency → trajectory and strategic framing are fine.

**Greenfield vs. fix/scale signal:** Detect whether the role is building from scratch or improving/scaling something existing. "Build", "establish", "define", "create" = greenfield (founder energy needed). "Improve", "scale", "maintain", "modernise" = scale phase (craftsperson needed). Greenfield → lead with "designed from scratch" bullets. Scale → lead with "inherited X, improved it to Y" bullets.

**Velocity vs. rigour orientation:** Detect whether the culture rewards moving fast or getting it right. Velocity signals: "move fast", "bias for action", "agile", "iterate", "pragmatic". Rigour signals: "meticulous", "thorough", "compliance", "controlled", "assertion checks". Same career fact, different framing.

**Internal customer:** Identify the primary consumers of the data products built in this role — data scientists, analysts, product managers, finance, executives, "the business". Align bullet outcomes to their needs: data scientists → ML-ready data; executives → decision-quality outputs; finance → auditability and controls; PMs → reliable metrics and funnels.

**Stack lock-in:** Are tools listed as hard requirements or preferences? Identify mandatory platforms (e.g., "must have Databricks", "Azure required") vs. flexible mentions ("or similar"). Stack-locked roles → mirror named tools verbatim at the front of skills. Tech-agnostic roles → foreground transferability over specific tools.

**JD authorship signal:** Who wrote this JD — a hiring manager with technical depth, or a generalist recruiter? Highly specific technical requirements (e.g. "incremental models at scale, ~1B rows daily", exact tool versions) = hiring manager, speak to the engineer. Vague, generic "data" language = recruiter filter, optimise for ATS keywords and broad framing. Mixed = address both layers.

**Data team size and maturity:** What can you infer about the data team's size and stage? Solo AE hire with no team described = very early, expect to be the only data practitioner. "Mentor junior engineers" = small team of 2–4, you set the standard. "Lead a team of N" = established function, hiring for scale. Team maturity determines what "first 90 days" looks like — solo → everything is yours to build; established → inherit and improve.

**Domain risk:** What is the cost of a data error in this role? Finance/revenue data = P&L impact, CFO visibility. Public sector = political and legal exposure. Consumer product = user experience degradation. Internal ops = slower decisions. High domain risk → every bullet should frame data accuracy and reliability as a risk-reduction outcome, not just a quality metric.

**Collaboration width:** How many distinct teams or functions does this role interface with? Count the named partners (Finance, Marketing, Product, Engineering, Data Science, etc.). Narrow (1–2 teams) → domain specialisation is valued; lead with domain expertise. Wide (4+ teams) → cross-functional translation is the differentiating skill; lead with multi-team coordination and shared metric definitions.

**Language gate:** Is there a hard language requirement beyond English? Quote the exact phrase (e.g. "Fluent German (C2 level)", "German proficiency is a plus"). Hard gate (C2, "required", "fluent") = Jeremy does not meet this; note in `alignmentSignal` if disqualifying. Soft gate ("plus", "nice to have") = acknowledge in cover letter P3 if relevant, don't flag as red.

**Interview process signal:** Does the JD describe interview stages? If so, quote them verbatim and interpret: 1–2 stages = fast/pragmatic process, lean on direct credibility signals. 3–4 stages including a case study or technical test = high bar, lead with engineering precision and concrete examples. Culture-add interview named = values alignment is explicitly evaluated; cover letter tone matters more than usual.

Summarise as a short **behavioural insights** list to carry into Step 5.

Derive the base name: `YYYY-MM-DD_company_job-title` using today's date.

---

## Step 2 — Create the output folder

```bash
mkdir -p "applications/{base name}"
```

All output files go inside this folder:
- `applications/{base name}/jd.md`
- `applications/{base name}/{base name}.json`
- `applications/{base name}/{base name}.html`
- `applications/{base name}/{base name}.pdf`
- `applications/{base name}/{base name}-cover-letter.md`

---

## Step 3 — Save the JD as markdown

Write `applications/{base name}/jd.md`:

```
# {Job Title} — {Company}

**URL:** {source URL}
**Location:** {location}
{Salary if listed}

---

## Key Responsibilities
{bullet list}

---

## Required Qualifications
{bullet list}

---

## Preferred / Bonus Skills
{bullet list}

---

## Benefits
{bullet list if present}
```

Use full verbatim text — do not summarise or paraphrase.

Append a **Layer B — Behavioural Analysis** section at the end of the file, after Benefits (or at the end if no Benefits section). Format it as:

```
## Layer B — Behavioural Analysis

**Signal ordering:** {top priority interpretation}

**Repetition = fear/desire:** {themes appearing 3+ times and what they signal}

**Seniority signals:** {phrases and what they imply about autonomy/scope}

**Loss aversion:** {compliance/reliability language and framing implication}

**Culture signals:** {personality language if present; or note absence}

**Absence signals:** {what the JD omits and what that implies}

**ATS keywords:**
- {verbatim phrase 1}
- {verbatim phrase 2}
- ...

**Urgency signal:** {urgency indicators found; implication for resume framing}

**Greenfield vs. fix/scale:** {build/establish vs. improve/scale language; which resume bullet style to lead with}

**Velocity vs. rigour:** {fast/agile vs. meticulous/compliance signals; framing implication}

**Internal customer:** {who the data products serve; how bullet outcomes should align}

**Stack lock-in:** {mandatory vs. preferred tools; verbatim mirror vs. transferability framing}

**JD authorship:** {hiring manager (technical depth, specific requirements) vs. recruiter (generic, ATS-optimised) — implication for how to pitch}

**Data team size and maturity:** {inferred team size and stage from JD signals; what "first 90 days" looks like}

**Domain risk:** {cost of a data error in this role — P&L, political, user-facing, operational; framing implication}

**Collaboration width:** {number of named partner teams; narrow = lead with domain expertise, wide = lead with cross-functional coordination}

**Language gate:** {hard language requirement verbatim, or "None stated"; alignment implication}

**Interview process signal:** {stages quoted verbatim if listed, or "Not stated in JD"; implication for credibility signals and cover letter tone}
```

---

## Step 4 — Read the base resume and profile

Read **all** of these files now. Do not proceed to Step 5 until all reads are complete.

- `resume-base.json` from the current directory
- `profile/motivations.md`
- `profile/values.md`
- `profile/narrative.md`

Use these to inform the summary rewrite and cover letter. Note the "what I'm optimising for" priorities from `motivations.md` and the green/red flags from `values.md` to judge genuine role alignment.

**Alignment flag (carry into Step 5 meta):** After reading both the JD and the profile, judge honestly whether this role matches what Jeremy is optimising for. Green = clear match. Amber = partial match with reservations. Red = genuine misalignment. Record in `meta.alignmentSignal`.

---

## Step 5 — Produce the adapted JSON

Re-read `resume-base.json` immediately before writing — do not rely on memory from Step 4.

Write `applications/{base name}/{base name}.json`.

### Do NOT change (facts lock)

`resume-base.json` is the umbrella source of truth — the fullest, most complete version of Jeremy's history. It is also what his LinkedIn profile should reflect at the same level of detail (full scope per role, biggest outcomes). Every tailored resume is a **zoomed-in slice** of that umbrella, never a divergent version of it. A recruiter comparing a tailored resume to LinkedIn should conclude "this is the detailed version of that" — never "which one is real?" Customise the story, never the facts:

- Employer names, dates (to the month), locations, degree names, certification names — must match `resume-base.json` exactly, since these are what recruiters cross-check against LinkedIn/XING
- Job titles — use the standard market title exactly as it appears in `resume-base.json`'s `header`/`experience` sections on every tailored resume. Do not invent a JD-flattering variant (e.g. don't relabel "Analytics Engineer" as "Data Engineering Manager" to chase a title in the posting) — title drift across documents reads as inflation, not tailoring. If an internal/employer-specific title differs from the market-standard one already used in the base resume, keep the base resume's market title and add the internal title in brackets only if useful, never swap it out.
- Quantified metrics (€1.6m, 90%, 75%, etc.)
- Any factual claim that would require the candidate to lie

What CAN flex per application: which projects/bullets are surfaced, their ordering, phrasing/emphasis, and which skills are foregrounded (see Adapt, below) — this is the "framing," and it's expected and safe to change.

### Adapt

**Summary:** Write it in Jeremy's own first-person voice, plain and purpose first (see the base summary). Use Layer B insights to choose the emphasis, not to turn it into a credentials list. Include, in this order:
1. Who he is and where from: accountant turned analytics engineer, from Singapore and based in Berlin, with work across APAC and Europe (the international dimension, kept in every application).
2. What he builds and for whom, tied to the JD's internal customer (e.g. finance data products people can trust and explore for themselves).
3. The working environment he does best in: clear goals and the autonomy to decide how. Keep this for roles whose JD signals autonomy; drop it for roles that signal tight process.

Max 3 sentences. Do not repeat a bullet's result in the summary. A result that already sits in the bullets reads as random in the summary. No sentence lists more than two things.

**Experience bullets:** Apply primacy bias — the first bullet of each role must directly address the JD's top-listed responsibility or biggest repeated theme. Order bullets by the JD's own signal order (e.g. Finom: Treasury partnership, then rules and domain, then reconciliation, then controls and close). Lightly rephrase (word choice, emphasis) but preserve the underlying fact. Keep at least 2 bullets per role.

**Bullet style for the current role (agreed 2026-12-02):**
- **Outcome first, method second (XYZ).** Open with the change caused, in the reader's language (trusted numbers, rules the business agreed, failures made visible), then add the method with "by ..." (e.g. "by sizing each change in the data first", "by de-duplicating it against the ledger"). Use a baseline where one exists (e.g. €133k instead of €67k) because it answers "is that a lot?".
- **Abstract enough for impact, with one anchor.** Each bullet states the larger outcome and carries one proof point. Without an anchor the line is an unverifiable claim.
- **Round, do not over-specify, when writing the base resume.** When adapting, keep the base's figures as they are. Use 1.5m, about €1.5m, 1,500+, "most", not 1,528,366, €1.45m, 1,514, "14 of 16". Keep small counts exact when they are easy to check (5 exports, 3 checks). Do not list a count the source cannot back up (the 16 rules did not tie out to the evidence table).
- **Drop detail that is not worth highlighting** (e.g. "all 29 nights"). Prefer a timespan or a comparison over a raw row count ("missing since June").
- **One line per bullet.** If a bullet wraps by a few words, cut words, not meaning. Verify with the rendered PDF text.
- **Frame honestly.** The rules work is analytics and finance bridging (turning accounting and tax judgment into data rules that Accounting, Tax, Treasury, FP&A and Finance Control agree). Do not call it analytics-and-backend collaboration; use a separate source-fix bullet for that.
- **Do not claim an open finding as a win.** If Tax or another owner has not confirmed it (e.g. the UK-fees-billed-with-French-VAT finding), leave it out or word it as "found".
- **Check every claim against the brag repo** before it goes in, including method clauses ("sizing each change first" is true for some rules, not all).

Apply the **peak-end rule**: the last bullet of the most recent role must also be strong — a quantified result, not a process description.

Apply **fluency**: short declarative sentences over long compound ones. Lead metrics first within a sentence ("90% reduction" before the explanation).

**Skills:** Reorder categories so most relevant appear first. Move ATS keyword matches to the front of each `items` array.

**Volunteering:** Only include volunteering experience if it directly reinforces a skill or theme the JD explicitly calls for. Omit it entirely for technical or business roles where it adds no signal.

**Business impact framing:** For business, analytics, or data roles, frame every achievement as a business outcome — revenue, cost, retention, decision-quality — not technical process. Lead the metric, follow with the mechanism. Avoid tool-centric bullets that describe what was built without stating what changed for the business.

**pillHighlights:** Replace with the 10–15 ATS phrases from Layer B.

**Tagline:** Derive `header.tagline` strictly from Jeremy's actual job titles and areas of work as evidenced in `resume-base.json` — don't invent seniority claims or specialisations not already demonstrated in the experience section. This is framing (emphasis), not a new fact — never let it imply a different job title than the market-standard one used in `resume-base.json`'s experience entries. If the role's focus differs meaningfully from the base tagline ("Senior Analytics Engineer - Finance and Data"), propose an adapted tagline and confirm with the user before it goes into the JSON. No confirmation needed if unchanged.

**meta:** Set `"version"` to base name, `"lastUpdated"` to today. Add `"targetRole"`, `"targetCompany"`, `"jobLocation"` (the role's location as listed in the JD — used for geographical analysis across applications), `"sourceUrl"`, `"atsPlatform"` (from Step 1), `"alignmentSignal"` (from Step 4), `"behaviouralInsights"` array (all Layer B findings including urgency, greenfield/fix-scale, velocity/rigour, internal customer, stack lock-in, and language gate), and `"adaptationNotes"`.

---

## Step 5b — Self-critique pass (MANDATORY before proceeding)

After writing the JSON, review every line of the summary and all bullets against this checklist. Fix any failures before moving to Step 6.

**Summary checklist — fail any of these and rewrite:**
- [ ] First person, in Jeremy's own voice (updated 2026-11-30 and 2026-12-02; this replaces the old no-pronoun rule)
- [ ] Includes the international dimension (Singapore, Berlin, APAC and Europe)
- [ ] Includes the autonomy line when the JD signals autonomy
- [ ] Does not repeat a result already in the bullets
- [ ] No sentence lists more than two things with commas
- [ ] Does not open with "Experienced", "Seasoned", "Results-driven", or any other throat-clearing adjective

**Bullet checklist — fail any of these and rewrite the offending bullet:**
- [ ] No bullet opens with a gerund clause ("Leveraging...", "Working with...", "Collaborating...")
- [ ] No bullet contains "demonstrating ability to", "showcasing expertise in", "with a track record of", "leveraging", "utilizing"
- [ ] No bullet stacks more than one unrelated achievement — split it if so
- [ ] No bullet ends with a gerund tail ("...delivering X while maintaining Y" → two sentences)
- [ ] No bullet exceeds 2 lines, and current-role bullets fit on one — if it does, it is trying to do too much; split or trim
- [ ] Every bullet in the most recent role leads with the impact, not the method
- [ ] The first bullet of each role directly addresses the JD's top responsibility

**After fixing:** Re-read the summary aloud. If any sentence takes more than one breath, shorten it. Re-read the first 3 bullets of the most recent role. If any sounds like a LinkedIn post or a ChatGPT response, rewrite it to sound like a person.

---

## Step 6 — Probe for gaps [BLOCKING]

**Complete Step 5b before starting this step.**

**Skill-addition gate (non-negotiable):** Never add a skill, tool, technology, framework, methodology, or JD keyword to the JSON — anywhere: summary, tagline, bullets, skills section, or `pillHighlights` — unless the user has said **yes** to that **exact** item in this conversation, with when/where and what-for evidence collected below. A gap existing doesn't grant permission to close it. If unsure whether the user has genuine experience with something, ask — never infer "likely has" or "adjacent skill" as grounds to add it.

Identify JD requirements or themes weakly covered or absent from the base resume. For each genuine gap, ask **one question at a time**, terse, yes/no first:

> "The JD emphasises Unity Catalog governance. Have you worked with any data catalog or governance tooling? (yes/no)"

Limit to 3–5 gaps total. **Stop and wait for the user to respond to each before asking the next.**

For each gap the user answers **yes** to:
1. Ask **when/where** — which role, employer, and approximate timeframe (or project) they used it.
2. Ask **what for** — what they did with it (task, deliverable, outcome); ask for metrics only if they volunteer them, never invent numbers.
3. Only after both answers, add it to the JSON: the skills section **and** a matching bullet (or amend an existing one) under the relevant role, using only what the user said — no embellishment of scope or seniority.

For each gap the user answers **no**, skips, or cannot give a concrete role/use case for: do not add it. Leave it as a gap and note it can be mentioned in the cover letter instead (P3, conditional).

If the user says "no gaps" or "continue" upfront, skip straight to the gaps file.

**After the user responds (or skips):** Write `applications/{base name}/{base name}-gaps.md` documenting the gaps identified, regardless of whether the user had answers:

```markdown
# Gaps — {Job Title} @ {Company}

**Role:** {base name}
**Date:** {today}

## Gaps identified

| Gap | JD requirement (verbatim or paraphrased) | User's answer / closest experience | Status |
|-----|------------------------------------------|-------------------------------------|--------|
| {gap name} | {what JD asked for} | {user's response, or "Not covered"} | Covered / Partial / Open |

## Open gaps carried forward

{Bullet list of gaps marked Open — these are genuine resume weaknesses for this role that could not be bridged by additional context. Carry these into the cover letter P3 if applicable.}
```

If there are no gaps (JD fully covered), write the file with a single line: `No material gaps identified.`

This file is used by `/review-applications` and the cover letter step to track systemic weaknesses across applications.

**Skills-to-learn tracking (MANDATORY):** After writing the gaps file, for any gap marked **Open** that involves a specific named tool or framework, update `profile/skills-to-learn.md`:
- If the skill is already listed, increment the "Times seen" count.
- If it's new, add a row with the skill name, why it's a gap, today's date, and count = 1.
- If the file doesn't exist, create it using the format in the existing file.

---

## Step 7 — Check length BEFORE rendering

```bash
python3 .claude/tools/check_resume_length.py \
  "applications/{base name}/{base name}.json" --verbose
```

The checker uses pixel-accurate Georgia 9pt character widths — not a flat chars/line estimate. Each bullet's cost is `ceil(pixel_width / 731px)` physical lines. Orphans (last line < 40% full) cost +0.3 LU.

| Result | Action |
|--------|--------|
| **SPARSE** (< 63 LU) | Page underfilled — restore trimmed bullets or expand existing ones. |
| **TARGET** (63–73 LU) | Optimal fill — render directly. |
| **GREEN** (< 74 LU) | Safe to render PDF directly. |
| **AMBER** (74–81 LU) | Render HTML first, verify page count, then PDF. Trim until GREEN. |
| **RED** (> 81 LU) | Aggressive trim required before any render. |

**Trimming / expanding strategy:**
- Target 63–73 LU. The checker reports pixel widths — use those, not char counts.
- A bullet fits on one line if its pixel width < 731px. If it wraps, it costs 2 LU; if the second line is < 40% full, it's an orphan (+0.3 LU).
- **Orphan fix:** shorten until the bullet fits on one line (pixel width < 731px), or extend until the second line is at least 40% full (pixel width > 731 × 1.4 = 1024px).
- If SPARSE: expand short bullets by adding context, or restore trimmed bullets from the base resume.
- If over 74 LU: trim least-relevant roles first. Prefer Vinted and Tourlane; trim Keppel/LucaNet/Community first.
- Re-run after each change. Only render once GREEN or TARGET.

**After any trim or expand, re-run the Step 5b bullet checklist** on any bullet you changed — trimming can introduce orphan clauses or strip the metric.

**ATS keyword verification (run after reaching GREEN/TARGET):**

After the length check passes, verify that the ATS keywords from Layer B actually appear in the visible resume text (summary + bullets + skills). Run:

```bash
python3 -c "
import json, sys
data = json.load(open('applications/{base name}/{base name}.json'))
keywords = data.get('meta', {}).get('pillHighlights', [])
text = ' '.join([data.get('summary','')] +
  [b for job in data.get('experience',[]) for b in job.get('bullets',[])] +
  [b for edu in data.get('education',[]) for b in edu.get('bullets',[])] +
  [i for cat in data.get('skills',{}).get('technical',[]) for i in cat.get('items',[])])
missing = [k for k in keywords if k.lower() not in text.lower()]
if missing:
    print('MISSING keywords (not in visible text):')
    for k in missing: print(f'  - {k}')
else:
    print('All ATS keywords present in visible text.')
"
```

For any missing keyword: either weave it into a bullet or the summary, or remove it from `pillHighlights` if it genuinely cannot be covered without fabricating.

---

## Step 8 — Render HTML and PDF

**ATS platform formatting check** (use `meta.atsPlatform` from Step 1):
- **Greenhouse, SmartRecruiters, Lever:** no known parsing quirks — standard PDF render is fine.
- **Workday:** Workday's parser struggles with dense multi-column layouts and tables. Confirm the rendered HTML keeps skills as a flat label/value list (already the template default) and avoids introducing new nested tables for this application.
- **Personio:** no known quirks — standard PDF render.
- **Unknown / anything not listed above:** search the web for "{ATS name} resume parser formatting tips" before rendering; apply anything material you find (e.g. avoid text boxes, avoid headers/footers for critical info). Note what you found and applied in the tailoring report.

```bash
python3 .claude/tools/render_resume.py \
  "applications/{base name}/{base name}.json" \
  "applications/{base name}/{base name}.html"
```

- **GREEN**: render with PDF (default). The renderer will report page count — if > 1 page, trim and re-render.
- **AMBER**: add `--no-pdf` first, check HTML in browser, then re-run without `--no-pdf`. Verify page count in output.

If PDF generation fails, tell the user to open the HTML in Chrome → File → Print → Save as PDF.

---

## Step 9 — Pre-send checklist

Before generating the cover letter, run this checklist and report any failures:

1. **Page count:** PDF renders as exactly 1 page. (Check pdfinfo output from Step 8, or open in Preview.)
2. **ATS keywords:** All `pillHighlights` keywords appear in visible resume text. (Verified in Step 7.)
3. **Company/role match:** The company name and job title in the JSON `meta` match the JD.
4. **First person:** Summary is in Jeremy's own first-person voice (Step 5 summary checklist).
5. **Metrics preserved:** All quantified figures from base resume (€1.6m, 90%, 75%, 88%→97%) that were included are unchanged.
6. **Facts lock:** Employer names, dates (to the month), locations, and job titles in the adapted JSON match `resume-base.json` exactly — no title, employer, or date drift introduced while tailoring.

Report: `✓ Pre-send checklist: N/6 passed` — list any failures with a one-line fix. Do not proceed to Step 10 until all 6 pass.

---

## Step 10 — Generate the cover letter

Write `applications/{base name}/{base name}-cover-letter.md`.

**For teaching / academic roles:** write as a **motivation statement**, not a cover letter. The structure is personal and reflective — why I teach, why this institution, what I would do with this course — not a credentials parade. The CV carries the credentials.

**For industry roles:** write as a cover letter. 4 paragraphs, max 350 words.

---

### Motivation statement structure (teaching roles)

**Opening:** Address a specific person by name if known (e.g. "Dear Dr. [Name],"). Open with a personal statement of intent — what drives Jeremy at the level of values, not skills. The "I strive to live intentionally" register. Not "I am writing to apply for...".

**P1 — Why I teach:** The personal motivation, grounded in a specific moment or realisation. The transformation Jeremy cares about: from "I do not know how to approach this" to "I know how to approach this." Long-term student connection as part of what makes teaching meaningful.

**P2 — Why this institution:** A genuine critique or observation about education in general, then why this institution's approach is designed against that failure. Use the institution's own language and frameworks correctly. Be specific about the pedagogy — class size, format, tutorials, mission — not generic praise.

**P3 — What I would do with this course:** Concrete course vision. Use project examples anchored in decisions students are already living with. Break out parallel projects as bullet lists when there are multiple examples. Connect project outputs to practical outcomes — portfolio, public communication, building a voice — and link to the institution's stated competencies where relevant.

**P4 — Closing:** Dual fluency or distinctive positioning (e.g. accountant-turned-practitioner). Acknowledge any genuine gaps honestly, one sentence, no apology. Right to work and availability. Location and date in the sign-off.

---

### Cover letter structure (industry roles)

**P1 — Why this company:** Something specific — a product decision, growth signal, technical choice, or mission element that connects with Jeremy's values. Not "I am writing to apply for...". Tone: curious, direct, grounded. If a `recruiter-prep.md` exists in the application folder, pull the **Suggested opening hook** from Section 4 of that document and adapt it here — that research is already done. Otherwise derive the hook from the JD and Layer B analysis.

**P2 — Why you fit:** 2–3 concrete capability matches, leading with the most relevant quantified achievement. Connect directly to the JD's top-listed responsibilities and Layer B repeated themes. Not a resume recap — a tight argument for fit.

**P3 — Gaps (conditional):** Include only if genuine gaps from Step 6. One honest, forward-looking sentence per gap: what it is, closest relevant experience, how it's being addressed. No apology. Frame as context.

**P4 — Alignment and intent:** From `motivations.md` and `values.md`. State what Jeremy is optimising for (1–2 sentences) and why this role fits those criteria specifically. End with one direct sentence of readiness.

---

### Cover letter self-critique (run before saving)

After drafting, check every sentence against these rules. Fix before writing the file.

- [ ] P1 does not open with "I am writing to apply" or "I was excited to see"
- [ ] No sentence contains "passionate about", "excited to", "thrilled to", "look forward to hearing from you"
- [ ] No paragraph exceeds 4 sentences
- [ ] P2 leads with a quantified achievement, not a capability claim
- [ ] P3 is omitted if there are no genuine gaps from Step 6
- [ ] Total word count ≤ 350 (industry) — count and trim if over
- [ ] Closing is `Best regards,\nJeremy Chia\n{City}, {Month} {Year}` — nothing after it

---

**Tone rules (both types):** European directness — confident without enthusiasm marketing. No "excited to", "passionate about", "thrilled to", "look forward to hearing from you". First person throughout. Dashes freely used. Close: `Best regards,\nJeremy Chia\n{City}, {Month} {Year}`

---

## Step 11 — Report

Tell the user:
- Output folder: `applications/{base name}/`
- Which files were created (JSON, HTML, PDF, cover letter)
- Short bullet list of key adaptations (from `adaptationNotes`)
- One sentence on main alignment and one on main gap (if any)
- The `alignmentSignal` verdict from Step 4 — if Amber or Red, name the specific tension

---

## Step 12 — Iterative learning (MANDATORY after every run)

After the conversation ends or the user gives feedback on the output, review the full session for improvements. Update this SKILL.md and related tooling immediately — do not defer. These updates compound across future runs.

**What to capture:**

**Orphan and length lessons:** If you spent multiple iterations fixing orphans, note the pattern. The goal is that future runs reach GREEN with no orphans faster. Examples:
- If many bullets in the adapted JSON land in the 731–1024px orphan zone, the base resume bullets likely need adjustment. Fix `resume-base.json` so adapted versions start cleaner.
- If the same kind of bullet (short role, long extension) keeps causing trouble, add a note in Step 7 about that class of bullet.

**Structural improvements to the render/check tooling:** If the checker missed a section (e.g. talks, publications), update `check_resume_length.py` to model it. If the renderer had a layout that wasted space (e.g. single-column skills), update `render_resume.py`. Document the change here in the notes below.

**Process gaps:** If a step was ambiguous, added friction, or produced a suboptimal result, refine the step instructions. Be specific — don't just say "improve Step 7", rewrite the relevant sentence.

**Permanent learnings (append below):**

### Known layout constants (updated 2026-06-20)

- **Skills section:** Renderer uses two-column CSS grid — pairs of tech categories share one line. Checker models this as `ceil(len(tech) / 2)` LU. With 5 tech categories: 3 LU (not 5). Certs and languages still get their own lines.
- **Talks section:** Checker now models talks: 2.0 LU heading + 1.0 LU per talk row.
- **Base resume orphans:** All base resume bullets were adjusted 2026-06-20 to avoid the 731–1024px orphan zone. Future adapted versions should start with fewer orphans as a result.

### Education bullet standard (from 2026-06-20 session)

Education bullets should follow the same density standard as the best experience bullets: single lines landing in the **680–720px** range. The default education bullets (short factual statements like "Dean's List (AY 2016/2017)." at 152px, or "Ranked 7th globally..." at 433px) are severely under-utilising their lines.

**Fix pattern:** Merge related facts onto one line using a semicolon. Three thin bullets → two dense ones:
- Combine ranking + scholarship (or ranking + distinction) onto one line
- Combine Dean's List + two scholarship names onto one line
- Keep the thesis award as its own line, extended to ~700px with context about scope or finding

This reduces education LU from 5.3 → 4.3 per institution and produces lines that match the visual density of the experience section. Apply these merged bullets in `resume-base.json` as the permanent baseline; adapted versions inherit them without further adjustment.

### Orphan-fixing strategy (from 2026-06-20 session)

Current-role bullets keep to one line (bullet style, Step 4); this applies to older roles and education. Fixing orphans through small wording changes is iterative and slow. The root fix is in the base resume: bullets should be written to land either cleanly under 731px (one line) or richly over 1024px (two full lines). The 731–1024px zone is a trap — avoid it at source. When adapting, if a bullet lands in the orphan zone after rephrasing, either:
1. Trim to <731px first (often just a few words), or
2. Extend to >1024px (add context or a secondary outcome). Do not try to hit 1024px exactly — the pixel model is approximate and you will oscillate. Aim for 1040px+ to give headroom.

### Checker vs. renderer gap (from 2026-06-20 session)

The checker consistently shows ~4–5 LU more available than the renderer actually has. Root cause: the checker does not model `margin-bottom:4px` on job divs, `ul margin:2px`, `margin:1px 0 2px` on title rows. These add up to ~80px of unmodeled padding.

**Rule of thumb:** When checker shows 63–69 LU GREEN, the page is functionally full. Do not force more bullets — the visible gap is structural bottom margin, not fillable content space. Only pursue further additions if the checker shows < 63 LU (SPARSE).

### Duplicate bullet risk during iteration (from 2026-06-20 session)

When rewriting orphan bullets across multiple iterations, it's easy to end up with two bullets expressing the same fact under different phrasing. **After each iteration that adds or rewrites a bullet, scan all bullets in the same role for semantic duplicates.** The adapted JSON for just-dice had exactly this error (two Keppel bullets both describing cross-functional reporting across 300 entities) — caught and fixed post-session.

### Current role and public repo (from 2026-11-30 session)

- `resume-base.json` can be out of date. Before Step 5, confirm the latest role's end date with the user. Newer work evidence lives in the separate `brag` repo, cloned next to this repo.
- This repo is public. Evidence from private sources must not carry confidential detail into any file here: no internal ticket ids, incidents, tax or accounting errors, or partner figures.
- The length checker can report GREEN while the PDF runs to 2 pages (seen at 65–67 LU with two entries for one employer). Trust the renderer's page count.

### Bullet and summary wording (from 2026-12-02 session, Finom)

- Bullets lead with the outcome, then the method. See "Bullet style for the current role" in Step 5. An honest impact review of the bullets helped: the interest accrual (double credit of €133k instead of €67k), the UK payments gap and the €1.5m carrier cost have real baselines. The VAT change is small in euros (1,333 of 156,834 transactions, €1.31 of VAT), so frame it as correctness and compliance, not money. Rule adoption shows influence, not impact, so pair it with a method.
- Pasted Google XYZ guidance (Laszlo Bock, 2014): "Accomplished X as measured by Y by doing Z", with a baseline. Use it as a tool, not a template. It pulls against the preference for rounded figures, so round the Y.
- A bullet that wraps by one or two words costs a page. After every wording change, run the renderer and read the PDF page count and text (`pdfinfo`, `pdftotext -layout`) instead of trusting the checker.
- The summary keeps the international dimension and the autonomy line, and does not repeat a bullet result.

### People-manager roles and PDF rendering (from 2026-12-18 session, Vinted DSA manager)

- For a manager role, keep one people bullet framed as capability ("Grew team capability by coaching…"), after the system-level wins. Never lead with small delegation counts (tickets handed over, PRs reviewed). Keep community roles that show managing people (Soap Cycling interns, ReDI teaching) and drop talks and publications to make room.
- Open each bullet with a positive, abstract outcome an outside reader understands: "Shaped the architecture…", "Partnered with accounting, tax, treasury…", "Made finance controls traceable…". Replace internal names (Vinted Pay → "the company's e-money institution", iSAF → "a national VAT filing"). Put the number and the method after the outcome.
- Name the kind of skill each bullet proves: an exchange-rate design is an architecture decision; rules adopted by finance functions are business partnering.
- Never overstate. Check every verb against the brag notes: "proposed" or "shaped" where others decided, "posted themes that became rules" where a teammate wrote the rules. Credit the cause that the evidence shows, not a nearby fact.
- Never claim direct reports or ownership of a regulatory filing. Claim checks and lineage on filing data only.
- Chrome may be missing. The renderer now falls back to Playwright's cached `chrome-headless-shell`. `pdfinfo` and `pypdf` may be missing too: read the PDF with the Read tool to check the page count and line wraps.
