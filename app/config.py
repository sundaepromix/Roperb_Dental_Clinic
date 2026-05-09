from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore", case_sensitive=False)

    env: str = "development"
    log_level: str = "INFO"
    session_secret: str = Field(min_length=32)

    database_url: str
    redis_url: str = "redis://localhost:6379/0"

    twilio_account_sid: str = ""
    twilio_auth_token: str = ""
    twilio_whatsapp_number: str = "whatsapp:+14155238886"
    twilio_webhook_url: str = ""

    openai_api_key: str = ""
    openai_model: str = "gpt-4o"
    openai_daily_budget_usd: float = 20.0

    google_calendar_credentials_path: str = "./secrets/google-calendar-credentials.json"
    google_calendar_id: str = "primary"

    slack_webhook_url: str = ""
    notify_email_from: str = ""
    notify_email_to: str = ""

    sentry_dsn: str = ""

    rate_limit_per_customer_per_minute: int = 10


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
