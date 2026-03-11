from starlette.middleware.base import BaseHTTPMiddleware
from fastapi import Request
from fastapi.responses import JSONResponse
from datetime import datetime, timedelta

request_log = {}

class RateLimitMiddleware(BaseHTTPMiddleware):

    async def dispatch(self, request: Request, call_next):

        if request.method != "GET":
            return await call_next(request)

        client_ip = request.client.host
        now = datetime.utcnow()

        if client_ip not in request_log:
            request_log[client_ip] = []

        one_minute_ago = now - timedelta(minutes=1)

        request_log[client_ip] = [
            t for t in request_log[client_ip]
            if t > one_minute_ago
        ]

        if len(request_log[client_ip]) >= 5:
            return JSONResponse(
                status_code=429,
                content={"detail": "Rate limit exceeded. Try again later."}
            )

        request_log[client_ip].append(now)

        response = await call_next(request)
        return response