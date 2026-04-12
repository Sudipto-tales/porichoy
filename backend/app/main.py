"""
Porichoy SAAS Backend — FastAPI Application
============================================
Start with:   uvicorn app.main:app --reload --port 8000
Docs:         http://localhost:8000/docs
"""

import os
import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import JSONResponse

from app.core.config import settings
from app.api.v1.router import api_router
from app.db.database import SessionLocal
from app.db.init_db import init_db

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


# ─── Lifespan: startup / shutdown ─────────────────────────────────────────────
@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info(f"🚀 Starting {settings.APP_NAME} v{settings.APP_VERSION} [{settings.APP_ENV}]")
    os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
    db = SessionLocal()
    try:
        init_db(db)
    finally:
        db.close()
    yield
    logger.info("🛑 Shutting down.")


# ─── App factory ──────────────────────────────────────────────────────────────
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="""
## Porichoy SAAS API

The **Porichoy API** lets you programmatically create, customize, and publish
professional resumes and portfolios using pre-built templates.

### Authentication

Two methods supported:

| Method | Header |
|---|---|
| **JWT (interactive)** | `Authorization: Bearer <token>` |
| **API Key (programmatic)** | `X-API-Key: pk_xxxxxxxx` |

Obtain a JWT via `POST /api/v1/auth/login`.
Generate API keys via `POST /api/v1/api-keys`.

### Versioning
All endpoints are under `/api/v1/`. Future breaking changes will use `/api/v2/`.
""",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
    lifespan=lifespan,
)


# ─── CORS ─────────────────────────────────────────────────────────────────────
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ─── Static file serving (uploads) ────────────────────────────────────────────
os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
app.mount("/uploads", StaticFiles(directory=settings.UPLOAD_DIR), name="uploads")


# ─── Routes ────────────────────────────────────────────────────────────────────
app.include_router(api_router)


# ─── Health check ─────────────────────────────────────────────────────────────
@app.get("/health", tags=["System"])
def health_check():
    """System health probe. Returns 200 if the app is running."""
    return {"status": "ok", "version": settings.APP_VERSION, "app": settings.APP_NAME}
