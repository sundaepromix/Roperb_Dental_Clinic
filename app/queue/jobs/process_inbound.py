import structlog

from app.services.twilio_client import send_text

log = structlog.get_logger(__name__)


async def process_inbound(_ctx: dict, params: dict[str, str]) -> None:
    """Phase 2 echo handler: receive a Twilio inbound message and send back `echo: <body>`.

    Real persistence + intent routing land in Phase 3+.
    """
    sender = params.get("From", "")
    body = params.get("Body", "")
    sid = params.get("MessageSid", "")

    log.info("inbound_received", sid=sid)

    if not sender:
        log.warning("inbound_missing_sender", sid=sid)
        return

    reply = f"echo: {body}"
    sent_sid = await send_text(to=sender, body=reply)
    log.info("echo_sent", inbound_sid=sid, outbound_sid=sent_sid)
