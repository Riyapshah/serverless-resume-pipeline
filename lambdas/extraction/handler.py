"""
AWS Lambda: ETL Extraction — parses resume and stores structured data in MongoDB.
"""
import json
import re
import boto3
import os
import logging
from datetime import datetime
import io

logger = logging.getLogger()
logger.setLevel(logging.INFO)

s3 = boto3.client("s3")


def extract_text_from_pdf(content: bytes) -> str:
    import PyPDF2
    reader = PyPDF2.PdfReader(io.BytesIO(content))
    return "\n".join(page.extract_text() or "" for page in reader.pages)


def extract_text_from_docx(content: bytes) -> str:
    from docx import Document
    doc = Document(io.BytesIO(content))
    return "\n".join(p.text for p in doc.paragraphs if p.text.strip())


def parse_email(text: str) -> str:
    match = re.search(r"[\w.+-]+@[\w-]+\.[a-zA-Z]{2,}", text)
    return match.group(0) if match else ""


def parse_phone(text: str) -> str:
    match = re.search(r"(\+?1?\s?)?(\(?\d{3}\)?[\s.-]?\d{3}[\s.-]?\d{4})", text)
    return match.group(0).strip() if match else ""


COMMON_SKILLS = [
    "Python", "Java", "JavaScript", "TypeScript", "React", "FastAPI", "Django",
    "AWS", "GCP", "Azure", "Docker", "Kubernetes", "PostgreSQL", "MongoDB",
    "TensorFlow", "PyTorch", "LangChain", "LlamaIndex", "Machine Learning",
    "Deep Learning", "NLP", "RAG", "FastAPI", "REST API", "SQL", "Redis",
]


def extract_skills(text: str) -> list:
    return [skill for skill in COMMON_SKILLS if skill.lower() in text.lower()]


def structure_resume(text: str, key: str) -> dict:
    return {
        "filename": key.split("/")[-1],
        "s3_key": key,
        "raw_text": text[:5000],
        "email": parse_email(text),
        "phone": parse_phone(text),
        "skills": extract_skills(text),
        "word_count": len(text.split()),
        "processed_at": datetime.utcnow().isoformat(),
        "status": "extracted",
    }


def handler(event, context):
    bucket = event["bucket"]
    key = event["key"]

    obj = s3.get_object(Bucket=bucket, Key=key)
    content = obj["Body"].read()

    if key.endswith(".pdf"):
        text = extract_text_from_pdf(content)
    elif key.endswith(".docx"):
        text = extract_text_from_docx(content)
    else:
        text = content.decode("utf-8", errors="ignore")

    structured = structure_resume(text, key)
    logger.info(f"Extracted resume: {structured['filename']} | Skills: {structured['skills']}")

    # In production: store to MongoDB and invoke embedding Lambda
    return {"statusCode": 200, "body": json.dumps(structured)}
