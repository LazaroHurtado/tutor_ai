from typing import List
from pydantic import BaseModel, ConfigDict


class ServiceInfo(BaseModel):
    model_config = ConfigDict(extra="ignore")
    partnerId: int
    ks: str
