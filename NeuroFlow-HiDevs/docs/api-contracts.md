# NeuroFlow API Contracts

## Overview

This document defines the REST API for NeuroFlow. All endpoints follow JSON-based communication and are secured via API keys or JWT tokens.

---

## Authentication

- Type: Bearer Token (JWT) or API Key
- Header:
  Authorization: Bearer <token>

---

## Rate Limiting

- Default: 100 requests/min per user
- Exceeding limit → HTTP 429

---

## Error Codes

| Code | Meaning |
|------|--------|
| 400 | Bad Request |
| 401 | Unauthorized |
| 404 | Not Found |
| 429 | Rate Limit Exceeded |
| 500 | Internal Server Error |

---

---

## 1. POST /ingest

### Request
{
  "source_type": "file | url",
  "content": "string",
  "metadata": {
    "title": "string",
    "tags": ["string"]
  }
}

### Response
{
  "ingestion_id": "uuid",
  "status": "processing"
}

---

## 2. POST /query

### Request
{
  "query": "string",
  "pipeline_id": "string"
}

### Response
{
  "query_id": "uuid",
  "status": "processing"
}

---

## 3. GET /query/{query_id}/stream

### Response
event: message  
data: partial_response  

event: done  
data: complete  

---

## 4. GET /evaluations

### Response
{
  "results": [
    {
      "query_id": "uuid",
      "faithfulness": 0.9,
      "relevance": 0.85
    }
  ]
}

---

## 5. GET /evaluations/aggregate

### Response
{
  "avg_faithfulness": 0.88,
  "avg_relevance": 0.86
}

---

## 6. POST /pipelines

### Request
{
  "name": "default",
  "model": "gpt-4"
}

### Response
{
  "pipeline_id": "uuid"
}

---

## 7. GET /pipelines/{id}/runs

### Response
{
  "runs": [
    {
      "run_id": "uuid",
      "status": "completed"
    }
  ]
}

---

## 8. POST /finetune/jobs

### Request
{
  "dataset_id": "string"
}

### Response
{
  "job_id": "uuid",
  "status": "submitted"
}

---

## 9. GET /finetune/jobs/{id}

### Response
{
  "status": "running"
}

---

## 10. GET /health

### Response
{
  "status": "ok"
}

---

## 11. GET /metrics

### Response
{
  "uptime": "string"
}

