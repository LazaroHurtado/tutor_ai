from typing import List, Optional

from fastapi import Depends, APIRouter, Request, Path, HTTPException

from app.clients.edstem import EdStemClient
from app.clients.kaltura import KalturaClient
from app.schema.edstem.courses import CourseItem
from app.schema.edstem.lessons import Lesson, Slide


router = APIRouter(tags=["edstem"])


def get_edstem_client(request: Request) -> EdStemClient:
    return request.app.state.edstem_client


def get_kaltura_client(request: Request) -> KalturaClient:
    return request.app.state.kaltura_client


@router.get("/courses/all", summary="Fetch all courses", operation_id="get_courses")
async def all_courses(edstem: EdStemClient = Depends(get_edstem_client)) -> List[CourseItem]:
    response = await edstem.fetch_courses()
    return response.courses


@router.get(
    "/courses/{course_id}", summary="Fetch course lessons", operation_id="get_course_lessons"
)
async def course_lessons(
    course_id: int, edstem: EdStemClient = Depends(get_edstem_client)
) -> List[Lesson]:
    response = await edstem.fetch_lessons(course_id)
    return response.lessons


@router.get(
    "/lesson/{lesson_id}/slides", summary="Fetch lesson slides", operation_id="get_lesson_slides"
)
async def lesson_slides(
    lesson_id: int, edstem: EdStemClient = Depends(get_edstem_client)
) -> Optional[List[Slide]]:
    response = await edstem.fetch_lesson(lesson_id)
    return response.lesson.slides


@router.get(
    "/lessons/{lesson_id}/slides/{slide_id}/transcript",
    summary="Fetch lesson transcript",
    operation_id="get_lesson_transcript",
)
async def lesson_transcript(
    lesson_id: int = Path(..., description="The ID of the lesson"),
    slide_id: int = Path(..., description="The ID of the slide within the lesson"),
    edstem: EdStemClient = Depends(get_edstem_client),
    kaltura: KalturaClient = Depends(get_kaltura_client),
) -> str:
    response = await edstem.fetch_lesson(lesson_id)
    lesson = response.lesson
    if lesson.slides is None:
        raise HTTPException(status_code=404, detail="No slides found for this lesson")

    video_entry_id = None
    for slide in lesson.slides:
        if slide.id == slide_id:
            video_entry_id = slide.get_entry_id()
            break
    if video_entry_id is None:
        raise HTTPException(status_code=404, detail="Slide not found")

    transcript_entry_id = await kaltura.fetch_transcript_entry_id(video_entry_id)
    transcript = await kaltura.fetch_transcript(transcript_entry_id.captionAssets.objects[0].id)
    return transcript.full_transcript()
