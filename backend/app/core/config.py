"""
StoreStash — Application Configuration
Uses pydantic-settings for type-safe environment variable parsing.
"""

import secrets
import sys
from functools import lru_cache
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    # App
    app_name: str = "StoreStash"
    app_version: str = "0.12.0-dev"
    debug: bool = False
    log_level: str = "info"

    # Database
    database_url: str = "postgresql+asyncpg://storestash:changeme@db:5432/storestash"

    # Seed — populate default locations on first start
    seed_default_data: bool = True

    # Demo — populate with sample products, stock entries, and log data
    demo_mode: bool = False

    # Security — no default! Must be set via env or .env file.
    secret_key: str = ""
    access_token_expire_minutes: int = 60 * 24 * 7  # 7 days

    # Auth
    auth_enabled: bool = True
    auth_pepper: str = ""  # Optional server-side pepper for password hashing
    kiosk_enabled: bool = False

    # CORS — explicit origins only, no wildcards in production
    cors_origins: str = "http://localhost:3000"

    # API
    api_v1_prefix: str = "/api/v1"

    @property
    def cors_origins_list(self) -> list[str]:
        origins = [origin.strip() for origin in self.cors_origins.split(",")]
        # Strip wildcard in non-debug mode
        if not self.debug:
            origins = [o for o in origins if o != "*"]
        return origins if origins else ["http://localhost:3000"]

    def validate_production_settings(self) -> None:
        """Validate critical settings. Called on startup."""
        if not self.secret_key or self.secret_key == "dev-secret-change-in-production":
            if self.debug:
                # Auto-generate for dev convenience, warn loudly
                self.secret_key = secrets.token_urlsafe(32)
                print(
                    "⚠️  WARNING: SECRET_KEY not set — generated random key. "
                    "Sessions will not survive restarts. "
                    "Set SECRET_KEY in .env for production!",
                    file=sys.stderr,
                )
            else:
                print(
                    "❌ FATAL: SECRET_KEY is not set. "
                    "Set SECRET_KEY in your .env file or environment. "
                    "Refusing to start in production without a secret key.",
                    file=sys.stderr,
                )
                sys.exit(1)

    model_config = {"env_file": ".env", "env_file_encoding": "utf-8"}


@lru_cache
def get_settings() -> Settings:
    settings = Settings()
    settings.validate_production_settings()
    return settings
