from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.use_cases.create_note import CreateNote

router = APIRouter()


class NoteIn(BaseModel):
    title: str = Field(min_length=1)
    body: str = ""


def build_router(create_note: CreateNote) -> APIRouter:
    @router.post("/notes", status_code=201)
    async def create(payload: NoteIn) -> dict:
        try:
            note = await create_note(payload.title, payload.body)
        except ValueError as exc:
            raise HTTPException(400, detail=str(exc)) from exc
        return {"id": note.id, "title": note.title, "body": note.body}

    return router
