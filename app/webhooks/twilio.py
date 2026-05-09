from typing import Annotated

import structlog
from arq import ArqRedis
from fastapi import APIRouter, Depends, HTTPException, Request, Response
from twilio.request_validator import RequestValidator

from app.config import settings
from app.queue.client import get_arq

log = structlog.get_logger(__name__)

router = APIRouter(prefix="/webhook", tags=["webhook"])

EMPTY_TWIML = '<?xml version="1.0" encoding="UTF-8"?><Response/>'

ArqDep = Annotated[ArqRedis, Depends(get_arq)]


def _verify(url: str, params: dict[str, str], signature: str) -> bool:
    return RequestValidator(settings.twilio_auth_token).validate(url, params, signature)


@router.post("/twilio")
async def twilio_inbound(request: Request, arq: ArqDep) -> Response:
    form = await request.form()
    params: dict[str, str] = {k: str(v) for k, v in form.items()}

    signature = request.headers.get("X-Twilio-Signature", "")
    expected_url = settings.twilio_webhook_url or str(request.url)

    if not _verify(expected_url, params, signature):
        log.warning("twilio_signature_invalid", url=expected_url)
        raise HTTPException(status_code=403, detail="Invalid Twilio signature")

    sid = params.get("MessageSid")
    if sid:
        log.info("twilio_inbound_enqueued", sid=sid)
        await arq.enqueue_job("process_inbound", params)

    return Response(content=EMPTY_TWIML, media_type="application/xml")
