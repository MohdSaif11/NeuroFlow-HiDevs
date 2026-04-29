def reciprocal_rank_fusion(result_lists, k=60):
    scores = {}

    for result_list in result_lists:
        for rank, item in enumerate(result_list):
            score = 1 / (k + rank + 1)

            if item.chunk_id not in scores:
                scores[item.chunk_id] = (item, 0)

            scores[item.chunk_id] = (
                item,
                scores[item.chunk_id][1] + score
            )

    fused = sorted(scores.values(), key=lambda x: x[1], reverse=True)

    return [item for item, _ in fused]
