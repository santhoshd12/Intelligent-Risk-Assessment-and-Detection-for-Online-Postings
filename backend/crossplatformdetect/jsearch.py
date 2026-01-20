import requests
import re

RAPIDAPI_KEY = "a39868c9edmsh1952a015de56d08p1e9ac5jsne219261e1863"
RAPIDAPI_HOST = "jsearch.p.rapidapi.com"
BASE_URL = "https://jsearch.p.rapidapi.com/search"


def clean_text(text):
    if not text:
        return ""
    text = text.lower()
    text = re.sub(r"[^a-z\s]", " ", text)
    return " ".join(text.split())


def search_jobs_jsearch(
    query,
    country="in",
    page=1,
    num_pages=1,
    date_posted="all"
):
    headers = {
        "x-rapidapi-key": RAPIDAPI_KEY,
        "x-rapidapi-host": RAPIDAPI_HOST
    }

    params = {
        "query": query,
        "page": page,
        "num_pages": num_pages,
        "country": country,
        "date_posted": date_posted
    }

    response = requests.get(BASE_URL, headers=headers, params=params)
    response.raise_for_status()
    return response.json().get("data", [])


def normalize_jsearch_job(job):
    return {
        "title": job.get("job_title"),
        "company": job.get("employer_name"),
        "platform": job.get("job_publisher"),
        "location": job.get("job_city"),
        "posted_time": job.get("job_posted_at_datetime_utc"),
        "apply_url": job.get("job_apply_link"),
        "description": job.get("job_description"),
        "clean_description": clean_text(job.get("job_description"))
    }
