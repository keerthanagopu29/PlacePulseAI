from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "PlacePulse AI"
    APP_VERSION: str = "0.1.0"

    ENVIRONMENT: Literal["development", "production"] = "development"
    DEBUG: bool | None = None

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    @property
    def is_production(self) -> bool:
        return self.ENVIRONMENT == "production"

    @property
    def debug_mode(self) -> bool:
        if self.DEBUG is not None:
            return self.DEBUG

        return not self.is_production


settings = Settings()