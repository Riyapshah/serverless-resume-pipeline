import os
from motor.motor_asyncio import AsyncIOMotorClient
from functools import lru_cache

MONGODB_URI = os.getenv("MONGODB_URI", "mongodb://localhost:27017/resume_db")
DB_NAME = os.getenv("MONGODB_DB_NAME", "resume_db")

@lru_cache()
def get_client() -> AsyncIOMotorClient:
    return AsyncIOMotorClient(MONGODB_URI)

def get_db():
    return get_client()[DB_NAME]
