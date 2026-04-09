from __future__ import annotations

from datetime import date, datetime
from decimal import Decimal

from fastapi import APIRouter, Depends, Request, status
from pydantic import BaseModel, Field

from app.api.dependencies import ServiceContainer
from app.domain.models import LancamentoRegistrado, Natureza
from app.domain.ports import ConsultaConsolidado

router = APIRouter(tags=["consolidado"])


class LancamentoRegistradoRequest(BaseModel):
    id: str
    business_date: date
    tipo_lancamento_id: str
    natureza: Natureza
    valor: Decimal = Field(gt=0)
    descricao: str
    filial_id: str
    usuario_id: str
    status: str
    idempotency_key: str
    correlation_id: str
    created_at: datetime


class ConsolidadoResponse(BaseModel):
    business_date: date
    filial_id: str | None
    total_creditos: Decimal
    total_debitos: Decimal
    saldo: Decimal
    quantidade_lancamentos: int
    updated_at: datetime


class EventoProcessadoResponse(BaseModel):
    processed: bool
    correlation_id: str


def get_container(request: Request) -> ServiceContainer:
    return request.app.state.container


@router.post("/internal/eventos/lancamentos", response_model=EventoProcessadoResponse, status_code=status.HTTP_202_ACCEPTED)
def processar_evento_lancamento(
    payload: LancamentoRegistradoRequest,
    container: ServiceContainer = Depends(get_container),
) -> EventoProcessadoResponse:
    result = container.processar_evento.execute(
        LancamentoRegistrado(
            id=payload.id,
            business_date=payload.business_date,
            tipo_lancamento_id=payload.tipo_lancamento_id,
            natureza=payload.natureza,
            valor=payload.valor,
            descricao=payload.descricao,
            filial_id=payload.filial_id,
            usuario_id=payload.usuario_id,
            status=payload.status,
            idempotency_key=payload.idempotency_key,
            correlation_id=payload.correlation_id,
            created_at=payload.created_at,
        )
    )
    return EventoProcessadoResponse(
        processed=result.processed,
        correlation_id=payload.correlation_id,
    )


@router.get("/consolidado", response_model=ConsolidadoResponse)
def consultar_consolidado_geral(
    business_date: date,
    container: ServiceContainer = Depends(get_container),
) -> ConsolidadoResponse:
    item = container.consultar_consolidado.execute(
        ConsultaConsolidado(business_date=business_date)
    )
    return ConsolidadoResponse(**item.__dict__)


@router.get("/consolidado/filiais/{filial_id}", response_model=ConsolidadoResponse)
def consultar_consolidado_por_filial(
    filial_id: str,
    business_date: date,
    container: ServiceContainer = Depends(get_container),
) -> ConsolidadoResponse:
    item = container.consultar_consolidado.execute(
        ConsultaConsolidado(business_date=business_date, filial_id=filial_id)
    )
    return ConsolidadoResponse(**item.__dict__)


@router.get("/consolidado/filiais", response_model=list[ConsolidadoResponse])
def listar_consolidado_por_filial(
    business_date: date,
    container: ServiceContainer = Depends(get_container),
) -> list[ConsolidadoResponse]:
    items = container.listar_por_filial.execute(business_date=business_date)
    return [ConsolidadoResponse(**item.__dict__) for item in items]


@router.get("/metrics")
def metrics(
    container: ServiceContainer = Depends(get_container),
) -> dict[str, int]:
    snapshot = container.metrics.snapshot()
    return {
        "eventos_processados": snapshot.eventos_processados,
        "eventos_duplicados": snapshot.eventos_duplicados,
        "cache_hits": snapshot.cache_hits,
        "cache_misses": snapshot.cache_misses,
    }
