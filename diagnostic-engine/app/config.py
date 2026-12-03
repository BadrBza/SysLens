from pydantic_settings import BaseSettings, SettingsConfigDict
from pathlib import Path


class Settings(BaseSettings):
    DATABASE_URL: str
    GOOGLE_API_KEY: str
    GEMMA_MODEL: str
    BASE_URL: str

    model_config = SettingsConfigDict(
        env_file=Path(__file__).resolve().parent.parent / ".env",
        env_file_encoding="utf-8",
        # permet d'ignorer les autres paramètres du .env 
        # (APP_NAME, APP_ENV, HOST, PORT ..)
        extra="ignore"
    )


settings = Settings()



