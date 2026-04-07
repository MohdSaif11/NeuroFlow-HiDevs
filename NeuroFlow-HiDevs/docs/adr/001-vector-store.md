# ADR 001: Vector Store Selection

## Context
NeuroFlow requires a vector database to store embeddings and perform similarity search.

Options considered:
- Pinecone (managed, scalable)
- Weaviate (feature-rich)
- Qdrant (high performance)
- pgvector (Postgres extension)

## Decision
We chose pgvector as the vector store.

## Consequences

### Positive
- Easy integration with Postgres
- Cost-effective (no external service needed)
- Simpler architecture

### Negative
- Less scalable than managed solutions
- Requires manual optimization for large datasets