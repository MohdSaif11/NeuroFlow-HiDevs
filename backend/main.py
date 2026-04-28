from fastapi import FastAPI
from contextlib import asynccontextmanager
import asyncpg
import redis.asyncio as redis
import httpx

from config import settings

app = FastAPI()

# Global connections
pg_pool = None
redis_client = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    global pg_pool, redis_client

    # Connect Postgres
    pg_pool = await asyncpg.create_pool(settings.postgres_url)

    # Connect Redis
    redis_client = redis.from_url(settings.redis_url)

    yield

    # Cleanup
    await pg_pool.close()
    await redis_client.close()


app.router.lifespan_context = lifespan


# ---------------- HEALTH CHECK ---------------- #

async def check_postgres():
    try:
        async with pg_pool.acquire() as conn:
            await conn.execute("SELECT 1")
        return True
    except:
        return False


async def check_redis():
    try:
        await redis_client.ping()
        return True
    except:
        return False


async def check_mlflow():
    try:
        async with httpx.AsyncClient() as client:
            res = await client.get(settings.MLFLOW_URL)
            return res.status_code == 200
    except:
        return False


@app.get("/health")
async def health():
    return {
        "status": "ok",
        "checks": {
            "postgres": await check_postgres(),
            "redis": await check_redis(),
            "mlflow": await check_mlflow(),
        },
    }
