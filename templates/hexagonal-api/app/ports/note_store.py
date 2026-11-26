from typing import Protocol

from app.domain.note import Note


class NoteStore(Protocol):
    async def save(self, note: Note) -> Note: ...

    async def list(self) -> list[Note]: ...
