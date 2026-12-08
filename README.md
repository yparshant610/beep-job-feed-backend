# Fresher Job Feed API

This is a small FastAPI app for finding entry-level jobs in the sample dataset provided for the Beep Engineering Hiring Assessment (Backend Track). You can browse the full fresher feed or narrow it down by city and job title.

## Live Deployment

The backend is deployed on Vercel and can be accessed without any local setup.

- **Production API:** [Live Backend](https://beep-job-feed-backend-gamma.vercel.app/)
- **Swagger Documentation:** [Interactive API Docs](https://beep-job-feed-backend-gamma.vercel.app/docs)
- **All Fresher Jobs:** [View Jobs](https://beep-job-feed-backend-gamma.vercel.app/jobs)
- **Assignment Endpoint:** [Search Pune Analyst Jobs](https://beep-job-feed-backend-gamma.vercel.app/jobs?city=Pune&q=analyst)

### Production API Example

```bash
curl "https://beep-job-feed-backend-gamma.vercel.app/jobs?city=Pune&q=analyst"
```

The API supports case-insensitive city and role filtering, fresher eligibility filtering, duplicate detection and newest-first sorting.


## Run it locally

From the project directory, create a virtual environment, install the dependencies, and start the server.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m uvicorn main:app --reload
```

Check that the server is running at [http://127.0.0.1:8000](http://127.0.0.1:8000/). To try requests in your browser, open [Swagger UI](http://127.0.0.1:8000/docs). The API reference is also available in [ReDoc](http://127.0.0.1:8000/redoc).

## Find jobs

`GET /jobs` returns fresher listings, newest first. All three query parameters are optional.

| Parameter | Default | What it does |
| --- | --- | --- |
| `city` | Any city | Matches a city name regardless of capitalization. Aliases work too, so `bangalore` matches `Bengaluru`. |
| `q` | Any title | Looks for text anywhere in the job title, regardless of capitalization. `analyst` matches `Data Analyst`. |
| `fresher_only` | `true` | Shows jobs that accept applicants with zero or one year of experience. Set it to `false` to include jobs for experienced applicants. |

Try searching for analyst roles in Pune.

```bash
curl 'http://127.0.0.1:8000/jobs?city=Pune&q=analyst'
```

With the sample data, that request returns the following listing.

```json
[
  {
    "id": "J156",
    "title": "Data Analyst",
    "company": "Acme Labs",
    "city": "Pune",
    "experience": "0-2 yrs",
    "posted_on": "2026-11-13",
    "url": "https://jobs.example.com/156"
  }
]
```

A range like `0-2 yrs` qualifies because the listing accepts someone with zero years of experience. Listings marked for freshers or interns also qualify. When the same company posts the same title in the same city more than once, the feed keeps the first record in the file.

## Where things live

- `main.py` loads the dataset when the app starts and defines the HTTP routes.
- `jobfeed/feed.py` handles city aliases, experience parsing, duplicate listings, and search.
- `data/jobs.json` contains the fictional job listings. Restart the server to pick up changes to the file.
- `NOTES.md` records the fixes and decisions made for the assessment.

## Run the tests

```bash
python -m pytest -q
```

The suite contains 24 tests covering the original assignment cases, search behavior, and the HTTP endpoints.
