import os

# Set required env vars before app imports so Settings() validates.
os.environ.setdefault("SESSION_SECRET", "x" * 32)
os.environ.setdefault(
    "DATABASE_URL", "postgresql+asyncpg://postgres:postgres@localhost:5432/whatsapp_bot_test"
)
os.environ.setdefault("ENV", "test")
os.environ.setdefault("TWILIO_ACCOUNT_SID", "ACtest_account_sid")
os.environ.setdefault("TWILIO_AUTH_TOKEN", "test_auth_token_for_signing")
os.environ.setdefault("TWILIO_WHATSAPP_NUMBER", "whatsapp:+14155238886")
