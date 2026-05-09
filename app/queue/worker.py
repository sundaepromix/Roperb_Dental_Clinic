from typing import ClassVar

from arq.connections import RedisSettings

from app.config import settings
from app.logging_config import configure_logging
from app.queue.cron import cron_jobs


async def startup(_ctx: dict) -> None:
    configure_logging()


async def shutdown(_ctx: dict) -> None:
    pass


class WorkerSettings:
    redis_settings = RedisSettings.from_dsn(settings.redis_url)
    on_startup = startup
    on_shutdown = shutdown
    functions: ClassVar[list] = []
    cron_jobs = cron_jobs
