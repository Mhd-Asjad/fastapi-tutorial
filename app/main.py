"""
Backend Development Course — interactive sandbox entrypoint.

Run:
    uvicorn app.main:app --reload --port 8000
Then open http://127.0.0.1:8000
"""

from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.course.router import router as course_router
from app.sandbox.router import router as sandbox_router

BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"

app = FastAPI(
    title="Backend Dev Course Sandbox",
    description=(
        "Interactive course covering Python for backends, "
        "architecture templates, and infrastructure patterns."
    ),
    version="1.0.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc",
)

app.include_router(course_router, prefix="/api/course", tags=["course"])
app.include_router(sandbox_router, prefix="/api/sandbox", tags=["sandbox"])

app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


@app.get("/", include_in_schema=False)
async def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.get("/health")
async def health() -> dict:
    return {"status": "ok", "module": "backend-course-sandbox"}


@app.middleware("http")
async def add_sandbox_headers(request: Request, call_next):
    response = await call_next(request)
    response.headers["X-Course-Sandbox"] = "backend-dev"
    return response
