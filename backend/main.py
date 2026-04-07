from fastapi import FastAPI
from contextlib import asynccontextmanager
from backend.db.pool import create_pool, close_pool
from backend.db.health import check_postgres, check_redis, check_mlflow

@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_pool()
    yield
    await close_pool()

app = FastAPI(lifespan=lifespan)

@app.get("/health")
async def health():
    return {
        "status": "ok",
        "checks": {
            "postgres": await check_postgres(),
            "redis": await check_redis(),
            "mlflow": await check_mlflow()
        }
    }

@app.get("/")
async def root():
    return {"message": "NeuroFlow API running"}