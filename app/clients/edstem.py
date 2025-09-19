from functools import lru_cache
from typing import Any
from httpx import Timeout, Limits, AsyncClient
from pydantic import TypeAdapter
import logging

from app.config.config import EdStemClientConfig
from app.schema.edstem.courses import CoursesResponse
from app.schema.edstem.lessons import LessonsResponse, LessonResponse

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@lru_cache(maxsize=128)
def _adapter_for(tp: Any) -> TypeAdapter:
    return TypeAdapter(tp)


class EdStemClient:
    def __init__(self, edstem_client: AsyncClient):
        self.edstem_client = edstem_client

    async def _get(self, path: str, out: Any) -> Any:
        resp = await self.edstem_client.get(path)
        resp.raise_for_status()
        data = resp.json()
        return _adapter_for(out).validate_python(data)

    async def fetch_courses(self) -> CoursesResponse:
        return await self._get("/api/user", CoursesResponse)

    async def fetch_lessons(self, course_id: int) -> LessonsResponse:
        return await self._get(f"/api/courses/{course_id}/lessons", LessonsResponse)

    async def fetch_lesson(self, lesson_id: int) -> LessonResponse:
        return await self._get(f"/api/lessons/{lesson_id}", LessonResponse)

    async def close(self):
        await self.edstem_client.aclose()

    @staticmethod
    def create(config: EdStemClientConfig) -> "EdStemClient":
        edstem_client = AsyncClient(
            base_url=config.edstem_base,
            headers={
                "Accept": "application/json",
                "Origin": config.edstem_origin,
                "Authorization": f"Bearer {config.api_token}",
            },
            timeout=Timeout(**config.timeout_config.__dict__),
            limits=Limits(**config.limits_config.__dict__),
            http2=True,
        )

        return EdStemClient(edstem_client=edstem_client)
