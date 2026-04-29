import os
import uuid
import hashlib

from fastapi import APIRouter, UploadFile, File
from arq import create_pool
from arq.connections import RedisSettings
import asyncpg

router = APIRouter()

DATABASE_URL = "postgresql://neuroflow:neuroflow@localhost:5432/neuroflow"

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UPLOAD_DIR = os.path.join(BASE_DIR, "uploads")


def compute_hash(file_bytes):
    return hashlib.sha256(file_bytes).hexdigest()


@router.post("/ingest")
async def ingest(file: UploadFile = File(...)):
    os.makedirs(UPLOAD_DIR, exist_ok=True)

    # 🔹 Read file bytes ONCE
    file_bytes = await file.read()

    # 🔹 Compute hash
    content_hash = compute_hash(file_bytes)

    # 🔹 Connect DB
    conn = await asyncpg.connect(DATABASE_URL)

    # 🔹 Check duplicate
    existing = await conn.fetchrow(
        "SELECT id FROM documents WHERE content_hash = $1",
        content_hash
    )

    if existing:
        await conn.close()
        return {
            "document_id": str(existing["id"]),
            "status": "complete",
            "duplicate": True
        }

    # 🔹 New file → save
    file_id = str(uuid.uuid4())
    path = os.path.join(UPLOAD_DIR, f"{file_id}_{file.filename}")

    with open(path, "wb") as f:
        f.write(file_bytes)

    # 🔹 Insert into DB
    await conn.execute(
        """
        INSERT INTO documents (id, filename, source_type, content_hash, status)
        VALUES ($1, $2, $3, $4, $5)
        """,
        file_id,
        file.filename,
        "pdf",
        content_hash,
        "queued"
    )

    await conn.close()

    # 🔹 Enqueue job
    redis = await create_pool(
        RedisSettings(host="localhost", port=6379, password="redis123")
    )

    await redis.enqueue_job(
        "ingest_job",
        {
            "document_id": file_id,
            "file_path": path,
            "source_type": "pdf"
        }
    )

    return {
        "document_id": file_id,
        "status": "queued",
        "duplicate": False
    }
