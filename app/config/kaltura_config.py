from __future__ import annotations

from httpx._config import UnsetType, UNSET
from typing import Optional
from pydantic import BaseModel, Field, HttpUrl
from pydantic_settings import SettingsConfigDict


class KalturaClientTimeoutConfig(BaseModel):
    timeout: float = 5.0
    connect: float = 2.0
    read: float | UnsetType = UNSET
    write: float | UnsetType = UNSET
    pool: float | UnsetType = UNSET

    model_config = SettingsConfigDict(
        extra="ignore",
        arbitrary_types_allowed=True,
    )


class KalturaClientLimitsConfig(BaseModel):
    max_keepalive_connections: int = 20
    max_connections: int = 20
    keepalive_expiry: Optional[float] = None


class KalturaClientConfig(BaseModel):
    kaltura_base: HttpUrl = "https://www.kaltura.com/api_v3/index.php/"

    timeout_config: KalturaClientTimeoutConfig = Field(default_factory=KalturaClientTimeoutConfig)
    limits_config: KalturaClientLimitsConfig = Field(default_factory=KalturaClientLimitsConfig)
