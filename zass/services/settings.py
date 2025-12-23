from functools import lru_cache

from zass.core.settings import Settings


@lru_cache
def get_settings() -> Settings:
    return Settings()
