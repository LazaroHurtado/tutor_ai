from dataclasses import dataclass
from app.schema.kultra.caption_asset import CaptionAssetsResponse
from app.schema.kultra.service_info import ServiceInfo


@dataclass
class CaptionResponse:
    serviceInfo: ServiceInfo
    captionAssets: CaptionAssetsResponse
