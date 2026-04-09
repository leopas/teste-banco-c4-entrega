from fastapi import APIRouter, Request, status
from fastapi.responses import JSONResponse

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
def metrics(request: Request) -> dict[str, int]:
    container = request.app.state.container
    return {
        "total_lancamentos": len(container.lancamento_repository.list_all()),
        "total_auditorias": len(container.auditoria_repository.list_all()),
    }
