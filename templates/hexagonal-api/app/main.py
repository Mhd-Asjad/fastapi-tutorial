from fastapi import FastAPI

from app.adapters.http_api import build_router
from app.adapters.memory_note_store import MemoryNoteStore
from app.use_cases.create_note import CreateNote

store = MemoryNoteStore()
create_note = CreateNote(store)

app = FastAPI(title="Hexagonal API Template")
app.include_router(build_router(create_note))
