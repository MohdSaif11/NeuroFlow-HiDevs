from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    postgres_url: str = "postgresql://neuroflow:neuroflow123@localhost:5432/neuroflow"
    redis_url: str = "redis://:redis123@localhost:6379"
    mlflow_url: str = "http://localhost:5000"

settings = Settings()