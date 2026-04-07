import asyncpg
from backend.config import settings

pool = None

async def create_pool():
    global pool
    pool = await asyncpg.create_pool(settings.postgres_url)

async def close_pool():
    await pool.close()