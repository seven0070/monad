"""
Authentication middleware for Monad API.
Validates X-MONAD-KEY header.
"""

import os
from fastapi import HTTPException, Request
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import JSONResponse


class AuthMiddleware(BaseHTTPMiddleware):
    """Middleware to validate API key."""

    async def dispatch(self, request: Request, call_next):
        # Skip auth for health check
        if request.url.path == "/health":
            return await call_next(request)

        api_key = request.headers.get("X-MONAD-KEY")
        expected_key = os.getenv("MONAD_API_KEY")

        if not api_key or api_key != expected_key:
            return JSONResponse(
                status_code=401,
                content={"error": "Invalid API key"}
            )

        response = await call_next(request)
        return response