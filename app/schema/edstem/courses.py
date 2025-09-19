from typing import List
from pydantic import BaseModel, ConfigDict


class Course(BaseModel):
    id: int
    code: str
    name: str
    year: str
    session: str
    status: str


class CourseItem(BaseModel):
    model_config = ConfigDict(extra="ignore")
    course: Course


class CoursesResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")
    courses: List[CourseItem]
