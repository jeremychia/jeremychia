---
name: b-corp-jobs
description: Refresh and read the B Corp job scan in analysis/b-corp-jobs, which lists open roles at certified B Corps with a focus on Berlin and remote roles and senior or lead analytics engineer jobs, greenfield first. Use when asked to check B Corp jobs, update the job scan, find new analytics engineer roles, add a company to the scan, or fix a company whose job board is missing.
---

# B Corp jobs

Work in `analysis/b-corp-jobs`. Read its README for what each file holds.

## 1. Refresh

- Run `make jobs` from the folder. It fetches every job board and rewrites `report.md`.
- Run `make companies` instead when a seed list or `data/ats_overrides.csv` changed. It re-detects job boards for new companies only. Add `REFRESH=1` to re-detect all of them.
- Report the headline from the top of `report.md`, then every 🆕 row in sections 1 and 2.

## 2. Judge the roles

- Open each 🆕 analytics engineer or senior data role that is in berlin or remote, and read the description.
- Say for each one: the seniority, whether the data team is new or established, the stack named (dbt, Snowflake, BigQuery, Looker), the remote terms and the salary if posted.
- Rank greenfield first. Treat the greenfield score as a pointer, not a verdict. "Build the data platform from scratch" counts; a generic "set up the" does not.
- Flag roles titled data engineer or senior data analyst whose description is analytics engineering work.

## 3. Fix the gaps

- Take companies from section 5 of the report with a berlin presence first.
- Find the careers page, read which job board it links to, and add a row to `data/ats_overrides.csv`: `website,ats,ats_slug`. Supported boards: greenhouse, lever, lever_eu, ashby, workable, personio, recruitee, smartrecruiters, teamtailor.
- For a board that is not supported (join.com, workday, a custom page), check it by hand and list its relevant roles in the reply.
- Rerun `make companies jobs` after editing overrides.

## 4. Add companies

- Add rows to a csv in `data/seeds/` with the same header as the others.
- Never fetch bcorporation.net directly. It sits behind a bot check, so use web search results for its company pages, or the B Lab data.world export at `data/bcorp_directory.csv` if it has been downloaded.
- Confirm a company is still certified before adding it.

## Worked case

"any new AE roles at b corps?" → run `make jobs`, read the 🆕 rows, open the two new berlin or remote analytics engineer postings, and reply: "2 new: Ecosia senior analytics engineer (berlin, first dbt hire, greenfield), Too Good To Go analytics engineer (remote EU, established team)."
