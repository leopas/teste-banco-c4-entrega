from fastapi import APIRouter, Request, Response, status
from fastapi.responses import JSONResponse
from prometheus_client import CONTENT_TYPE_LATEST, generate_latest

router = APIRouter(tags=["health"])


@router.get("/health")
def healthcheck() -> dict[str, str]:
    return {"status": "ok", "service": "svc-lancamentos"}


@router.get("/ready")
def readiness(request: Request) -> JSONResponse:
    snapshot = request.app.state.readiness()
    is_ready = all(snapshot.values())
    payload = {"status": "ready" if is_ready else "degraded", "checks": snapshot}
    return JSONResponse(
        status_code=status.HTTP_200_OK if is_ready else status.HTTP_503_SERVICE_UNAVAILABLE,
        content=payload,
    )


@router.get("/metrics")
def metrics() -> Response:
    return Response(content=generate_latest(), media_type=CONTENT_TYPE_LATEST)
