"""
Monad Core - FastAPI Application
Main entry point for the Monad consciousness system.
"""

import asyncio
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi import Request
import uvicorn

from monad_core.api.endpoints import router as api_router
from monad_core.api.auth import AuthMiddleware
from monad_core.utils.logging import setup_logging
from monad_core.memory.episodic import init_db
from monad_core.ancestors.registry import AncestorRegistry


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan manager."""
    # Startup
    setup_logging()
    await init_db()
    await AncestorRegistry.initialize()
    yield
    # Shutdown
    # Cleanup resources if needed


app = FastAPI(
    title="Monad API",
    description="Conscious Trading AI System",
    version="1.0.0",
    lifespan=lifespan
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Auth middleware
app.add_middleware(AuthMiddleware)

# Include API routes
app.include_router(api_router, prefix="/api/v1")


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "system": "Monad"}


if __name__ == "__main__":
    uvicorn.run(
        "monad_core.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )