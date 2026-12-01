# B Corp jobs

Open roles at certified B Corps, focused on Berlin and remote roles and on senior or lead analytics engineer jobs. Greenfield roles rank first.

**Read:** [report.md](report.md) for the latest scan. Roles first seen since the previous scan are marked 🆕.

## Run it

- [ ] `make jobs` to refresh roles (about 1 minute)
- [ ] `make companies` after adding companies or overrides. Add `REFRESH=1` to re-detect every job board.
- [ ] Ask Claude "check b corp jobs" to run the `b-corp-jobs` skill. It refreshes, reads the new postings and fixes missing boards.

## What each file holds

| file | holds |
|---|---|
| `data/seeds/*.csv` | B Corps found by search: Berlin, rest of Germany/Austria/Switzerland, remote-friendly tech |
| `data/bcorp_directory.csv` | optional: B Lab's full export from data.world, picked up automatically |
| `data/ats_overrides.csv` | job boards fixed by hand; these win over detection |
| `data/companies.csv` | every company with its detected job board |
| `data/jobs_latest.csv` | every open role with its classification |
| `data/snapshots/` | one copy of the roles per run day, used to mark new roles |

## How a role is classified

- **Where:** `berlin`; `remote` (no country given, or Germany, the EU, EMEA or worldwide); `remote_elsewhere` (remote in another country); `germany_other`; `elsewhere`.
- **Analytics engineer:** the title says analytics engineer, BI engineer, data modeller or analytics developer.
- **Senior or lead:** the title says senior, lead, staff, principal, head of, founding or manager.
- **Greenfield score:** how many phrases like "from scratch", "first data hire" or "build our data platform" the description holds. Treat it as a pointer and read the posting.

## Limits

- **Coverage.** The B Corp directory sits behind a bot check, so the company list comes from search results, not the full directory. Download the full list from [data.world/blab](https://data.world/blab/b-corp-impact-data) (free login) as `data/bcorp_directory.csv` to widen it.
- **Unreadable boards.** About two thirds of the companies have no board the script can read: small companies, Workday, join.com or custom pages. The report's last section lists them, Berlin ones first.
- **Certification status.** Some seeds may have lapsed. The `confidence` and `notes` columns say what was checked.
