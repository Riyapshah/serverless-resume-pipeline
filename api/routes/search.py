from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from api.services.ranking import rank_candidates
from api.services.db import get_db

router = APIRouter()

class RankRequest(BaseModel):
    job_description: str
    skills_filter: Optional[List[str]] = None
    top_k: int = 10

@router.post("/rank")
async def rank_candidates_endpoint(payload: RankRequest):
    db = get_db()
    query = {}
    if payload.skills_filter:
        query["skills"] = {"$in": payload.skills_filter}
    cursor = db.resumes.find(query, {"raw_text": 1, "skills": 1, "email": 1, "filename": 1})
    candidates = await cursor.to_list(length=100)
    for c in candidates:
        c["_id"] = str(c["_id"])
    ranked = rank_candidates(payload.job_description, candidates)
    return {"ranked_candidates": ranked[:payload.top_k]}
