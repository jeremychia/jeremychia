"""Fetch open roles from each B Corp's public job board, classify them, and write the report."""
import csv
import datetime as dt
import html
import re
import threading
import time
import xml.etree.ElementTree as ElementTree
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
SNAPSHOTS = DATA / "snapshots"
COMPANIES = DATA / "companies.csv"
REPORT = ROOT / "report.md"
HEADERS = {"User-Agent": "Mozilla/5.0 (job-search script; personal use)"}
TIMEOUT = 20
TODAY = dt.date.today().isoformat()

BERLIN = re.compile(r"\bberlin\b", re.I)
REMOTE = re.compile(r"\b(remote|anywhere|home[- ]?office|work from home|distributed|fully flexible)\b", re.I)
REACHABLE_FROM_BERLIN = re.compile(r"\b(germany|deutschland|europe|european|emea|eu|dach|worldwide|global|anywhere|cet|cest)\b", re.I)
WORKPLACE_WORDS = re.compile(r"\b(remote|hybrid|on-?site|in office|flexible|full[- ]time|part[- ]time)\b", re.I)
GERMANY = re.compile(r"\b(germany|deutschland|hamburg|munich|münchen|cologne|köln|frankfurt|stuttgart|düsseldorf|leipzig|dresden|hannover|freiburg|nuremberg|nürnberg|bonn)\b", re.I)

ANALYTICS_ENGINEER = re.compile(r"analytics engineer|analytics engineering|\bbi engineer|business intelligence engineer|data modell?er|analytics developer", re.I)
DATA_ROLE = re.compile(r"\bdata\b|analytics|(data|product|business|bi|marketing|growth|pricing|commercial|insights?|revenue|people science) analyst|business intelligence|\bbi\b|machine learning|\bml\b", re.I)
SENIOR_OR_LEAD = re.compile(r"\b(senior|sr\.?|lead|staff|principal|head of|founding|manager)\b", re.I)
JUNIOR = re.compile(r"\b(junior|jr\.?|intern|internship|werkstudent|working student|praktikum|trainee|graduate)\b", re.I)

# Phrases in a job description that suggest the data function is new or being rebuilt.
GREENFIELD_PHRASES = [
    "greenfield", "from scratch", "from the ground up", "ground-up", "first data", "first analytics",
    "founding", "0 to 1", "zero to one", "0-to-1", "build out our data", "build our data", "set up our data",
    "establish our data", "lay the foundation", "foundational", "early stage of our data", "new data team",
    "build the data platform", "shape our data", "first hire", "first dedicated", "modern data stack",
    "define our data", "data strategy from", "build a data", "build the analytics", "set up the",
]


def get(url):
    for wait in (5, 15, 30, None):  # workable rate-limits parallel calls with 429
        response = requests.get(url, headers=HEADERS, timeout=TIMEOUT)
        if response.status_code != 429 or wait is None:
            response.raise_for_status()
            return response
        time.sleep(wait)


def get_json(url):
    return get(url).json()


def strip_html(text):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html.unescape(text or ""))).strip()


def fetch_greenhouse(slug):
    payload = get_json(f"https://boards-api.greenhouse.io/v1/boards/{slug}/jobs?content=true")
    for job in payload.get("jobs", []):
        offices = ", ".join(office.get("name", "") for office in job.get("offices", []))
        yield {
            "title": job["title"], "location": " | ".join(filter(None, [job.get("location", {}).get("name", ""), offices])),
            "url": job["absolute_url"], "department": ", ".join(d["name"] for d in job.get("departments", [])),
            "posted": (job.get("updated_at") or "")[:10], "description": strip_html(job.get("content")),
        }


def fetch_lever(slug):
    for host in ("api.lever.co", "api.eu.lever.co"):
        try:
            payload = get_json(f"https://{host}/v0/postings/{slug}?mode=json")
        except requests.RequestException:
            continue
        if isinstance(payload, list) and payload:
            for job in payload:
                categories = job.get("categories", {})
                locations = categories.get("allLocations") or [categories.get("location", "")]
                yield {
                    "title": job["text"], "location": " | ".join(filter(None, locations + [job.get("workplaceType", "")])),
                    "url": job["hostedUrl"], "department": categories.get("team", ""),
                    "posted": dt.date.fromtimestamp(job.get("createdAt", 0) / 1000).isoformat(),
                    "description": strip_html(job.get("descriptionPlain") or job.get("description")) + " " + " ".join(strip_html(item.get("content")) for item in job.get("lists", [])),
                }
            return


def fetch_ashby(slug):
    payload = get_json(f"https://api.ashbyhq.com/posting-api/job-board/{slug}")
    for job in payload.get("jobs", []):
        secondary = [location.get("location", "") for location in job.get("secondaryLocations", [])]
        workplace = (job.get("workplaceType") or "").lower()  # isRemote is also true for hybrid roles, so it is not used
        yield {
            "title": job["title"], "location": " | ".join(filter(None, [job.get("location", "")] + secondary + [workplace])),
            "url": job["jobUrl"], "department": job.get("department", ""),
            "posted": (job.get("publishedAt") or "")[:10], "description": strip_html(job.get("descriptionHtml")),
        }


WORKABLE_LOCK = threading.Lock()


def fetch_workable(slug):
    with WORKABLE_LOCK:  # workable blocks the caller's ip after a burst, so its boards go one at a time
        time.sleep(3)
        payload = get_json(f"https://apply.workable.com/api/v1/widget/accounts/{slug}?details=true")
    for job in payload.get("jobs", []):
        places = [", ".join(filter(None, [place.get("city"), place.get("country")])) for place in job.get("locations", [])]
        yield {
            "title": job["title"], "location": " | ".join(filter(None, places + ["remote" if job.get("telecommuting") else ""])),
            "url": job.get("url") or job.get("shortlink", ""), "department": job.get("department", ""),
            "posted": (job.get("published_on") or "")[:10], "description": strip_html(job.get("description")),
        }


def fetch_personio(slug):
    for tld in ("de", "com"):
        try:
            response = requests.get(f"https://{slug}.jobs.personio.{tld}/xml?language=en", headers=HEADERS, timeout=TIMEOUT)
            response.raise_for_status()
            root = ElementTree.fromstring(response.content)
        except (requests.RequestException, ElementTree.ParseError):
            continue
        for position in root.iter("position"):
            offices = [position.findtext("office", "")] + [office.text or "" for office in position.iter("additionalOffice")]
            description = " ".join(strip_html(node.findtext("value", "")) for node in position.iter("jobDescription"))
            yield {
                "title": position.findtext("name", ""), "location": " | ".join(filter(None, offices)),
                "url": f"https://{slug}.jobs.personio.{tld}/job/{position.findtext('id', '')}",
                "department": position.findtext("department", ""), "posted": (position.findtext("createdAt") or "")[:10],
                "description": description,
            }
        return


def fetch_recruitee(slug):
    payload = get_json(f"https://{slug}.recruitee.com/api/offers/")
    for job in payload.get("offers", []):
        yield {
            "title": job["title"], "location": " | ".join(filter(None, [job.get("location", ""), "remote" if job.get("remote") else ""])),
            "url": job.get("careers_url", ""), "department": job.get("department") or "",
            "posted": (job.get("published_at") or "")[:10], "description": strip_html(job.get("description")) + " " + strip_html(job.get("requirements")),
        }


def fetch_smartrecruiters(slug):
    payload = get_json(f"https://api.smartrecruiters.com/v1/companies/{slug}/postings?limit=100")
    for job in payload.get("content", []):
        location = job.get("location", {})
        place = ", ".join(filter(None, [location.get("city"), location.get("country")]))
        yield {
            "title": job["name"], "location": " | ".join(filter(None, [place, "remote" if location.get("remote") else ""])),
            "url": f"https://jobs.smartrecruiters.com/{slug}/{job['id']}", "department": (job.get("department") or {}).get("label", ""),
            "posted": (job.get("releasedDate") or "")[:10], "description": "",  # descriptions need one call per posting
        }


def fetch_teamtailor(slug):
    host = slug if "." in slug else f"{slug}.teamtailor.com"  # some companies serve teamtailor on their own domain
    response = get(f"https://{host}/jobs.rss")
    root = ElementTree.fromstring(response.content)
    for item in root.iter("item"):
        locations = [node.text or "" for node in item.iter() if node.tag.endswith("city") or node.tag.endswith("name")]
        remote = [node.text or "" for node in item.iter() if node.tag.endswith("remoteStatus")]
        yield {
            "title": item.findtext("title", ""), "location": " | ".join(filter(None, locations + remote)),
            "url": item.findtext("link", ""), "department": item.findtext("department", "") or "",
            "posted": item.findtext("pubDate", "")[:16], "description": strip_html(item.findtext("description", "")),
        }


FETCHERS = {
    "greenhouse": fetch_greenhouse, "lever": fetch_lever, "lever_eu": fetch_lever, "ashby": fetch_ashby,
    "workable": fetch_workable, "personio": fetch_personio, "recruitee": fetch_recruitee,
    "smartrecruiters": fetch_smartrecruiters, "teamtailor": fetch_teamtailor,
}


def location_bucket(location, description):
    if BERLIN.search(location):
        return "berlin"
    if REMOTE.search(location):
        places = re.sub(r"[\s|,()/-]+", " ", WORKPLACE_WORDS.sub(" ", REMOTE.sub(" ", location))).strip()
        return "remote" if not places or REACHABLE_FROM_BERLIN.search(location) else "remote_elsewhere"
    if GERMANY.search(location):
        return "germany_other"
    if not location and REMOTE.search(description[:600]):
        return "remote"
    return "elsewhere"


def greenfield_hits(description):
    text = description.lower()
    return [phrase for phrase in GREENFIELD_PHRASES if phrase in text]


def classify(company, job):
    title = job["title"]
    hits = greenfield_hits(job["description"])
    is_analytics_engineer = bool(ANALYTICS_ENGINEER.search(title))
    is_data = is_analytics_engineer or bool(DATA_ROLE.search(title))
    return {
        "company": company["name"], "website": company["website"], "hq_city": company.get("hq_city", ""),
        "hq_country": company.get("hq_country", ""), "berlin_presence": company.get("berlin_presence", ""),
        "title": title, "location": job["location"], "location_bucket": location_bucket(job["location"], job["description"]),
        "is_data_role": is_data, "is_analytics_engineer": is_analytics_engineer,
        "is_senior_or_lead": bool(SENIOR_OR_LEAD.search(title)) and not JUNIOR.search(title),
        "greenfield_score": len(hits), "greenfield_phrases": "; ".join(hits),
        "department": job["department"], "posted": job["posted"], "url": job["url"], "ats": company["ats"],
        "board_url": careers_link(company), "first_seen": TODAY,
    }


def fetch_company(company):
    fetcher = FETCHERS.get(company["ats"])
    if fetcher is None:
        return company, [], f"no fetcher for {company['ats']}"
    try:
        return company, [classify(company, job) for job in fetcher(company["ats_slug"])], ""
    except Exception as error:  # one broken board must not stop the run
        return company, [], f"{type(error).__name__}: {error}"[:160]


def read_csv(path):
    with open(path, newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def write_csv(path, rows):
    if not rows:
        return
    with open(path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def carry_first_seen(jobs):
    """Keep the date a role was first seen, so the report can mark what is new since the last run."""
    snapshots = sorted(SNAPSHOTS.glob("jobs_*.csv"))
    previous = [path for path in snapshots if path.stem != f"jobs_{TODAY}"]
    if not previous:
        return set()
    earlier = {row["url"]: row.get("first_seen", "") for row in read_csv(previous[-1])}
    for job in jobs:
        if job["url"] in earlier and earlier[job["url"]]:
            job["first_seen"] = earlier[job["url"]]
    return {job["url"] for job in jobs if job["url"] not in earlier}


BOARD_URLS = {
    "greenhouse": "https://job-boards.greenhouse.io/{slug}", "lever": "https://jobs.lever.co/{slug}",
    "lever_eu": "https://jobs.eu.lever.co/{slug}", "ashby": "https://jobs.ashbyhq.com/{slug}",
    "workable": "https://apply.workable.com/{slug}", "personio": "https://{slug}.jobs.personio.de",
    "recruitee": "https://{slug}.recruitee.com", "smartrecruiters": "https://jobs.smartrecruiters.com/{slug}",
    "teamtailor": "https://{slug}.teamtailor.com",
}


def careers_link(company):
    """The public jobs page: the detected board, else the researched careers url, else the homepage."""
    ats, slug = company.get("ats", ""), company.get("ats_slug", "")
    if ats in BOARD_URLS and slug:
        return f"https://{slug}" if "." in slug and ats == "teamtailor" else BOARD_URLS[ats].format(slug=slug)
    researched = re.match(r"(https?://)?([a-z0-9-]+\.)+[a-z]{2,}(/\S*)?", (company.get("careers_url") or "").strip(), re.I)
    if researched:
        url = researched.group(0)
        return url if url.startswith("http") else f"https://{url}"
    return f"https://{company['website']}"


def cell(text):
    return (text or "").replace("|", "/").strip()


def markdown_link(text, url):
    return f"[{cell(text)}]({url})"


def build_report(companies, jobs, errors, new_urls):
    focus = {"berlin", "remote"}
    by_company = {}
    for job in jobs:
        by_company.setdefault(job["company"], []).append(job)

    def place_summary(company_jobs):
        counts = {}
        for job in company_jobs:
            counts[job["location_bucket"]] = counts.get(job["location_bucket"], 0) + 1
        return ", ".join(f"{bucket} {count}" for bucket, count in sorted(counts.items(), key=lambda kv: -kv[1]))

    def new_mark(job):
        return "🆕 " if job["url"] in new_urls else ""

    lines = [f"# b corp jobs — {TODAY}", ""]
    tracked = [company for company in companies if company["ats"] in FETCHERS]
    analytics_engineer_roles = sorted(
        (job for job in jobs if job["is_analytics_engineer"]),
        key=lambda job: (job["location_bucket"] not in focus, not job["is_senior_or_lead"], -job["greenfield_score"], job["company"]),
    )
    lines += [
        f"**{len(analytics_engineer_roles)} analytics engineer roles** open across {len(by_company)} b corps with live job boards. "
        f"{sum(1 for job in analytics_engineer_roles if job['location_bucket'] in focus and job['is_senior_or_lead'])} of them are senior or lead and in berlin or remote.",
        "",
        f"Scanned {len(tracked)} of {len(companies)} companies (the rest have no job board the script can read yet — see the last section). "
        f"{len(jobs)} open roles in total, {len(new_urls)} new since the last run (marked 🆕).",
        "",
        "## 1. analytics engineer roles (greenfield first)",
        "",
        "Sorted by: berlin or remote first, then senior or lead, then greenfield score. The score counts phrases like \"from scratch\" or \"first data hire\" in the description.",
        "",
        "| company | role | location | where | senior/lead | greenfield | signals |",
        "|---|---|---|---|---|---|---|",
    ]
    for job in analytics_engineer_roles:
        lines.append(f"| {markdown_link(job['company'], job['board_url'])} | {new_mark(job)}{markdown_link(job['title'], job['url'])} | {cell(job['location'])[:60]} | {job['location_bucket']} | {'yes' if job['is_senior_or_lead'] else ''} | {job['greenfield_score'] or ''} | {job['greenfield_phrases'][:80]} |")
    if not analytics_engineer_roles:
        lines.append("| none open right now | | | | | | |")

    other_data = sorted(
        (job for job in jobs if job["is_data_role"] and not job["is_analytics_engineer"] and job["location_bucket"] in focus),
        key=lambda job: (-job["greenfield_score"], not job["is_senior_or_lead"], job["company"]),
    )
    lines += ["", "## 2. other data roles in berlin or remote", "",
              "Data engineers, analysts and scientists. Some of these do analytics engineering work under another title.", "",
              "| company | role | location | senior/lead | greenfield | signals |", "|---|---|---|---|---|---|"]
    for job in other_data:
        lines.append(f"| {markdown_link(job['company'], job['board_url'])} | {new_mark(job)}{markdown_link(job['title'], job['url'])} | {cell(job['location'])[:60]} | {'yes' if job['is_senior_or_lead'] else ''} | {job['greenfield_score'] or ''} | {job['greenfield_phrases'][:80]} |")

    lines += ["", "## 3. b corps hiring in berlin or remote", "",
              "Every company with at least one open role in berlin or remote, whatever the role.", "",
              "| company | hq | berlin or remote roles | all open roles | where | berlin or remote postings |", "|---|---|---|---|---|---|"]
    focus_companies = sorted(
        ((name, company_jobs) for name, company_jobs in by_company.items() if any(job["location_bucket"] in focus for job in company_jobs)),
        key=lambda item: -sum(job["location_bucket"] in focus for job in item[1]),
    )
    for name, company_jobs in focus_companies:
        first = company_jobs[0]
        focus_jobs = [job for job in company_jobs if job["location_bucket"] in focus]
        postings = ", ".join(f"{new_mark(job)}{markdown_link(job['title'][:50], job['url'])}" for job in focus_jobs[:6])
        if len(focus_jobs) > 6:
            postings += f", {markdown_link(f'+{len(focus_jobs) - 6} more', first['board_url'])}"
        lines.append(f"| {markdown_link(name, first['board_url'])} | {first['hq_city']}, {first['hq_country']} | {len(focus_jobs)} | {len(company_jobs)} | {place_summary(company_jobs)} | {postings} |")

    lines += ["", "## 4. b corps hiring elsewhere only", "",
              "Open roles, but none in berlin or remote right now. Useful to watch.", "",
              "| company | hq | open roles | where | sample locations |", "|---|---|---|---|---|"]
    for name, company_jobs in sorted(by_company.items(), key=lambda item: -len(item[1])):
        if any(job["location_bucket"] in focus for job in company_jobs):
            continue
        first = company_jobs[0]
        sample = "; ".join(dict.fromkeys(cell(job["location"])[:40] for job in company_jobs))[:120]
        lines.append(f"| {markdown_link(name, first['board_url'])} | {first['hq_city']}, {first['hq_country']} | {len(company_jobs)} | {place_summary(company_jobs)} | {sample} |")

    unreadable = [company for company in companies if company["ats"] not in FETCHERS or company["name"] in errors]
    lines += ["", "## 5. companies to check by hand", "",
              "No readable job board was found, or the fetch failed. Add the right board to `data/ats_overrides.csv` to include them next run.", "",
              "| company | website | berlin presence | board | reason |", "|---|---|---|---|---|"]
    for company in sorted(unreadable, key=lambda company: (company.get("berlin_presence") not in ("hq", "office"), company["name"].lower())):
        lines.append(f"| {company['name']} | {markdown_link(company['website'], careers_link(company))} | {company.get('berlin_presence', '')} | {company['ats']} | {errors.get(company['name'], 'no job board found')[:80]} |")
    REPORT.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    SNAPSHOTS.mkdir(parents=True, exist_ok=True)
    companies = read_csv(COMPANIES)
    with ThreadPoolExecutor(max_workers=12) as pool:
        results = list(pool.map(fetch_company, companies))
    jobs = [job for _, company_jobs, _ in results for job in company_jobs]
    errors = {company["name"]: error for company, _, error in results if error and company["ats"] in FETCHERS}
    new_urls = carry_first_seen(jobs)
    write_csv(SNAPSHOTS / f"jobs_{TODAY}.csv", jobs)
    write_csv(DATA / "jobs_latest.csv", jobs)
    build_report(companies, jobs, errors, new_urls)
    print(f"{len(jobs)} jobs from {sum(1 for _, company_jobs, _ in results if company_jobs)} companies; "
          f"{sum(job['is_analytics_engineer'] for job in jobs)} analytics engineer; {len(new_urls)} new; {len(errors)} fetch errors -> {REPORT.name}")


if __name__ == "__main__":
    main()
