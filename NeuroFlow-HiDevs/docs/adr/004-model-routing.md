# ADR 004: Model Routing Strategy

## Context
Different queries require different levels of model capability, cost, and latency.

## Decision
Implement dynamic model routing based on:
- Query complexity
- Cost constraints
- Latency requirements
- Domain specificity

## Routing Matrix

| Query Type | Model |
|-----------|------|
| Simple factual queries | Low-cost model |
| Complex reasoning | Advanced LLM (e.g., GPT-4 class) |
| Domain-specific queries | Fine-tuned model |
| Long context queries | High-context model |

## Consequences

### Positive
- Optimizes cost
- Improves response quality
- Reduces latency

### Negative
- Adds system complexity
- Requires accurate query classification