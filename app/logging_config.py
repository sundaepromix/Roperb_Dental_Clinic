import logging
import re

import structlog

from app.config import settings

_PHONE_RE = re.compile(r"\+?\d{7,15}")

PII_FIELDS: frozenset[str] = frozenset(
    {"phone_number", "phone", "from", "to", "wa_id", "body", "content", "message", "text"}
)


def _scrub_pii(_logger: object, _name: str, event_dict: dict) -> dict:
    for key, value in list(event_dict.items()):
        if key in PII_FIELDS and isinstance(value, str):
            event_dict[key] = "[REDACTED]"
        elif isinstance(value, str):
            event_dict[key] = _PHONE_RE.sub("[PHONE]", value)
    return event_dict


def configure_logging() -> None:
    level = getattr(logging, settings.log_level.upper(), logging.INFO)
    logging.basicConfig(level=level, format="%(message)s")

    renderer = (
        structlog.dev.ConsoleRenderer()
        if settings.env == "development"
        else structlog.processors.JSONRenderer()
    )

    structlog.configure(
        processors=[
            structlog.contextvars.merge_contextvars,
            structlog.processors.add_log_level,
            structlog.processors.TimeStamper(fmt="iso"),
            _scrub_pii,
            renderer,
        ],
        wrapper_class=structlog.make_filtering_bound_logger(level),
        cache_logger_on_first_use=True,
    )
