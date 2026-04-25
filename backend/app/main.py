"""FastAPI entry point for the analytics dashboard backend."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .routers import template, analytics

app = FastAPI(
    title="AI‑Powered Analytics Dashboard",
    version="1.0.0",
    docs_url="/docs",
)

# Allow any origin for development – tighten in production
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(template.router, prefix="/templates", tags=["templates"])
app.include_router(analytics.router, prefix="/analytics", tags=["analytics"])
