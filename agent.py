import json
from pydantic import BaseModel
from search import search_jobs
from llm_client import client, MODEL

# ---------- 1. Shape of the final answer (validated by Pydantic) ----------
class Match(BaseModel):
    job_id: int
    reason: str

class AgentAnswer(BaseModel):
    message: str
    matches: list[Match]

# ---------- 2. Tools (OpenAI format: wrapped in "function") ----------
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "search_jobs",
            "description": "Semantic search over the jobs database. Returns the jobs "
                           "whose meaning best matches the query. Call this before recommending anything.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {"type": "string", "description": "What kind of job to look for"},
                    "top_k": {"type": "integer", "description": "How many results (1-10)"},
                },
                "required": ["query"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "submit_answer",
            "description": "Submit the final answer to the user. Call this once you have searched.",
            "parameters": {
                "type": "object",
                "properties": {
                    "message": {"type": "string", "description": "A short friendly reply to the user"},
                    "matches": {
                        "type": "array",
                        "items": {
                            "type": "object",
                            "properties": {
                                "job_id": {"type": "integer"},
                                "reason": {"type": "string", "description": "One sentence on why it fits"},
                            },
                            "required": ["job_id", "reason"],
                        },
                    },
                },
                "required": ["message", "matches"],
            },
        },
    },
]

SYSTEM = (
    "You are a career assistant. Help users find jobs from our database. "
    "Always use search_jobs to look up jobs; never invent jobs. "
    "Recommend at most 3 jobs, only ones that appeared in search results. "
    "When finished, call submit_answer."
)

# ---------- 3. The agent loop ----------
def run_agent(user_message: str) -> AgentAnswer:
    messages = [
        {"role": "system", "content": SYSTEM},
        {"role": "user", "content": user_message},
    ]
    seen_ids = set()   # job ids that actually came back from search

    for _ in range(5):  # safety limit
        response = client.chat.completions.create(
            model=MODEL,
            max_tokens=1000,
            tools=TOOLS,
            tool_choice="required",    # model must call a tool each turn
            messages=messages,
        )
        msg = response.choices[0].message
        messages.append(msg.model_dump(exclude_none=True))

        if not msg.tool_calls:         # some models ignore tool_choice; nudge them
            messages.append({"role": "user", "content": "Please use a tool."})
            continue

        for call in msg.tool_calls:
            args = json.loads(call.function.arguments)

            if call.function.name == "search_jobs":
                results = search_jobs(**args)
                seen_ids.update(r["id"] for r in results)
                messages.append({
                    "role": "tool",
                    "tool_call_id": call.id,
                    "content": json.dumps(results),
                })

            elif call.function.name == "submit_answer":
                answer = AgentAnswer(**args)      # validation happens here
                answer.matches = [m for m in answer.matches if m.job_id in seen_ids]
                return answer

    raise RuntimeError("Agent did not finish in 5 steps")