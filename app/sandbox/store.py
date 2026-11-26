"""In-memory store shared by sandbox demos (resettable)."""

from __future__ import annotations

import secrets
import threading
from datetime import datetime, timezone
from typing import Any


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


class SandboxStore:
    def __init__(self) -> None:
        self._lock = threading.Lock()
        self.reset()

    def reset(self) -> None:
        with self._lock:
            self.notes: dict[str, dict[str, Any]] = {}
            self.tokens: dict[str, dict[str, Any]] = {
                "student-token": {"id": "u_student", "role": "student", "name": "Alex"},
                "admin-token": {"id": "u_admin", "role": "admin", "name": "Sam"},
            }
            self.products: dict[str, dict[str, Any]] = {
                "KB-01": {"sku": "KB-01", "name": "Keyboard", "price": 79.0, "stock": 5},
                "MS-02": {"sku": "MS-02", "name": "Mouse", "price": 29.0, "stock": 12},
            }
            self.orders: list[dict[str, Any]] = []
            self.events: list[dict[str, Any]] = []

    def add_note(self, title: str, body: str) -> dict[str, Any]:
        with self._lock:
            note_id = f"note_{secrets.token_hex(4)}"
            note = {
                "id": note_id,
                "title": title,
                "body": body,
                "created_at": _now(),
            }
            self.notes[note_id] = note
            return note

    def list_notes(self) -> list[dict[str, Any]]:
        with self._lock:
            return list(self.notes.values())

    def get_note(self, note_id: str) -> dict[str, Any] | None:
        with self._lock:
            return self.notes.get(note_id)

    def delete_note(self, note_id: str) -> bool:
        with self._lock:
            return self.notes.pop(note_id, None) is not None

    def resolve_token(self, token: str) -> dict[str, Any] | None:
        with self._lock:
            return self.tokens.get(token)

    def get_product(self, sku: str) -> dict[str, Any] | None:
        with self._lock:
            product = self.products.get(sku)
            return dict(product) if product else None

    def place_order(self, sku: str, qty: int) -> dict[str, Any]:
        with self._lock:
            product = self.products.get(sku)
            if not product:
                raise KeyError(sku)
            if product["stock"] < qty:
                raise ValueError("insufficient stock")
            product["stock"] -= qty
            order = {
                "id": f"ord_{secrets.token_hex(4)}",
                "sku": sku,
                "qty": qty,
                "total": round(product["price"] * qty, 2),
                "created_at": _now(),
            }
            self.orders.append(order)
            return order

    def push_event(self, layer: str, message: str, data: dict[str, Any] | None = None) -> None:
        with self._lock:
            self.events.append(
                {
                    "ts": _now(),
                    "layer": layer,
                    "message": message,
                    "data": data or {},
                }
            )

    def drain_events(self) -> list[dict[str, Any]]:
        with self._lock:
            events = list(self.events)
            self.events.clear()
            return events


store = SandboxStore()
