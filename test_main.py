
from fastapi.testclient import TestClient

from main import app
from search import search_jobs

client = TestClient(app)


def test_health():
    response = client.get("/health")

    assert response.status_code == 200


def test_search_returns_relevant_job():
    results = search_jobs(
        "I want a Python FastAPI backend developer job",
        top_k=5
    )

    job_ids = [job["id"] for job in results]

    assert 1 in job_ids

