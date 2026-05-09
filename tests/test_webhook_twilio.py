import pytest
from httpx import ASGITransport, AsyncClient
from twilio.request_validator import RequestValidator

from app.config import settings
from app.main import app
from app.queue.client import get_arq

WEBHOOK_PATH = "/webhook/twilio"
TEST_BASE_URL = "http://test"


class FakeArq:
    def __init__(self) -> None:
        self.enqueued: list[tuple[str, tuple, dict]] = []

    async def enqueue_job(self, name: str, *args, **kwargs) -> None:
        self.enqueued.append((name, args, kwargs))


@pytest.fixture
def fake_arq():
    fake = FakeArq()
    app.dependency_overrides[get_arq] = lambda: fake
    yield fake
    app.dependency_overrides.clear()


def _sign(url: str, params: dict[str, str]) -> str:
    return RequestValidator(settings.twilio_auth_token).compute_signature(url, params)


async def test_webhook_rejects_invalid_signature(fake_arq: FakeArq):
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url=TEST_BASE_URL) as client:
        response = await client.post(
            WEBHOOK_PATH,
            data={"MessageSid": "SM123", "From": "whatsapp:+15551234567", "Body": "hi"},
            headers={"X-Twilio-Signature": "definitely-not-a-valid-signature"},
        )
    assert response.status_code == 403
    assert fake_arq.enqueued == []


async def test_webhook_accepts_valid_signature_and_enqueues(fake_arq: FakeArq):
    params = {
        "MessageSid": "SM123",
        "From": "whatsapp:+15551234567",
        "To": "whatsapp:+14155238886",
        "Body": "hello world",
    }
    signature = _sign(TEST_BASE_URL + WEBHOOK_PATH, params)

    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url=TEST_BASE_URL) as client:
        response = await client.post(
            WEBHOOK_PATH, data=params, headers={"X-Twilio-Signature": signature}
        )

    assert response.status_code == 200
    assert "<Response/>" in response.text
    assert len(fake_arq.enqueued) == 1
    name, args, _ = fake_arq.enqueued[0]
    assert name == "process_inbound"
    assert args[0]["MessageSid"] == "SM123"
    assert args[0]["Body"] == "hello world"


async def test_webhook_skips_enqueue_when_message_sid_missing(fake_arq: FakeArq):
    params = {"From": "whatsapp:+15551234567", "Body": "no sid"}
    signature = _sign(TEST_BASE_URL + WEBHOOK_PATH, params)

    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url=TEST_BASE_URL) as client:
        response = await client.post(
            WEBHOOK_PATH, data=params, headers={"X-Twilio-Signature": signature}
        )

    assert response.status_code == 200
    assert fake_arq.enqueued == []
