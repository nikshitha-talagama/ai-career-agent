
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from search import search_jobs
from agent import run_agent, AgentAnswer
from live_jobs import (
    fetch_live_jobs,
    search_live_jobs,
    linkedin_search_url
)

app = FastAPI(title="AI Career Agent")


class ChatRequest(BaseModel):
    message: str


class LiveJobRequest(BaseModel):
    skills: list[str]
    role: str = ""
    location: str = ""


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/search")
def search(q: str, top_k: int = 5):
    return {"query": q, "results": search_jobs(q, top_k)}


@app.post("/chat", response_model=AgentAnswer)
def chat(req: ChatRequest):
    return run_agent(req.message)


@app.post("/live-jobs/refresh")
def refresh_live_jobs():
    try:
        count = fetch_live_jobs()
        return {
            "message": "Live job listings refreshed",
            "jobs_downloaded": count
        }
    except Exception:
        raise HTTPException(
            status_code=502,
            detail="Could not retrieve jobs from the external source."
        )


@app.post("/live-jobs")
def get_live_jobs(req: LiveJobRequest):
    results = search_live_jobs(req.skills, req.role)

    return {
        "count": len(results),
        "jobs": results,
        "linkedin_search_url": linkedin_search_url(
            req.skills,
            req.role,
            req.location
        )
    }
