from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    DB_USERNAME: str = Field(..., description="Username")
    PASSWORD: str = Field(..., description="Password")
    HOST: str = Field(..., description="Host")
    PORT: int = Field(..., description="Port")
    DATABASE: str = Field(..., description="Database name")
    DRIVERNAME: str = Field(..., description="The sql and Driver name")

    model_config = SettingsConfigDict(env_file=".env")


@lru_cache
def get_settings():
    return Settings() # type: ignore


settings = get_settings()
