import os

# Set required env vars before app imports so Settings() validates.
os.environ.setdefault("SESSION_SECRET", "x" * 32)
os.environ.setdefault(
    "DATABASE_URL", "postgresql+asyncpg://postgres:postgres@localhost:5432/whatsapp_bot_test"
)
os.environ.setdefault("ENV", "test")
