from fastapi import FastAPI

from app.api.routes import items

app = FastAPI(title="Layered API Template")
app.include_router(items.router, prefix="/items", tags=["items"])


@app.get("/health")
async def health() -> dict:
    return {"status": "ok"}
