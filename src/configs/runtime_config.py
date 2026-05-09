from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class RuntimeConfig(BaseSettings):
    """
    Central runtime configuration.
    Loaded automatically from environment variables and .env file.
    """

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

    # =========================
    # Application
    # =========================
    APP_NAME: str = Field(default="Movie Watchlist API")
    APP_VERSION: str = Field(default="1.0.0")
    APP_ENV: str = Field(default="development")

    DEBUG: bool = Field(default=True)

    HOST: str = Field(default="0.0.0.0")
    PORT: int = Field(default=8000)

    # =========================
    # Database
    # =========================
    DATABASE_URL: str

    # =========================
    # JWT
    # =========================
    JWT_SECRET: str
    JWT_ALGORITHM: str = Field(default="HS256")
    JWT_EXPIRE_MINUTES: int = Field(default=60)
    JWT_EXPIRE_REFRESH_TOKEN_DAYS: int = Field(default=7)

    # =========================
    # Redis
    # =========================
    REDIS_URL: str


@lru_cache
def get_runtime_config() -> RuntimeConfig:
    """
    Cached singleton config loader.
    """

    return RuntimeConfig()