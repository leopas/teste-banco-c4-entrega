from __future__ import annotations

from datetime import date, datetime
from decimal import Decimal

from fastapi import APIRouter, Depends, HTTPException, Query, status
from pydantic import BaseModel, Field

from app.api.dependencies import ServiceContainer, get_actor_context, get_container
from app.application.use_cases import (
    EscopoFilialInvalidoError,
    PermissaoNegadaError,
    TipoLancamentoInvalidoError,
)
from app.domain.ports import ActorContext, ListarLancamentosQuery, RegistrarLancamentoCommand

router = APIRouter(prefix="/lancamentos", tags=["lancamentos"])


class RegistrarLancamentoRequest(BaseModel):
    business_date: date
    tipo_lancamento_id: str = Field(min_length=1)
    valor: Decimal = Field(gt=0)
    descricao: str = Field(min_length=3, max_length=200)
    filial_id: str | None = None
    idempotency_key: str | None = None
    correlation_id: str | None = None


class RegistrarLancamentoResponse(BaseModel):
    id: str
    business_date: date
    tipo_lancamento_id: str
    natureza: str
    valor: Decimal
    descricao: str
    filial_id: str
    usuario_id: str
    status: str
    idempotency_key: str
    correlation_id: str
    created_at: datetime
    event_name: str
    event_published: bool


class LancamentoListadoResponse(BaseModel):
    id: str
    business_date: date
    tipo_lancamento_id: str
    natureza: str
    valor: Decimal
    descricao: str
    filial_id: str
    usuario_id: str
    status: str
    idempotency_key: str
    correlation_id: str
    created_at: datetime


@router.post("", response_model=RegistrarLancamentoResponse, status_code=status.HTTP_201_CREATED)
def registrar_lancamento(
    payload: RegistrarLancamentoRequest,
    actor: ActorContext = Depends(get_actor_context),
    container: ServiceContainer = Depends(get_container),
) -> RegistrarLancamentoResponse:
    use_case = container.registrar_lancamento
    command = RegistrarLancamentoCommand(
        business_date=payload.business_date,
        tipo_lancamento_id=payload.tipo_lancamento_id,
        valor=payload.valor,
        descricao=payload.descricao,
        filial_id=payload.filial_id,
        idempotency_key=payload.idempotency_key,
        correlation_id=payload.correlation_id,
    )
    try:
        result = use_case.execute(command=command, actor=actor)
    except TipoLancamentoInvalidoError as exc:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_CONTENT, detail=str(exc)) from exc
    except EscopoFilialInvalidoError as exc:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=str(exc)) from exc

    return RegistrarLancamentoResponse(
        id=result.lancamento.id,
        business_date=result.lancamento.business_date,
        tipo_lancamento_id=result.lancamento.tipo_lancamento_id,
        natureza=result.lancamento.natureza.value,
        valor=result.lancamento.valor,
        descricao=result.lancamento.descricao,
        filial_id=result.lancamento.filial_id,
        usuario_id=result.lancamento.usuario_id,
        status=result.lancamento.status.value,
        idempotency_key=result.lancamento.idempotency_key,
        correlation_id=result.lancamento.correlation_id,
        created_at=result.lancamento.created_at,
        event_name=result.event_name,
        event_published=result.event_published,
    )


@router.get("", response_model=list[LancamentoListadoResponse])
def listar_lancamentos(
    business_date: date | None = Query(default=None),
    filial_id: str | None = Query(default=None),
    usuario_id: str | None = Query(default=None),
    actor: ActorContext = Depends(get_actor_context),
    container: ServiceContainer = Depends(get_container),
) -> list[LancamentoListadoResponse]:
    try:
        items = container.listar_lancamentos.execute(
            actor=actor,
            query=ListarLancamentosQuery(
                business_date=business_date,
                filial_id=filial_id,
                usuario_id=usuario_id,
            ),
        )
    except PermissaoNegadaError as exc:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=str(exc)) from exc

    return [
        LancamentoListadoResponse(
            id=item.id,
            business_date=item.business_date,
            tipo_lancamento_id=item.tipo_lancamento_id,
            natureza=item.natureza.value,
            valor=item.valor,
            descricao=item.descricao,
            filial_id=item.filial_id,
            usuario_id=item.usuario_id,
            status=item.status.value,
            idempotency_key=item.idempotency_key,
            correlation_id=item.correlation_id,
            created_at=item.created_at,
        )
        for item in items
    ]
