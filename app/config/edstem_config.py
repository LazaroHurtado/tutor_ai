from __future__ import annotations

from httpx._config import UnsetType, UNSET
from typing import Optional
from pydantic import BaseModel, Field, HttpUrl
from pydantic_settings import SettingsConfigDict


class EdStemClientTimeoutConfig(BaseModel):
    timeout: float = 5.0
    connect: float = 2.0
    read: float | UnsetType = UNSET
    write: float | UnsetType = UNSET
    pool: float | UnsetType = UNSET

    model_config = SettingsConfigDict(
        extra="ignore",
        arbitrary_types_allowed=True,
    )


class EdStemClientLimitsConfig(BaseModel):
    max_keepalive_connections: int = 20
    max_connections: int = 20
    keepalive_expiry: Optional[float] = None


class EdStemClientConfig(BaseModel):
    edstem_base: HttpUrl = "https://us.edstem.org"
    edstem_origin: HttpUrl = "https://edstem.org"
    api_token: str = "missing-token"

    timeout_config: EdStemClientTimeoutConfig = Field(default_factory=EdStemClientTimeoutConfig)
    limits_config: EdStemClientLimitsConfig = Field(default_factory=EdStemClientLimitsConfig)
