from difflib import SequenceMatcher
import re

from crossplatformdetect.jsearch import (
    search_jobs_jsearch,
    normalize_jsearch_job
)

# =========================================================
# TEXT CLEANING (CRITICAL FOR REAL JOB DESCRIPTIONS)
# =========================================================
def clean_text(text: str) -> str:
    """
    Cleans job descriptions to remove noise like locations,
    ads text, punctuation, and formatting differences.
    """
    if not text:
        return ""

    text = text.lower()
    text = re.sub(r"\s+", " ", text)
    text = re.sub(r"[^a-z0-9\s]", "", text)
    return text.strip()


# =========================================================
# SIMILARITY FUNCTION
# =========================================================
def similarity(a: str, b: str) -> float:
    """
    Computes similarity ratio between two strings.
    """
    if not a or not b:
        return 0.0
    return SequenceMatcher(None, a, b).ratio()


# =========================================================
# CROSS-PLATFORM SEARCH (CORE FUNCTION)
# =========================================================
def cross_platform_search(
    title: str,
    description: str,
    country: str = "us",
    pages: int = 2,
    min_final_score: float = 0.50,
    max_results: int = 5
):
    """
    Finds probable cross-platform reposts of a job using
    weighted similarity between title and description.

    Returns top matching jobs sorted by similarity.
    """

    if not title or not description:
        return []

    # 🔍 Fetch jobs from JSearch using title
    raw_jobs = search_jobs_jsearch(
        query=title,
        country=country,
        page=1,
        num_pages=pages
    )

    jobs = [normalize_jsearch_job(job) for job in raw_jobs]

    cleaned_input_desc = clean_text(description)

    results = []

    for job in jobs:
        job_title = job.get("title", "")
        job_desc = job.get("description", "")

        title_sim = similarity(title.lower(), job_title.lower())
        desc_sim = similarity(
            cleaned_input_desc,
            clean_text(job_desc)
        )

        # 🎯 Weighted final score
        final_score = (title_sim * 0.7) + (desc_sim * 0.3)

        # 🧪 DEBUG (keep for demo / testing)
        print(
            f"[DEBUG] {job_title} | "
            f"title={round(title_sim, 2)} "
            f"desc={round(desc_sim, 2)} "
            f"final={round(final_score, 2)}"
        )

        if final_score >= min_final_score:
            results.append({
                "title": job_title,
                "company": job.get("company"),
                "platform": job.get("platform"),
                "location": job.get("location"),
                "apply_url": job.get("apply_url"),
                "title_similarity": round(title_sim, 2),
                "description_similarity": round(desc_sim, 2),
                "final_similarity": round(final_score, 2)
            })

    # 🔥 Sort by best similarity
    results.sort(key=lambda x: x["final_similarity"], reverse=True)

    return results[:]
