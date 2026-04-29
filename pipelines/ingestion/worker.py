from arq import Worker
from arq.connections import RedisSettings

import asyncpg
from pipelines.ingestion.pipeline import run_pipeline

DATABASE_URL = "postgresql://neuroflow:neuroflow@localhost:5432/neuroflow"


# 🔹 Job function
async def ingest_job(ctx, data):
    print("Processing:", data)

    document_id = data["document_id"]
    file_path = data["file_path"]
    source_type = data["source_type"]

    conn = await asyncpg.connect(DATABASE_URL)

    # 🔴 1. Update status → processing
    await conn.execute(
        "UPDATE documents SET status='processing' WHERE id=$1",
        document_id
    )

    # 🔹 2. Run pipeline
    chunks = await run_pipeline(file_path, source_type)

    # 🔴 3. Store chunks in DB
    for i, chunk in enumerate(chunks):
        await conn.execute(
            """
            INSERT INTO chunks (document_id, content, chunk_index, token_count)
            VALUES ($1, $2, $3, $4)
            """,
            document_id,
            chunk,
            i,
            len(chunk.split())
        )

    # 🔴 4. Update document → complete
    await conn.execute(
        """
        UPDATE documents
        SET status='complete', chunk_count=$1
        WHERE id=$2
        """,
        len(chunks),
        document_id
    )

    await conn.close()

    print(f"Chunks created: {len(chunks)}")
    print(f"Document {document_id} completed")


# 🔹 Worker config
class WorkerSettings:
    functions = [ingest_job]
    redis_settings = RedisSettings(
        host="localhost",
        port=6379,
        password="redis123"
    )
    