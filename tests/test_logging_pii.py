from app.logging_config import _scrub_pii


def test_scrub_pii_redacts_known_fields():
    event = {"phone_number": "+15551234567", "body": "hello world", "level": "info"}
    out = _scrub_pii(None, "info", dict(event))
    assert out["phone_number"] == "[REDACTED]"
    assert out["body"] == "[REDACTED]"
    assert out["level"] == "info"


def test_scrub_pii_redacts_phone_in_free_text():
    event = {"event": "customer called from +15551234567 about booking"}
    out = _scrub_pii(None, "info", dict(event))
    assert "+15551234567" not in out["event"]
    assert "[PHONE]" in out["event"]
