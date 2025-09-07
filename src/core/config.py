from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=(".env", "env"), env_file_encoding="utf-8", extra="ignore")

    # App
    ENV: str = Field(default="development")
    APP_PORT: int = Field(default=8000)

    # DB
    DB_USER: str = Field(default="app")
    DB_PASSWORD: str = Field(default="app")
    DB_NAME: str = Field(default="appdb")
    DB_HOST: str = Field(default="db")
    DB_PORT: int = Field(default=5432)
    DATABASE_URL: str | None = None

    # JWT
    SECRET_KEY: str = Field(default="CHANGE_ME_SUPER_SECRET")
    ALGORITHM: str = Field(default="HS256")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = Field(default=15)
    REFRESH_TOKEN_EXPIRE_MINUTES: int = Field(default=60 * 24 * 30)

    # Logging
    LOG_LEVEL: str = Field(default="INFO")

    @property
    def database_url(self) -> str:
        if self.DATABASE_URL:
            return self.DATABASE_URL
        return (
            f"postgresql+asyncpg://{self.DB_USER}:{self.DB_PASSWORD}"
            f"@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"
        )


settings = Settings()
