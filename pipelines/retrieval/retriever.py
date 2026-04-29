import asyncpg
import asyncio
from pipelines.retrieval.fusion import reciprocal_rank_fusion

DATABASE_URL = "postgresql://neuroflow:neuroflow@localhost:5432/neuroflow"


class RetrievalResult:
    def __init__(self, chunk_id, content):
        self.chunk_id = chunk_id
        self.content = content


class Retriever:

    async def retrieve(self, query: str, k: int = 100):
        # 🔥 Strong query expansion
        queries = [
            query,
            f"what is {query}",
            f"explain {query} in detail",
            f"{query} meaning",
            f"{query} definition"
        ]

        results = await asyncio.gather(
            *[self._sparse_retrieval(q, k) for q in queries]
        )

        return reciprocal_rank_fusion(results)

    async def _sparse_retrieval(self, query, k):
        conn = await asyncpg.connect(DATABASE_URL)

        # 🔥 Ranking without strict filter (important)
        rows = await conn.fetch(
            """
            SELECT id, content,
                   ts_rank_cd(
                       to_tsvector('english', content),
                       plainto_tsquery('english', $1)
                   ) AS rank
            FROM chunks
            ORDER BY rank DESC
            LIMIT $2
            """,
            query, k
        )

        await conn.close()

        return [RetrievalResult(r["id"], r["content"]) for r in rows]
    