
"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""

import json
import re


CITY_ALIASES = {
    "bangalore": "Bengaluru",
    "gurgaon": "Gurugram",
    "delhi": "New Delhi",
    "navi mumbai": "Mumbai"
}


def load(path="data/jobs.json"):
    """Load job records from a JSON file."""
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def normalize_city(city):
    """Normalize city names and resolve aliases."""
    c = city.strip().lower()
    return CITY_ALIASES.get(c, c.title())


def min_years(experience):
    """Return the minimum years of experience required."""
    e = experience.lower()

    if "fresher" in e or "intern" in e:
        return 0

    nums = re.findall(r"\d+", e)

    return min(map(int, nums)) if nums else None


def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])

    return y is not None and y <= 1


def dedupe(jobs):
    """Remove duplicate jobs based on company, title and city."""
    seen, out = set(), []

    for j in jobs:
        k = (
            j["company"].strip().casefold(),
            j["title"].strip().casefold(),
            normalize_city(j["city"]).casefold()
        )

        if k not in seen:
            seen.add(k)
            out.append(j)

    return out


def fresher_feed(jobs):
    """Return unique fresher jobs with normalized city names."""
    return [
        dict(j, city=normalize_city(j["city"]))
        for j in dedupe(jobs)
        if is_fresher(j)
    ]


def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Search jobs by city, role and fresher eligibility.

    Return matching jobs sorted by posting date, newest first.
    """
    results = []

    target_city = normalize_city(city) if city else None
    query = role_contains.strip().casefold() if role_contains else None

    for job in dedupe(jobs):
        normalized_city = normalize_city(job["city"])

        if fresher_only and not is_fresher(job):
            continue

        if target_city and normalized_city != target_city:
            continue

        if query and query not in job["title"].casefold():
            continue

        results.append(dict(job, city=normalized_city))

    return sorted(
        results,
        key=lambda job: job.get("posted_on", ""),
        reverse=True
    )
