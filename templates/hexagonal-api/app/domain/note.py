from __future__ import annotations

import secrets
from dataclasses import dataclass


@dataclass(frozen=True)
class Note:
    id: str
    title: str
    body: str

    @staticmethod
    def new(title: str, body: str) -> Note:
        clean = title.strip()
        if not clean:
            raise ValueError("title required")
        return Note(id=secrets.token_hex(6), title=clean, body=body)
