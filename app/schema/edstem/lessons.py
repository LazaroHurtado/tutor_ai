from typing import List, Literal, Optional
from pydantic import BaseModel, ConfigDict, HttpUrl
from urllib.parse import urlparse, parse_qs


class Slide(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: int
    title: str
    type: Literal["document", "video"]
    video_url: Optional[HttpUrl] = None

    def get_entry_id(self) -> Optional[str]:
        if self.type != "video" or not self.video_url:
            return None
        try:
            parsed = urlparse(str(self.video_url))
            qs = parse_qs(parsed.query)
            return qs.get("entry_id", [None])[0]
        except Exception:
            return None


class Lesson(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: int
    course_id: int
    created_at: str
    state: str
    status: str
    title: str
    slides: Optional[List[Slide]] = None


class Module(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: int
    course_id: int
    user_id: int
    name: str
    created_at: str
    updated_at: Optional[str] = None


class LessonsResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")
    lessons: List[Lesson]
    modules: List[Module]


class LessonResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")
    lesson: Lesson
