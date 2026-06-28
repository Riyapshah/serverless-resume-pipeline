from fastapi import FastAPI
from api.routes import resumes, search

app = FastAPI(
    title="Serverless Resume Processing Pipeline",
    description="AWS S3 + Lambda + FastAPI pipeline for resume ingestion and candidate ranking",
    version="1.0.0",
)

app.include_router(resumes.router, prefix="/resumes", tags=["Resumes"])
app.include_router(search.router, prefix="/search", tags=["Search & Ranking"])

@app.get("/health")
async def health():
    return {"status": "healthy"}
