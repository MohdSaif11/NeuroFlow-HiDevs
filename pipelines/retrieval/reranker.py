from sentence_transformers import CrossEncoder

# Load model once
model = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")


async def rerank(query, candidates):
    # 🔥 Stronger query signal + shorter content
    pairs = [(f"{query} [SEP] {query}", c.content[:200]) for c in candidates]

    scores = model.predict(pairs)

    ranked = sorted(
        zip(candidates, scores),
        key=lambda x: x[1],
        reverse=True
    )

    return [c for c, _ in ranked]
