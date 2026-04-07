# ADR 003: Evaluation Framework

## Context
NeuroFlow must evaluate response quality at scale.

Options:
- Human evaluation
- Automated evaluation (LLM-as-judge)

## Decision
Use LLM-as-judge for automated evaluation.

## Consequences

### Positive
- Scalable and fast
- Low cost compared to human evaluation
- Enables continuous monitoring

### Negative
- May introduce bias
- Can misjudge nuanced responses

### Mitigation
- Periodic human validation
- Monitor score consistency over time