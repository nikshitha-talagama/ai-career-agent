import numpy as np
from sentence_transformers import SentenceTransformer
from db import get_conn

_model = SentenceTransformer("all-MiniLM-L6-v2")

def search_jobs(query: str, top_k: int = 5):
    q = _model.encode(query, normalize_embeddings=True)

    conn = get_conn()
    rows = conn.execute(
        "SELECT id, title, company, skills, description, embedding "
        "FROM jobs WHERE embedding IS NOT NULL"
    ).fetchall()
    conn.close()

    if not rows:
        return []

    # Stack all job vectors into one table of numbers (30 rows x 384 columns)
    matrix = np.vstack([np.frombuffer(r["embedding"], dtype=np.float32) for r in rows])

    scores = matrix @ q                       # similarity of the query to every job
    best = np.argsort(scores)[::-1][:top_k]   # indexes of highest scores first

    return [
        {
            "id": rows[i]["id"],
            "title": rows[i]["title"],
            "company": rows[i]["company"],
            "skills": rows[i]["skills"],
            "description": rows[i]["description"],
            "score": round(float(scores[i]), 3),
        }
        for i in best
    ]