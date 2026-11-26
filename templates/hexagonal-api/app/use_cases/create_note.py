from app.domain.note import Note
from app.ports.note_store import NoteStore


class CreateNote:
    def __init__(self, store: NoteStore) -> None:
        self.store = store

    async def __call__(self, title: str, body: str) -> Note:
        note = Note.new(title=title, body=body)
        return await self.store.save(note)
