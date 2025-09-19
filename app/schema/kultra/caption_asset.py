from typing import List
from pydantic import BaseModel, ConfigDict


class CaptionAsset(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str
    entryId: str
    partnerId: int
    createdAt: int
    updatedAt: int


class CaptionAssetsResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")
    objects: List[CaptionAsset]
    totalCount: int
