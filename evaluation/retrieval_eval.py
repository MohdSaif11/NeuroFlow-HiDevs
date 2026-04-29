import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import asyncio
from pipelines.retrieval.retriever import Retriever
from pipelines.retrieval.reranker import rerank

retriever = Retriever()

test_set = [
    {
        "query": "internship letter",
        "relevant_chunk_ids": [
            "562dcb02-7fcd-45be-aab8-53fa139a9850",
            "5e5d2b9f-3459-491f-8817-b6e00493d823"
        ]
    },
    {
        "query": "permission request for internship",
        "relevant_chunk_ids": [
            "5e5d2b9f-3459-491f-8817-b6e00493d823"
        ]
    },
    {
        "query": "guidelines for students",
        "relevant_chunk_ids": [
            "af3cf3d2-fbca-4335-b96d-4968af15fb08",
            "965b6521-835d-4b3b-b234-5d3d03d52f2"
        ]
    }
]




async def evaluate():
    hits = 0
    mrr = 0

    for test in test_set:
        query = test["query"]

        results = await retriever.retrieve(query, k=50)
        results = await rerank(query, results[:20])

        # Hit
        hit = any(str(r.chunk_id) in test["relevant_chunk_ids"] for r in results)

        # Rank
        rank = next(
            (i + 1 for i, r in enumerate(results)
             if str(r.chunk_id) in test["relevant_chunk_ids"]),
            None
        )

        if hit:
            hits += 1

        if rank:
            mrr += 1 / rank

    hit_rate = hits / len(test_set)
    mrr_score = mrr / len(test_set)

    print("Hit Rate:", hit_rate)
    print("MRR:", mrr_score)


asyncio.run(evaluate())
