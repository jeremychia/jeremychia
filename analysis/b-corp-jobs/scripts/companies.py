"""Merge the B Corp seed lists and find each company's job board (applicant tracking system)."""
import csv
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import requests

DATA = Path(__file__).resolve().parent.parent / "data"
SEED_FILES = sorted((DATA / "seeds").glob("*.csv"))
DIRECTORY_EXPORT = DATA / "bcorp_directory.csv"  # optional: B Lab's data.world export
COMPANIES = DATA / "companies.csv"
OVERRIDES = DATA / "ats_overrides.csv"  # hand-fixed board slugs win over detection

HEADERS = {"User-Agent": "Mozilla/5.0 (job-search script; personal use)"}
TIMEOUT = 12

# Each pattern finds a board slug inside a careers page or careers URL.
ATS_PATTERNS = {
    "greenhouse": r"(?:boards|job-boards)(?:\.eu)?\.greenhouse\.io/(?:embed/job_board\?for=)?([a-z0-9_-]+)",
    "lever": r"jobs\.(?:eu\.)?lever\.co/([a-z0-9_.-]+)",
    "ashby": r"jobs\.ashbyhq\.com/([A-Za-z0-9_.%-]+)",
    "workable": r"apply\.workable\.com/([a-z0-9_-]+)",
    "personio": r"([a-z0-9-]+)\.jobs\.personio\.(?:de|com)",
    "recruitee": r"([a-z0-9-]+)\.recruitee\.com",
    "smartrecruiters": r"(?:jobs|careers)\.smartrecruiters\.com/([A-Za-z0-9_-]+)",
    "teamtailor": r"([a-z0-9-]+)\.teamtailor\.com",
    "join": r"join\.com/companies/([a-z0-9_-]+)",
    "workday": r"([a-z0-9-]+\.wd\d+\.myworkdayjobs\.com/[A-Za-z0-9_/-]+)",
}
IGNORED_SLUGS = {"embed", "api", "jobs", "www", "careers", "static", "assets", "js"}
CAREERS_PATHS = ["", "/careers", "/jobs", "/karriere", "/en/careers", "/about/careers", "/join-us", "/work-with-us"]

# Probed in order when nothing is linked from the website; each returns >0 jobs if the slug exists.
PROBES = {
    "greenhouse": "https://boards-api.greenhouse.io/v1/boards/{slug}/jobs?content=true",
    "ashby": "https://api.ashbyhq.com/posting-api/job-board/{slug}",
    "lever": "https://api.lever.co/v0/postings/{slug}?mode=json",
    "lever_eu": "https://api.eu.lever.co/v0/postings/{slug}?mode=json",
    "personio": "https://{slug}.jobs.personio.de/xml",
    "recruitee": "https://{slug}.recruitee.com/api/offers/",
    "workable": "https://apply.workable.com/api/v1/widget/accounts/{slug}?details=true",
}


def read_csv(path):
    with open(path, newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def bare_domain(url):
    domain = re.sub(r"^https?://", "", (url or "").strip().lower()).split("/")[0]
    return domain.removeprefix("www.")


def find_in_text(text):
    for ats, pattern in ATS_PATTERNS.items():
        for match in re.finditer(pattern, text, flags=re.I):
            slug = match.group(1).strip("/")
            if slug.lower() not in IGNORED_SLUGS:
                return ats, slug
    return None


def slug_guesses(company):
    name = re.sub(r"\b(gmbh|ag|ltd|limited|inc|sas|bv|se|plc|llc|pbc|co|kg|ug)\b", "", company["name"].lower())
    words = re.findall(r"[a-z0-9]+", name)
    domain_stem = bare_domain(company["website"]).split(".")[0]
    guesses = ["".join(words), "-".join(words), domain_stem, words[0] if words else ""]
    return list(dict.fromkeys(guess for guess in guesses if len(guess) > 1))


def board_has_jobs(ats, response):
    if ats == "personio":
        return "<position>" in response.text
    payload = response.json()
    if ats in ("greenhouse", "ashby", "workable"):
        return bool(payload.get("jobs"))
    if ats == "recruitee":
        return bool(payload.get("offers"))
    if ats in ("lever", "lever_eu"):
        return isinstance(payload, list) and bool(payload)
    return False


def normalised(name):
    return re.sub(r"[^a-z0-9]", "", name.lower())


def board_belongs_to(company, ats, slug, response):
    """A guessed slug can hit a namesake (tomorrow -> tomorrow.io), so the board must name the company and no other domain of that name."""
    text = response.text.lower()
    domain = bare_domain(company["website"])
    if domain in text:
        return True
    name = re.escape(company["name"].lower())
    top_level = re.escape(domain.split(".", 1)[-1])
    if text.count(company["name"].lower()) >= 3 and not re.search(rf"{name}\.(?!{top_level}\b)[a-z]{{2,4}}\b", text):
        return True
    if ats == "greenhouse":
        board = requests.get(f"https://boards-api.greenhouse.io/v1/boards/{slug}", headers=HEADERS, timeout=TIMEOUT).json()
        return normalised(board.get("name", "")) == normalised(company["name"])
    return False


def probe(company, slug):
    for ats, template in PROBES.items():
        try:
            response = requests.get(template.format(slug=slug), headers=HEADERS, timeout=TIMEOUT)
            if response.status_code == 200 and board_has_jobs(ats, response):
                if board_belongs_to(company, ats, slug, response):
                    return ats, slug
                return f"unverified_{ats}", slug
        except (requests.RequestException, ValueError):
            continue
    return None


def detect(company):
    found = find_in_text(company.get("careers_url", ""))
    if found:
        return (*found, "careers_url")
    domain = bare_domain(company["website"])
    pages = [company.get("careers_url")] if company.get("careers_url") else []
    pages += [f"https://{domain}{path}" for path in CAREERS_PATHS]
    for page in dict.fromkeys(pages):
        try:
            response = requests.get(page, headers=HEADERS, timeout=TIMEOUT)
        except requests.RequestException:
            continue
        if response.status_code == 200:
            found = find_in_text(response.url + " " + response.text)
            if found:
                return (*found, f"linked from {page}")
    unverified = None
    for slug in slug_guesses(company):
        found = probe(company, slug)
        if found and not found[0].startswith("unverified_"):
            return (*found, "slug probe")
        unverified = unverified or found
    if unverified:
        return (*unverified, "slug probe: board does not mention the company's domain")
    return ("unknown", "", "not found")


def merged_companies():
    by_domain = {}
    for path in SEED_FILES:
        for row in read_csv(path):
            domain = bare_domain(row.get("website"))
            if not domain:
                continue
            row["website"] = domain
            row["source"] = path.stem
            existing = by_domain.get(domain)
            if existing is None:
                by_domain[domain] = row
            else:  # keep the first row, fill its gaps from later seeds
                for key, value in row.items():
                    if value and not existing.get(key):
                        existing[key] = value
    if DIRECTORY_EXPORT.exists():
        for row in read_csv(DIRECTORY_EXPORT):
            domain = bare_domain(row.get("website"))
            if domain and domain not in by_domain and row.get("current_status", "certified").lower() == "certified":
                by_domain[domain] = {
                    "name": row.get("company_name", ""), "website": domain,
                    "hq_city": row.get("city", ""), "hq_country": row.get("country", ""),
                    "industry": row.get("industry", ""), "size_hint": row.get("size", ""),
                    "source": "bcorp_directory",
                }
    return list(by_domain.values())


def main():
    companies = merged_companies()
    previous = {row["website"]: row for row in read_csv(COMPANIES)} if COMPANIES.exists() else {}
    overrides = {row["website"]: row for row in read_csv(OVERRIDES)} if OVERRIDES.exists() else {}
    refresh = "--refresh" in sys.argv

    def resolve(company):
        domain = company["website"]
        if domain in overrides:
            override = overrides[domain]
            return {**company, "ats": override["ats"], "ats_slug": override["ats_slug"], "ats_found_via": "override"}
        cached = previous.get(domain)
        if cached and cached.get("ats") and cached.get("careers_url", "") == company.get("careers_url", "") and not refresh:
            return {**company, "ats": cached["ats"], "ats_slug": cached["ats_slug"], "ats_found_via": cached["ats_found_via"]}
        ats, slug, via = detect(company)
        return {**company, "ats": ats, "ats_slug": slug, "ats_found_via": via}

    with ThreadPoolExecutor(max_workers=12) as pool:
        resolved = list(pool.map(resolve, companies))

    columns = ["name", "website", "hq_city", "hq_country", "berlin_presence", "industry", "size_hint",
               "careers_url", "bcorp_profile_url", "confidence", "notes", "source", "ats", "ats_slug", "ats_found_via"]
    with open(COMPANIES, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(sorted(resolved, key=lambda row: row["name"].lower()))
    counts = {}
    for row in resolved:
        counts[row["ats"]] = counts.get(row["ats"], 0) + 1
    print(f"{len(resolved)} companies -> {COMPANIES.name}; job boards: {dict(sorted(counts.items(), key=lambda kv: -kv[1]))}")


if __name__ == "__main__":
    main()
