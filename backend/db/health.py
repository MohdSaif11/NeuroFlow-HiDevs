from backend.db.pool import pool
import redis.asyncio as redis
from backend.config import settings

async def check_postgres():
    try:
        async with pool.acquire() as conn:
            await conn.execute("SELECT 1")
        return True
    except:
        return False

async def check_redis():
    try:
        r = redis.from_url(settings.redis_url)
        await r.ping()
        return True
    except:
        return False

async def check_mlflow():
    import httpx
    try:
        res = await httpx.AsyncClient().get(settings.mlflow_url)
        return res.status_code == 200
    except:
        return False