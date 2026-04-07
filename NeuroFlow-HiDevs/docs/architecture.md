# NeuroFlow Architecture

## Overview

NeuroFlow is a modular, production-grade Retrieval-Augmented Generation (RAG) system designed to ingest multi-modal data, retrieve relevant context efficiently, generate high-quality responses, and continuously improve via evaluation and fine-tuning.

The system is composed of five core subsystems:

1. Ingestion Subsystem
2. Retrieval Subsystem
3. Generation Subsystem
4. Evaluation Subsystem
5. Fine-Tuning Subsystem

---

## 1. Ingestion Subsystem

### Purpose
Transforms raw data (PDFs, DOCX, images, CSVs, URLs) into queryable vector embeddings.

### Data Flow

1. User uploads file or URL via `/ingest`
2. File type detection
3. Content extraction:
   - PDF/DOCX → text parsing
   - Images → OCR
   - URLs → HTML parsing
4. Text cleaning and normalization
5. Chunking:
   - Semantic or fixed-size chunks
6. Embedding generation using embedding model
7. Store embeddings in vector database (pgvector)
8. Store metadata in Postgres

### Output
- Queryable vector index
- Metadata store

---

## 2. Retrieval Subsystem

### Purpose
Fetches the most relevant context for a given user query.

### Data Flow

1. User sends query via `/query`
2. Query is embedded using same embedding model

3. Parallel retrieval:
   - Vector similarity search (pgvector)
   - Keyword search (BM25)
   - Metadata filtering

4. Result fusion:
   - Reciprocal Rank Fusion (RRF)

5. Reranking:
   - Cross-encoder model improves ranking quality

6. Top-K chunks selected

### Output
- Ranked context window

---

## 3. Generation Subsystem

### Purpose
Generates final response using LLM with retrieved context.

### Data Flow

1. Prompt construction:
   - System prompt
   - User query
   - Retrieved context

2. Model routing:
   - Select model based on:
     - Cost
     - Latency
     - Query complexity
     - Domain

3. LLM inference:
   - Streaming response via Server-Sent Events (SSE)

4. Logging:
   - Store input query
   - Retrieved context
   - Final response
   - Model used

### Output
- Streamed response to user
- Logged interaction

---

## 4. Evaluation Subsystem

### Purpose
Continuously evaluates response quality for system improvement.

### Evaluation Metrics

- Faithfulness: Is response grounded in retrieved context?
- Answer Relevance: Does it answer the question?
- Context Precision: Are retrieved chunks useful?
- Context Recall: Were relevant chunks retrieved?

### Data Flow

1. Triggered asynchronously after response generation
2. LLM-as-judge evaluates response
3. Scores stored in Postgres
4. Aggregation pipeline computes:
   - Average scores
   - Rolling metrics
   - Trend analysis

### Output
- Evaluation scores
- System performance insights

---

## 5. Fine-Tuning Subsystem

### Purpose
Improves model performance using high-quality interaction data.

### Data Flow

1. Filter high-quality samples:
   - Faithfulness > 0.8
   - User rating ≥ 4

2. Format into JSONL:
   - Prompt
   - Completion

3. Submit fine-tuning jobs

4. Track experiments using MLflow

5. Model comparison:
   - Fine-tuned vs base model

6. Routing update:
   - Use fine-tuned model if superior

### Output
- Improved model performance
- Adaptive system behavior

---

## System Characteristics

### Scalability
- Modular microservices architecture
- Independent scaling of subsystems

### Observability
- Logging of all interactions
- Metrics via `/metrics`
- Health checks via `/health`

### Extensibility
- Plug-and-play models
- Configurable pipelines

### Reliability
- Asynchronous processing for evaluation
- Fault isolation between subsystems

---

## High-Level Flow Summary

1. Data ingested → embeddings stored
2. Query received → relevant context retrieved
3. Context passed to LLM → response generated
4. Response evaluated → metrics stored
5. High-quality data → used for fine-tuning
6. System improves over time

---

