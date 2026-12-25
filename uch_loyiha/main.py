from fastapi import FastAPI, Depends

from typing import Annotated

from core.settings import settings, get_settings, Settings

app = FastAPI(debug=settings.DEBUG)


"""
settings = Settings class instance
Settings = class
get_settings = lru cache function: return Settings instance
"""


@app.get("/")
async def root() -> dict:
    data = {"message": "Salom, FastAPI!"}

    return data


@app.get("/config")
async def get_config() -> dict:
    data = {
        "secret_key": settings.SECRET_KEY,
        "debug": settings.DEBUG,
        "database_url": settings.DATABASE_URL,
        "redis_url": settings.REDIS_URL,
    }

    return data

# LRU Cache


@app.get("/info")
async def get_lru_cache_info(settings: Annotated[Settings, Depends(get_settings)]) -> dict:
    data = {
        "secret_key": settings.SECRET_KEY,
        "debug": settings.DEBUG,
        "database_url": settings.DATABASE_URL,
        "redis_url": settings.REDIS_URL,
    }

    return data

# app.dependency_overrides(get_settings)
