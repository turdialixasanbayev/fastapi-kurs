from pydantic_settings import BaseSettings, SettingsConfigDict

from functools import lru_cache

from .base import BASE_DIR


class Settings(BaseSettings):
    SECRET_KEY: str
    DEBUG: bool
    DATABASE_URL: str
    REDIS_URL: str

    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        env_file_encoding="utf-8",
    )


settings = Settings()


@lru_cache # maxsize parameter bor
async def get_settings() -> Settings:
    return Settings()
