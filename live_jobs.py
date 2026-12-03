
from html import unescape
from html.parser import HTMLParser
import json
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import quote_plus

from skill_extractor import extract_job_skills


# -------------------------------
# HTML CLEANING
# -------------------------------

class HTMLTextExtractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.text_parts = []

    def handle_data(self, data):
        self.text_parts.append(data)

    def get_text(self):
        return " ".join(self.text_parts)


def clean_html(html):
    parser = HTMLTextExtractor()
    parser.feed(html or "")
    return unescape(parser.get_text())


# -------------------------------
# REMOTIVE API AND CACHE
# -------------------------------

CACHE_FILE = Path(__file__).resolve().parent / "live_jobs.json"

API_URL = "https://remotive.com/api/remote-jobs?limit=100"


def fetch_live_jobs():
    request = Request(
        API_URL,
        headers={"User-Agent": "JobAgent/1.0"}
    )

    with urlopen(request, timeout=30) as response:
        data = json.loads(response.read().decode("utf-8"))

    jobs = data.get("jobs", [])

    with open(CACHE_FILE, "w", encoding="utf-8") as file:
        json.dump(jobs, file, indent=2)

    return len(jobs)


# -------------------------------
# SKILL MATCHING
# -------------------------------

def find_matches(job_skill_list, user_skills):
    matched = []

    for job_skill in job_skill_list:
        job_skill_lower = job_skill.lower().strip()

        # Exact matching prevents Java matching JavaScript
        if job_skill_lower in user_skills:
            matched.append(job_skill)

    return matched


# -------------------------------
# LIVE JOB SEARCH
# -------------------------------

def search_live_jobs(skills, role=""):

    if not CACHE_FILE.exists():
        return []

    with open(CACHE_FILE, "r", encoding="utf-8") as file:
        jobs = json.load(file)

    # Normalize user skills
    user_skills = {
        s.lower().strip()
        for s in skills
        if isinstance(s, str) and s.strip()
    }

    if not user_skills:
        return []

    role_term = role.lower().strip()

    results = []
    jobs_updated = False

    for job in jobs:

        # Extract skills if not already cached
        if "extracted_skills" not in job:
            try:
                job["extracted_skills"] = extract_job_skills(
                    clean_html(job.get("description", ""))
                )

                jobs_updated = True

            except Exception as e:
                print(
                    f"Skill extraction failed for "
                    f"{job.get('title')}: {e}"
                )

                job["extracted_skills"] = {
                    "required_skills": [],
                    "preferred_skills": []
                }

        job_skills = job.get("extracted_skills", {})

        required = job_skills.get("required_skills", [])
        preferred = job_skills.get("preferred_skills", [])

        # Normalize extracted skills
        required = [
            s for s in required
            if isinstance(s, str) and s.strip()
        ]

        preferred = [
            s for s in preferred
            if isinstance(s, str) and s.strip()
        ]

        # Find matched skills
        matched_required = find_matches(
            required, user_skills
        )

        matched_preferred = find_matches(
            preferred, user_skills
        )

        # Find missing skills
        missing_required = [
            s for s in required
            if s not in matched_required
        ]

        missing_preferred = [
            s for s in preferred
            if s not in matched_preferred
        ]

        # Calculate weighted match score
        if required and preferred:

            required_score = (
                len(matched_required) / len(required)
            ) * 70

            preferred_score = (
                len(matched_preferred) / len(preferred)
            ) * 30

            match_score = round(
                required_score + preferred_score
            )

        elif required:

            match_score = round(
                (len(matched_required) / len(required)) * 100
            )

        elif preferred:

            match_score = round(
                (len(matched_preferred) / len(preferred)) * 100
            )

        else:
            continue

        matched_all = (
            matched_required + matched_preferred
        )

        # Only recommend jobs with at least one matching skill
        if not matched_all:
            continue

        # Check target role relevance
        job_title = job.get("title", "").lower()

        role_match = (
            role_term in job_title
            if role_term else False
        )

        results.append({
            "title": job.get("title"),
            "company": job.get("company_name"),
            "location": job.get("candidate_required_location"),
            "description": clean_html(
                job.get("description", "")
            )[:1500],
            "application_url": job.get("url"),

            "matched_skills": matched_all,
            "matched_required_skills": matched_required,
            "matched_preferred_skills": matched_preferred,

            "missing_required_skills": missing_required,
            "missing_preferred_skills": missing_preferred,

            "match_score": match_score,
            "source": "Remotive",
            "role_match": role_match
        })

    # Save newly extracted skills
    if jobs_updated:
        with open(CACHE_FILE, "w", encoding="utf-8") as file:
            json.dump(jobs, file, indent=2)

    # Rank by match score, then role relevance
    results.sort(
        key=lambda job: (
            job["match_score"],
            job["role_match"]
        ),
        reverse=True
    )

    return results[:10]


# -------------------------------
# LINKEDIN JOB SEARCH URL
# -------------------------------

def linkedin_search_url(skills, role="", location=""):

    keywords = " ".join(skills)

    if role:
        keywords += " " + role

    query = quote_plus(keywords.strip())

    url = (
        "https://www.linkedin.com/jobs/search/"
        f"?keywords={query}"
    )

    if location:
        url += "&location=" + quote_plus(location)

    return url
