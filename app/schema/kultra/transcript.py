from pydantic import BaseModel, ConfigDict
from typing import List


class CaptionContent(BaseModel):
    model_config = ConfigDict(extra="ignore")
    text: str


class CaptionEntry(BaseModel):
    startTime: int
    endTime: int
    content: List[CaptionContent]


class TranscriptResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")
    objects: List[CaptionEntry]

    def full_transcript(self) -> str:
        return " ".join(
            content.text for entry in self.objects for content in entry.content
        ).replace("\n", " ")
