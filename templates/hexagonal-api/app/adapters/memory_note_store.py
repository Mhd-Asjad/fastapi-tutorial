from app.domain.note import Note


class MemoryNoteStore:
    def __init__(self) -> None:
        self._items: dict[str, Note] = {}

    async def save(self, note: Note) -> Note:
        self._items[note.id] = note
        return note

    async def list(self) -> list[Note]:
        return list(self._items.values())
