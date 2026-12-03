
from search import search_jobs


# Each test contains:
# 1. A realistic user query
# 2. The job ID we expect search to retrieve

TEST_CASES = [
    {
        "query": "I want to build REST APIs using Python and FastAPI",
        "expected_id": 1
    },
    {
        "query": "I am interested in artificial intelligence and training ML models",
        "expected_id": 2
    },
    {
        "query": "I want to work with large language models and NLP",
        "expected_id": 6
    },
    {
        "query": "I know SQL and want to analyze business data",
        "expected_id": 3
    },
    {
        "query": "I want to develop websites using React and TypeScript",
        "expected_id": 4
    },
    {
        "query": "I know Docker and AWS and want to work in cloud infrastructure",
        "expected_id": 5
    },
    {
        "query": "I want to build data pipelines using Python and Spark",
        "expected_id": 7
    },
    {
        "query": "I want to develop mobile applications for Android",
        "expected_id": 8
    },
    {
        "query": "I am interested in cybersecurity and network protection",
        "expected_id": 14
    },
    {
        "query": "I want to work on automated software testing using Selenium",
        "expected_id": 18
    },
    {
        "query": "I want to build computer vision applications using OpenCV",
        "expected_id": 20
    },
    {
        "query": "I enjoy designing prompts and evaluating LLM responses",
        "expected_id": 21
    },
    {
        "query": "I want to work with blockchain and smart contracts",
        "expected_id": 24
    },
    {
        "query": "I know C and C++ and want to work with microcontrollers",
        "expected_id": 27
    },
    {
        "query": "I want an AI research internship involving deep learning",
        "expected_id": 30
    }
]


def evaluate():

    total = len(TEST_CASES)
    hits = 0

    print("\n========== JOB SEARCH EVALUATION ==========\n")

    for i, test in enumerate(TEST_CASES, start=1):

        query = test["query"]
        expected_id = test["expected_id"]

        results = search_jobs(query, top_k=5)

        returned_ids = [job["id"] for job in results]

        hit = expected_id in returned_ids

        if hit:
            hits += 1

        print(f"Test {i}: {query}")
        print(f"Expected Job ID: {expected_id}")
        print(f"Retrieved IDs: {returned_ids}")
        print(f"Result: {'PASS' if hit else 'FAIL'}")
        print("-" * 50)

    hit_rate = (hits / total) * 100

    print("\n========== FINAL RESULTS ==========")
    print(f"Total Queries: {total}")
    print(f"Successful Queries: {hits}")
    print(f"Failed Queries: {total - hits}")
    print(f"Hit Rate@5: {hit_rate:.2f}%")

    return hit_rate


if __name__ == "__main__":
    evaluate()
