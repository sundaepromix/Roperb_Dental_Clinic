import asyncio
from functools import lru_cache

import structlog
from twilio.rest import Client

from app.config import settings

log = structlog.get_logger(__name__)


@lru_cache
def _client() -> Client:
    return Client(settings.twilio_account_sid, settings.twilio_auth_token)


async def send_text(*, to: str, body: str) -> str:
    """Send a WhatsApp text via Twilio. Returns the Twilio MessageSid.

    `to` must be in Twilio's WhatsApp format: `whatsapp:+15551234567`.
    """
    message = await asyncio.to_thread(
        _client().messages.create,
        from_=settings.twilio_whatsapp_number,
        to=to,
        body=body,
    )
    log.info("twilio_outbound_sent", sid=message.sid, to_status=message.status)
    return message.sid
