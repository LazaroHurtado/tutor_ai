from typing import Any
from httpx import Timeout, Limits, AsyncClient

from app.config.config import KalturaClientConfig
from app.schema.kultra.caption_asset import CaptionAssetsResponse
from app.schema.kultra.service_info import ServiceInfo
from app.schema.kultra.caption import CaptionResponse
from app.schema.kultra.transcript import TranscriptResponse


class KalturaClient:
    TRANSCRIPT_ENTRY_ID_PARAMS = "&".join(
        [
            "service=multirequest",
            "apiVersion=3.1",
            "expiry=86400",
            "clientTag=kwidget%3Av2.101",
            "format=1",
            "1:service=session",
            "1:action=startWidgetSession",
            "1:widgetId=_2019031",
            "2:ks=%7B1%3Aresult%3Aks%7D",
            "2:service=caption_captionasset",
            "2:action=list",
            "2:filter:entryIdEqual={video_entry_id}",
            "2:filter:statusEqual=2",
        ]
    )
    TRANSCRIPT_ENDPOINT = (
        "/service/caption_captionAsset/action/serveAsJson/captionAssetId/{entry_id}/.srt"
    )

    def __init__(self, kaltura_client: AsyncClient):
        self.kaltura_client = kaltura_client

    async def fetch_transcript_entry_id(self, video_entry_id: str) -> CaptionResponse:
        transcript_entry_id_params = KalturaClient.TRANSCRIPT_ENTRY_ID_PARAMS.format(
            video_entry_id=video_entry_id
        )
        response = await self.kaltura_client.get("", params=transcript_entry_id_params)
        response.raise_for_status()

        data = response.json()
        service_info = ServiceInfo.model_validate(data[0])
        caption_assets = CaptionAssetsResponse.model_validate(data[1])

        return CaptionResponse(
            serviceInfo=service_info,
            captionAssets=caption_assets,
        )

    async def fetch_transcript(self, entry_id: str) -> TranscriptResponse:
        response = await self.kaltura_client.get(
            KalturaClient.TRANSCRIPT_ENDPOINT.format(entry_id=entry_id)
        )
        response.raise_for_status()

        return TranscriptResponse.model_validate(response.json())

    async def close(self):
        await self.kaltura_client.aclose()

    @staticmethod
    def create(config: KalturaClientConfig) -> "KalturaClient":
        kaltura_client = AsyncClient(
            base_url=config.kaltura_base,
            headers={
                "Accept": "application/json",
            },
            timeout=Timeout(**config.timeout_config.__dict__),
            limits=Limits(**config.limits_config.__dict__),
            http2=True,
        )

        return KalturaClient(kaltura_client=kaltura_client)
