from pydantic_settings import BaseSettings, SettingsConfigDict
from pathlib import Path

ENV_FILE = Path(__file__).resolve().parent.parent.parent / ".env"

class Settings(BaseSettings):
    APP_NAME: str
    APP_VERSION: str

    MAX_FILE_SIZE_MB: int

    model_config = SettingsConfigDict(env_file=ENV_FILE, extra="ignore")


def get_settings():
    return Settings()  #type: ignore
