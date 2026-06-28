from fastapi import APIRouter, HTTPException
from api.services.s3_service import get_presigned_upload_url
from api.services.db import get_db

router = APIRouter()

@router.post("/upload-url")
async def get_upload_url(filename: str, content_type: str = "application/pdf"):
    return get_presigned_upload_url(filename, content_type)

@router.get("/")
async def list_resumes(limit: int = 20, skip: int = 0):
    db = get_db()
    cursor = db.resumes.find({}, {"raw_text": 0}).skip(skip).limit(limit)
    resumes = await cursor.to_list(length=limit)
    for r in resumes:
        r["_id"] = str(r["_id"])
    return {"resumes": resumes, "count": len(resumes)}

@router.get("/{resume_id}")
async def get_resume(resume_id: str):
    from bson import ObjectId
    db = get_db()
    doc = await db.resumes.find_one({"_id": ObjectId(resume_id)})
    if not doc:
        raise HTTPException(status_code=404, detail="Resume not found")
    doc["_id"] = str(doc["_id"])
    return doc
