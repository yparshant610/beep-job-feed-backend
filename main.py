
from pathlib import Path

from fastapi import FastAPI
from jobfeed.feed import load, search


app = FastAPI(
    title="Fresher Job Feed API",
    description="REST API for discovering and filtering job opportunities.",
    version="1.0.0"
)


DATA_PATH = Path(__file__).resolve().parent / "data" / "jobs.json"

jobs = load(DATA_PATH)


@app.get("/")
def root():
    """Check whether the API is running."""
    return {
        "message": "Fresher Job Feed API",
        "status": "running",
        "documentation": "/docs"
    }


@app.get("/jobs")
def get_jobs(
    city: str | None = None,
    q: str | None = None,
    fresher_only: bool = True
):
    """Search jobs by city, role and experience eligibility."""
    return search(
        jobs,
        city=city,
        role_contains=q,
        fresher_only=fresher_only
    )
