"""
AWS Lambda: Generates vector embeddings for indexed resume storage.
"""
import json
import os
import logging
from openai import OpenAI

logger = logging.getLogger()
logger.setLevel(logging.INFO)

client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY", ""))
EMBEDDING_MODEL = "text-embedding-3-small"


def get_embedding(text: str) -> list:
    response = client.embeddings.create(input=text[:8000], model=EMBEDDING_MODEL)
    return response.data[0].embedding


def handler(event, context):
    document_id = event.get("document_id")
    text = event.get("raw_text", "")

    if not text:
        return {"statusCode": 400, "body": "No text provided"}

    embedding = get_embedding(text)
    logger.info(f"Generated embedding for document {document_id}, dim={len(embedding)}")

    # In production: update MongoDB document with embedding vector
    return {
        "statusCode": 200,
        "body": json.dumps({"document_id": document_id, "embedding_dim": len(embedding)}),
    }
