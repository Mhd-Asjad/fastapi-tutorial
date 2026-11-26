from __future__ import annotations

import secrets
from typing import Any


class ItemRepository:
    """Swap this for SQLAlchemy / asyncpg later — keep the method names."""

    def __init__(self) -> None:
        self._rows: dict[str, dict[str, Any]] = {}

    async def create(self, name: str, description: str) -> dict[str, Any]:
        item_id = secrets.token_hex(6)
        row = {"id": item_id, "name": name, "description": description}
        self._rows[item_id] = row
        return row

    async def list(self) -> list[dict[str, Any]]:
        return list(self._rows.values())

    async def get(self, item_id: str) -> dict[str, Any] | None:
        return self._rows.get(item_id)
