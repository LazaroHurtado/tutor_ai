from __future__ import annotations

import os
from functools import lru_cache
from typing import Literal
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

from app.config.edstem_config import EdStemClientConfig

from app.config.yml_source import YamlConfigSettingsSource
from app.config.kaltura_config import KalturaClientConfig


class Settings(BaseSettings):
    edstem_config: EdStemClientConfig = Field(default_factory=EdStemClientConfig)
    kaltura_config: KalturaClientConfig = Field(default_factory=KalturaClientConfig)

    environment: Literal["local", "dev", "staging", "prod"] = "local"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        # Allow nested overrides with env vars like: EDSTEM_CLIENT__TIMEOUT=2.5
        env_nested_delimiter="__",
        extra="ignore",
    )

    @classmethod
    def settings_customise_sources(
        cls,
        settings_cls,
        init_settings,
        env_settings,
        dotenv_settings,
        file_secret_settings,
    ):
        """
        Source priority (earlier overrides later):
          1) init_settings (Settings(...))
          2) env_settings (real environment variables)
          3) dotenv_settings (.env file)
          4) yaml_config (config.yaml by default, or CONFIG_YAML path)
          5) file_secret_settings (mounted secret files)
        """
        yaml_path = os.getenv("CONFIG_YAML", "config.yaml")
        yaml_config = YamlConfigSettingsSource(settings_cls, yaml_path)

        return (
            init_settings,
            env_settings,
            dotenv_settings,
            yaml_config,
            file_secret_settings,
        )


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
