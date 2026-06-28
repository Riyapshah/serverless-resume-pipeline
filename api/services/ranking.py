"""
Semantic candidate ranking using cosine similarity between
job description and resume embeddings.
"""
from typing import List, Tuple
import numpy as np
from openai import OpenAI
import os

client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY", ""))
EMBEDDING_MODEL = "text-embedding-3-small"


def get_embedding(text: str) -> List[float]:
    response = client.embeddings.create(input=text[:8000], model=EMBEDDING_MODEL)
    return response.data[0].embedding


def cosine_similarity(a: List[float], b: List[float]) -> float:
    a_arr, b_arr = np.array(a), np.array(b)
    return float(np.dot(a_arr, b_arr) / (np.linalg.norm(a_arr) * np.linalg.norm(b_arr) + 1e-8))


def rank_candidates(job_description: str, candidates: List[dict]) -> List[dict]:
    """Rank candidates by cosine similarity to the job description."""
    job_embedding = get_embedding(job_description)
    for candidate in candidates:
        resume_text = candidate.get("raw_text", "") + " ".join(candidate.get("skills", []))
        resume_embedding = get_embedding(resume_text)
        candidate["match_score"] = round(cosine_similarity(job_embedding, resume_embedding), 4)
    return sorted(candidates, key=lambda x: x["match_score"], reverse=True)
