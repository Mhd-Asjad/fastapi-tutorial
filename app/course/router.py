from fastapi import APIRouter, HTTPException

from app.course.lessons import get_lesson, get_modules, get_roadmap

router = APIRouter()


@router.get("/modules")
async def list_modules() -> dict:
    return {"modules": get_modules()}


@router.get("/roadmap")
async def roadmap() -> dict:
    """ZERO → HERO stage map matching the course infographic."""
    return get_roadmap()


@router.get("/lessons/{lesson_id}")
async def read_lesson(lesson_id: str) -> dict:
    lesson = get_lesson(lesson_id)
    if not lesson:
        raise HTTPException(status_code=404, detail=f"Lesson '{lesson_id}' not found")
    return lesson
