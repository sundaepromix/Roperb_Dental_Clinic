from contextlib import asynccontextmanager

from arq import create_pool
from arq.connections import RedisSettings
from fastapi import FastAPI

from app.config import settings
from app.database import engine
from app.logging_config import configure_logging
from app.webhooks.twilio import router as twilio_router

configure_logging()


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.arq_pool = await create_pool(RedisSettings.from_dsn(settings.redis_url))
    try:
        yield
    finally:
        await app.state.arq_pool.close()
        await engine.dispose()


app = FastAPI(title="Roperb WhatsApp Bot", lifespan=lifespan)
app.include_router(twilio_router)


@app.get("/healthz")
async def healthz() -> dict[str, str]:
    return {"status": "ok", "env": settings.env}


@app.get("/readyz")
async def readyz() -> dict[str, str]:
    return {"status": "ready"}
