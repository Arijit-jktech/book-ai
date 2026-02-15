from pydantic_settings import BaseSettings
from pydantic import Field


class Settings(BaseSettings):
    DATABASE_URL: str = Field(
        ...,
        description="Async database URL",
        alias="DATABASE_URL",
    )

    SECRET_KEY: str = "super-secret-key-change-me"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    ADMIN_BOOTSTRAP_SECRET: str

    class Config:
        env_file = ".env"
        extra = "forbid"  # default, explicit for clarity


settings = Settings()
