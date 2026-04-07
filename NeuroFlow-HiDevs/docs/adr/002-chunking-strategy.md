# ADR 002: Chunking Strategy

## Context
Chunking determines how documents are split before embedding, directly impacting retrieval quality.

Options:
- Fixed-size chunking
- Sentence-based chunking
- Semantic chunking

## Decision
Use semantic chunking as default.
Fallback to fixed-size chunking when semantic methods are too slow or unavailable.

## Consequences

### Positive
- Better contextual understanding
- Improved retrieval accuracy

### Negative
- Higher computational cost
- Slightly slower ingestion