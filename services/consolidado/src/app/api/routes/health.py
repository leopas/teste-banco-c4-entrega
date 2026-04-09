from fastapi import APIRouter, Request, status
from fastapi.responses import JSONResponse

router = APIRouter(tags=["health"])


@router.get("/health")
def healthcheck() -> dict[str, str]:
    return {"status": "ok", "service": "svc-consolidado"}


@router.get("/ready")
def readiness(request: Request) -> JSONResponse:
    snapshot = request.app.state.readiness()
    is_ready = all(snapshot.values())
    return JSONResponse(
        status_code=status.HTTP_200_OK if is_ready else status.HTTP_503_SERVICE_UNAVAILABLE,
        content={"status": "ready" if is_ready else "degraded", "checks": snapshot},
    )
