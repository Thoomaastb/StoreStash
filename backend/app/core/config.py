"""
StoreStash — Application Configuration
Uses pydantic-settings for type-safe environment variable parsing.
"""

from functools import lru_cache
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    # App
    app_name: str = "StoreStash"
    app_version: str = "0.3.0-dev"
    debug: bool = False
    log_level: str = "info"

    # Database
    database_url: str = "postgresql+asyncpg://storestash:changeme@db:5432/storestash"

    # Security
    secret_key: str = "dev-secret-change-in-production"
    access_token_expire_minutes: int = 60 * 24 * 7  # 7 days

    # CORS — accepts comma-separated origins, "*" for dev
    cors_origins: str = "http://localhost:3000,http://localhost:8000,*"

    # API
    api_v1_prefix: str = "/api/v1"

    @property
    def cors_origins_list(self) -> list[str]:
        return [origin.strip() for origin in self.cors_origins.split(",")]

    model_config = {"env_file": ".env", "env_file_encoding": "utf-8"}


@lru_cache
def get_settings() -> Settings:
    return Settings()
