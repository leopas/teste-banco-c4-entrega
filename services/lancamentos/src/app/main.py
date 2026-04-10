import json
import logging
from time import perf_counter
from uuid import uuid4

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from starlette.middleware.base import BaseHTTPMiddleware

from app.api.dependencies import bootstrap_infra, build_container, readiness_snapshot
from app.api.routes.auth import router as auth_router
from app.api.routes.health import router as health_router
from app.api.routes.lancamentos import router as lancamentos_router
from app.api.routes.tipos import router as tipos_router
from app.observability import (
    lancamentos_http_request_duration_seconds,
    lancamentos_http_requests_total,
)

logger = logging.getLogger("svc-lancamentos")
logging.basicConfig(level=logging.INFO)


class CorrelationIdMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        correlation_id = request.headers.get("x-correlation-id", str(uuid4()))
        request.state.correlation_id = correlation_id
        route = request.url.path
        timer = perf_counter()
        response = await call_next(request)
        elapsed = perf_counter() - timer
        lancamentos_http_requests_total.labels(
            method=request.method,
            route=route,
            status_code=str(response.status_code),
        ).inc()
        lancamentos_http_request_duration_seconds.labels(
            method=request.method,
            route=route,
        ).observe(elapsed)
        response.headers["X-Correlation-Id"] = correlation_id
        logger.info(
            json.dumps(
                {
                    "service": "svc-lancamentos",
                    "path": request.url.path,
                    "method": request.method,
                    "correlation_id": correlation_id,
                    "status_code": response.status_code,
                }
            )
        )
        return response


def create_app() -> FastAPI:
    app = FastAPI(title="svc-lancamentos", version="0.1.0")
    app.state.container = build_container()
    bootstrap_infra(app.state.container)
    app.state.readiness = lambda: readiness_snapshot(app.state.container)
    app.add_middleware(CorrelationIdMiddleware)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=[
            "http://localhost:3000",
            "http://127.0.0.1:3000",
            "http://localhost:3300",
            "http://127.0.0.1:3300",
        ],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    app.include_router(health_router)
    app.include_router(auth_router, prefix="/api")
    app.include_router(lancamentos_router, prefix="/api")
    app.include_router(tipos_router, prefix="/api")
    return app


app = create_app()
