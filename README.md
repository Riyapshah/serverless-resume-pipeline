# Serverless Resume Processing Pipeline

A cloud-native, serverless document processing pipeline for automated resume ingestion, ETL, and AI-powered candidate ranking using AWS S3, Lambda, FastAPI, and MongoDB.

## 🚀 Features

- **Serverless Ingestion** — AWS Lambda triggered on S3 file upload events
- **ETL Pipeline** — Extract, clean, and structure resume data for ML processing
- **Semantic Search** — Vector embeddings + cosine similarity for candidate matching
- **Intelligent Ranking** — AI-powered candidate scoring against job descriptions
- **RESTful API** — FastAPI + MongoDB for scalable document storage and retrieval
- **Infrastructure as Code** — AWS SAM / CloudFormation templates included

## 🧱 Tech Stack

| Layer | Technology |
|-------|-----------|
| Compute | AWS Lambda (Python 3.11) |
| Storage | AWS S3 |
| Database | MongoDB (Atlas / self-hosted) |
| API | FastAPI |
| AI/ML | OpenAI Embeddings, scikit-learn |
| ETL | Python, spaCy, regex |

## 📁 Project Structure

```
serverless-resume-pipeline/
├── lambdas/
│   ├── ingestion/          # S3 trigger Lambda — receives uploaded resumes
│   ├── extraction/         # ETL Lambda — parses and structures resume data
│   └── embedding/          # Embedding Lambda — creates vector embeddings
├── api/
│   ├── routes/             # FastAPI route handlers
│   ├── schemas/            # Pydantic models
│   └── services/           # Business logic, MongoDB, search
├── infrastructure/         # AWS SAM/CloudFormation templates
├── tests/
└── scripts/                # Local dev helpers
```

## ⚡ Quick Start

### Local API Development

```bash
git clone https://github.com/Riyapshah/serverless-resume-pipeline
cd serverless-resume-pipeline
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn api.main:app --reload
```

### Deploy to AWS

```bash
pip install aws-sam-cli
sam build && sam deploy --guided
```

## 🔑 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/resumes/upload-url` | Get presigned S3 upload URL |
| GET | `/resumes/` | List all processed resumes |
| GET | `/resumes/{id}` | Get structured resume data |
| POST | `/search/candidates` | Search candidates by skills/role |
| POST | `/search/rank` | Rank candidates against a job description |
| GET | `/jobs/{id}/matches` | Get top candidates for a job |

## 🔄 Pipeline Flow

```
Resume Upload (PDF/DOCX)
         ↓
    AWS S3 Bucket
         ↓ (S3 Event Trigger)
  Lambda: Ingestion
    → Validate file type
    → Notify extraction queue
         ↓
  Lambda: Extraction (ETL)
    → Parse PDF/DOCX
    → Extract: Name, Email, Skills, Experience, Education
    → Clean and normalize data
    → Store structured data in MongoDB
         ↓
  Lambda: Embedding
    → Generate vector embedding
    → Store in MongoDB (vector field)
         ↓
  FastAPI: Candidate Ranking
    → Cosine similarity against job description
    → Return ranked candidate list
```

## 📄 License

MIT License
