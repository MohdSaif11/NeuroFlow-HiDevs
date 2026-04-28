FROM python:3.11-slim

WORKDIR /app

ENV PIP_DEFAULT_TIMEOUT=120
ENV PIP_DISABLE_PIP_VERSION_CHECK=1

COPY . .

RUN pip install --no-cache-dir \
    --retries 10 \
    --timeout 120 \
    -i https://pypi.org/simple \
    fastapi "uvicorn[standard]" asyncpg "redis[asyncio]" \
    pydantic-settings \
    opentelemetry-api opentelemetry-sdk \
    opentelemetry-instrumentation-fastapi \
    opentelemetry-exporter-otlp \
    prometheus-client python-dotenv

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
