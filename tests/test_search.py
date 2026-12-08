
from jobfeed.feed import load, search, is_fresher


def test_default_fresher_filter():
    results = search(load())

    assert len(results) > 0
    assert all(is_fresher(job) for job in results)


def test_city_filter():
    results = search(load(), city="Pune")

    assert len(results) > 0
    assert all(job["city"] == "Pune" for job in results)


def test_city_case_insensitive():
    jobs = load()

    assert search(jobs, city="PUNE") == search(jobs, city="pune")


def test_city_alias():
    jobs = load()

    assert search(jobs, city="Bangalore") == search(
        jobs, city="Bengaluru"
    )


def test_role_filter():
    results = search(load(), role_contains="analyst")

    assert len(results) > 0
    assert all(
        "analyst" in job["title"].lower()
        for job in results
    )


def test_role_case_insensitive():
    jobs = load()

    assert search(jobs, role_contains="ANALYST") == search(
        jobs, role_contains="analyst"
    )


def test_combined_filters():
    results = search(
        load(),
        city="Pune",
        role_contains="analyst"
    )

    assert len(results) > 0
    assert all(
        job["city"] == "Pune"
        and "analyst" in job["title"].lower()
        and is_fresher(job)
        for job in results
    )


def test_include_experienced_jobs():
    results = search(load(), fresher_only=False)

    assert any(not is_fresher(job) for job in results)


def test_no_matching_jobs():
    assert search(load(), city="UnknownCity") == []


def test_empty_dataset():
    assert search([]) == []


def test_newest_first():
    results = search(load())

    dates = [job["posted_on"] for job in results]

    assert dates == sorted(dates, reverse=True)


def test_no_duplicates():
    results = search(load())

    keys = [
        (
            job["company"].strip().casefold(),
            job["title"].strip().casefold(),
            job["city"].casefold()
        )
        for job in results
    ]

    assert len(keys) == len(set(keys))


def test_original_data_not_modified():
    jobs = load()
    original = load()

    search(jobs)

    assert jobs == original
