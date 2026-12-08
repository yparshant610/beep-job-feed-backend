
from fastapi.testclient import TestClient

from main import app
from jobfeed.feed import is_fresher


client = TestClient(app)


def test_root_endpoint():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["status"] == "running"


def test_jobs_endpoint():
    response = client.get("/jobs")

    assert response.status_code == 200

    results = response.json()

    assert isinstance(results, list)
    assert len(results) > 0
    assert all(is_fresher(job) for job in results)


def test_combined_search():
    response = client.get(
        "/jobs",
        params={"city": "Pune", "q": "analyst"}
    )

    assert response.status_code == 200

    results = response.json()

    assert len(results) > 0
    assert all(
        job["city"] == "Pune"
        and "analyst" in job["title"].lower()
        for job in results
    )


def test_case_insensitive_search():
    response1 = client.get(
        "/jobs",
        params={"city": "Pune", "q": "analyst"}
    )

    response2 = client.get(
        "/jobs",
        params={"city": "PUNE", "q": "ANALYST"}
    )

    assert response1.json() == response2.json()


def test_unknown_city():
    response = client.get(
        "/jobs",
        params={"city": "UnknownCity"}
    )

    assert response.status_code == 200
    assert response.json() == []


def test_invalid_boolean():
    response = client.get(
        "/jobs",
        params={"fresher_only": "abc"}
    )

    assert response.status_code == 422


def test_include_experienced_jobs():
    response = client.get(
        "/jobs",
        params={"fresher_only": False}
    )

    assert response.status_code == 200
    assert any(
        not is_fresher(job)
        for job in response.json()
    )


def test_jobs_sorted_newest_first():
    response = client.get("/jobs")

    assert response.status_code == 200

    dates = [
        job["posted_on"]
        for job in response.json()
    ]

    assert dates == sorted(dates, reverse=True)
