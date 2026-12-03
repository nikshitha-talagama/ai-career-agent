import numpy as np
from sentence_transformers import SentenceTransformer
from db import get_conn

MODEL_NAME = "all-MiniLM-L6-v2"

def embed_all():
    model = SentenceTransformer(MODEL_NAME)
    conn = get_conn()
    rows = conn.execute("SELECT id, title, skills, description FROM jobs").fetchall()

    # One text string per job: this is what the model "reads"
    texts = [f"{r['title']}. Skills: {r['skills']}. {r['description']}" for r in rows]

    vectors = model.encode(texts, normalize_embeddings=True)

    for r, v in zip(rows, vectors):
        conn.execute(
            "UPDATE jobs SET embedding = ? WHERE id = ?",
            (v.astype(np.float32).tobytes(), r["id"]),
        )
    conn.commit()
    conn.close()
    print(f"Embedded {len(rows)} jobs")

if __name__ == "__main__":
    embed_all()