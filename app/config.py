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

    meta_app_id: str = ""
    meta_app_secret: str = ""
    meta_verify_token: str = ""
    meta_access_token: str = ""
    meta_whatsapp_phone_number_id: str = ""
    meta_business_account_id: str = ""

    openai_api_key: str = ""
    openai_model: str = "gpt-4o"
    openai_daily_budget_usd: float = 20.0

    google_calendar_credentials_path: str = "./google_credentials.json"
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
