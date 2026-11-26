"""
Live sandbox endpoints mapped to ZERO → HERO lessons.
"""

from __future__ import annotations

import time
from typing import Annotated, Any, Literal

from fastapi import APIRouter, Depends, Header, HTTPException, status
from pydantic import BaseModel, Field

from app.sandbox.store import store

router = APIRouter()


class NoteCreate(BaseModel):
    title: str = Field(min_length=1, max_length=120)
    body: str = Field(default="", max_length=4000)


class NoteOut(BaseModel):
    id: str
    title: str
    body: str
    created_at: str


class EngineIn(BaseModel):
    message: str = "spin the gears"


class CheckoutIn(BaseModel):
    sku: str = Field(min_length=1, max_length=32)
    qty: int = Field(ge=1, le=100)


class SchemaLabIn(BaseModel):
    sku: str = Field(min_length=1, max_length=32)
    qty: int = Field(ge=1, le=100)
    note: str | None = None


class CapstoneIn(BaseModel):
    title: str = Field(min_length=1, max_length=120)
    body: str = ""


@router.post("/reset")
async def reset_sandbox() -> dict:
    store.reset()
    return {"ok": True, "message": "Sandbox memory cleared"}


@router.get("/catalog")
async def sandbox_catalog() -> dict:
    return {
        "demos": [
            {"id": "client-sim", "path": "/api/sandbox/client-sim"},
            {"id": "network-trace", "path": "/api/sandbox/network-trace"},
            {"id": "http-cycle", "path": "/api/sandbox/http-cycle"},
            {"id": "api-waiter", "path": "/api/sandbox/api-waiter"},
            {"id": "engine-echo", "path": "/api/sandbox/engine-echo"},
            {"id": "auth-demo", "path": "/api/sandbox/auth/me"},
            {"id": "business-logic", "path": "/api/sandbox/business/checkout"},
            {"id": "vault-crud", "path": "/api/sandbox/vault/notes"},
            {"id": "schema-lab", "path": "/api/sandbox/schema-lab"},
            {"id": "health-probe", "path": "/api/sandbox/health"},
            {"id": "capstone-echo", "path": "/api/sandbox/capstone"},
        ]
    }


# ── 01 ZERO ─────────────────────────────────────────────────────────────────


@router.get("/client-sim")
async def client_sim() -> dict:
    return {
        "stage": "ZERO",
        "role": "server response to a client",
        "message": "You (the browser/app) started this request. The backend only answered.",
        "client_examples": ["browser fetch()", "mobile app", "curl", "another microservice"],
        "next": "Resolve where to connect → DNS / IP (network-trace)",
    }


@router.get("/network-trace")
async def network_trace(host: str = "127.0.0.1", port: int = 8000) -> dict:
    return {
        "stage": "ZERO",
        "question": "How do devices talk?",
        "path": [
            {"step": 1, "name": "Client", "detail": "App/browser wants a resource"},
            {
                "step": 2,
                "name": "DNS / address",
                "detail": f"Hostname/IP target: {host} (example prod IP: 48.29.2.23)",
            },
            {
                "step": 3,
                "name": "TCP connect",
                "detail": f"Open connection to {host}:{port}",
            },
            {
                "step": 4,
                "name": "TLS (if HTTPS)",
                "detail": "Encrypt the pipe before HTTP bytes move",
            },
            {
                "step": 5,
                "name": "HTTP to process",
                "detail": "Uvicorn/FastAPI accepts the request on that port",
            },
        ],
        "listening": {"host": host, "port": port, "framework": "FastAPI"},
    }


# ── 02 HTTP ─────────────────────────────────────────────────────────────────


@router.api_route("/http-cycle", methods=["GET", "POST", "PUT", "DELETE", "PATCH"])
async def http_cycle(method: str | None = None) -> dict:
    # Prefer explicit query for teaching; fall back is fine for direct calls
    used = (method or "GET").upper()
    status_for = {
        "GET": 200,
        "POST": 201,
        "PUT": 200,
        "PATCH": 200,
        "DELETE": 204,
    }
    pretend = status_for.get(used, 200)
    return {
        "stage": "HTTP",
        "request": {
            "method": used,
            "path": "/api/sandbox/http-cycle",
            "notes": "Methods express intent; path names the resource",
        },
        "response": {
            "typical_status": pretend,
            "body_formats": ["JSON (APIs)", "HTML (pages)", "empty (204)"],
            "example_json": {"ok": True, "echo_method": used},
        },
        "verbs": ["GET", "POST", "PUT", "PATCH", "DELETE"],
    }


@router.post("/api-waiter", status_code=201)
async def api_waiter(payload: NoteCreate) -> dict:
    ticket = store.add_note(payload.title, payload.body)
    return {
        "stage": "HTTP",
        "metaphor": "API Waiter",
        "ticket_taken": payload.model_dump(),
        "plate_returned": ticket,
        "narration": [
            "Waiter validates the order (Pydantic)",
            "Waiter asks kitchen/vault to prepare",
            "Waiter returns JSON plate with status 201",
        ],
    }


# ── 03 ENGINE ───────────────────────────────────────────────────────────────


@router.post("/engine-echo")
async def engine_echo(payload: EngineIn) -> dict:
    return {
        "stage": "ENGINE",
        "machine": "Python + FastAPI backend",
        "gears": {
            "authentication": "Is this user real?",
            "business_logic": "Is there stock? Is the pay correct?",
            "persistence_door": "repositories → vault",
        },
        "echo": payload.message,
        "languages_you_may_see": ["Python", "Node.js", "Java", "Go"],
        "this_course": "Python",
    }


async def get_current_user(
    authorization: Annotated[str | None, Header()] = None,
) -> dict[str, Any]:
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(401, detail="Missing Bearer token. Try: student-token or admin-token")
    token = authorization.removeprefix("Bearer ").strip()
    user = store.resolve_token(token)
    if not user:
        raise HTTPException(401, detail="Invalid token")
    return user


def require_role(*roles: str):
    async def _guard(user: dict = Depends(get_current_user)) -> dict:
        if user["role"] not in roles:
            raise HTTPException(403, detail=f"Needs one of roles: {list(roles)}")
        return user

    return _guard


@router.get("/auth/me")
async def auth_me(user: dict = Depends(get_current_user)) -> dict:
    return {
        "stage": "ENGINE",
        "question": "Is this user real?",
        "authenticated": True,
        "user": user,
    }


@router.get("/auth/admin")
async def auth_admin(user: dict = Depends(require_role("admin"))) -> dict:
    return {
        "stage": "ENGINE",
        "authorization": "passed",
        "message": "Admin gate passed",
        "user": user,
    }


@router.post("/business/checkout")
async def business_checkout(payload: CheckoutIn) -> dict:
    product = store.get_product(payload.sku)
    if not product:
        raise HTTPException(404, detail=f"Unknown SKU {payload.sku}")
    if product["stock"] < payload.qty:
        raise HTTPException(
            status_code=409,
            detail={
                "rule": "Is there stock?",
                "sku": payload.sku,
                "requested": payload.qty,
                "available": product["stock"],
            },
        )
    # Simplified “is the pay correct?” — server computes total, never trusts client totals
    order = store.place_order(payload.sku, payload.qty)
    return {
        "stage": "ENGINE",
        "rules_applied": [
            "Reject unknown SKU",
            "Reject qty > stock",
            "Price taken from vault, not from client",
        ],
        "order": order,
        "remaining_stock": store.get_product(payload.sku)["stock"],
    }


# ── 04 VAULT ────────────────────────────────────────────────────────────────


@router.get("/vault/notes")
async def vault_list() -> dict:
    items = store.list_notes()
    return {
        "stage": "VAULT",
        "backend": "InMemoryVault (swap for Postgres/Mongo in production)",
        "families": {"SQL": ["Postgres", "MySQL"], "NoSQL": ["Mongo"]},
        "count": len(items),
        "items": items,
    }


@router.post("/vault/notes", status_code=201)
async def vault_create(payload: NoteCreate) -> dict:
    note = store.add_note(payload.title, payload.body)
    return {
        "stage": "VAULT",
        "stored": note,
        "tip": "Same repository door can lead to SQL or NoSQL adapters.",
    }


@router.get("/notes", response_model=list[NoteOut])
async def list_notes() -> list[dict]:
    return store.list_notes()


@router.post("/notes", response_model=NoteOut, status_code=status.HTTP_201_CREATED)
async def create_note(payload: NoteCreate) -> dict:
    return store.add_note(payload.title, payload.body)


@router.post("/schema-lab")
async def schema_lab(payload: SchemaLabIn) -> dict:
    product = store.get_product(payload.sku)
    return {
        "stage": "VAULT",
        "http_dto_accepted": payload.model_dump(),
        "vault_row_example_sql": {
            "table": "order_lines",
            "columns": {
                "sku": "TEXT",
                "qty": "INTEGER",
                "note": "TEXT NULL",
            },
        },
        "vault_doc_example_nosql": {
            "collection": "order_lines",
            "document": payload.model_dump(),
        },
        "product_from_vault": product,
        "tip": "DTO schema ≠ DB schema — map deliberately.",
    }


# ── 05 HERO ─────────────────────────────────────────────────────────────────


@router.get("/health")
async def sandbox_health(deep: bool = False) -> dict:
    checks = {"process": "up", "sandbox_store": "up"}
    if deep:
        time.sleep(0.05)
        checks["database"] = "simulated-ok"
        checks["cache"] = "simulated-ok"
    return {
        "stage": "HERO",
        "status": "ok",
        "checks": checks,
        "hint": "Orchestrators (Compose/K8s/AWS) probe health before sending traffic.",
    }


@router.post("/capstone")
async def capstone(payload: CapstoneIn) -> dict:
    timeline: list[dict[str, Any]] = []

    def step(stage: str, layer: str, detail: str) -> None:
        timeline.append({"stage": stage, "layer": layer, "detail": detail})

    step("ZERO", "client", "User/agent starts request from browser or app")
    step("ZERO", "network", "DNS → IP → TCP/TLS → port 8000")
    step("HTTP", "waiter", "API receives method + path + JSON body")
    step("ENGINE", "auth", "Is this user real? (optional gate)")
    step("ENGINE", "business", "Apply rules before touching storage")
    if not payload.title.strip():
        raise HTTPException(400, detail="title required")
    note = store.add_note(payload.title.strip(), payload.body)
    step("VAULT", "repository", f"Persist note {note['id']}")
    step("HERO", "runtime", "Process runs in container/cloud with health + TLS")
    step("HTTP", "response", "Return JSON plate to the client")

    return {
        "result": note,
        "timeline": timeline,
        "roadmap": "ZERO → HTTP → ENGINE → VAULT → HERO",
        "takeaway": "Each stage owns one job. Don’t collapse them into a single file forever.",
    }
