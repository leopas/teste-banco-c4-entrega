from __future__ import annotations

from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, Field

from app.api.dependencies import ServiceContainer, get_actor_context, get_container
from app.application.use_cases import PermissaoNegadaError, TipoLancamentoNaoEncontradoError
from app.domain.models import Natureza, TipoLancamentoPatch
from app.domain.ports import (
    ActorContext,
    AtualizarTipoLancamentoCommand,
    CriarTipoLancamentoCommand,
)

router = APIRouter(prefix="/tipos-lancamento", tags=["tipos-lancamento"])


class TipoLancamentoResponse(BaseModel):
    id: str
    nome: str
    natureza: str
    ativo: bool
    created_at: datetime


class CriarTipoLancamentoRequest(BaseModel):
    nome: str = Field(min_length=3, max_length=100)
    natureza: Natureza
    ativo: bool = True
    correlation_id: str | None = None


class AtualizarTipoLancamentoRequest(BaseModel):
    nome: str | None = Field(default=None, min_length=3, max_length=100)
    natureza: Natureza | None = None
    ativo: bool | None = None
    correlation_id: str | None = None


@router.get("", response_model=list[TipoLancamentoResponse])
def listar_tipos(
    _actor: ActorContext = Depends(get_actor_context),
    container: ServiceContainer = Depends(get_container),
) -> list[TipoLancamentoResponse]:
    items = container.listar_tipos.execute()
    return [
        TipoLancamentoResponse(
            id=item.id,
            nome=item.nome,
            natureza=item.natureza.value,
            ativo=item.ativo,
            created_at=item.created_at,
        )
        for item in items
    ]


@router.post("", response_model=TipoLancamentoResponse, status_code=status.HTTP_201_CREATED)
def criar_tipo(
    payload: CriarTipoLancamentoRequest,
    actor: ActorContext = Depends(get_actor_context),
    container: ServiceContainer = Depends(get_container),
) -> TipoLancamentoResponse:
    try:
        item = container.criar_tipo.execute(
            command=CriarTipoLancamentoCommand(
                nome=payload.nome,
                natureza=payload.natureza.value,
                ativo=payload.ativo,
                correlation_id=payload.correlation_id,
            ),
            actor=actor,
        )
    except PermissaoNegadaError as exc:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=str(exc)) from exc

    return TipoLancamentoResponse(
        id=item.id,
        nome=item.nome,
        natureza=item.natureza.value,
        ativo=item.ativo,
        created_at=item.created_at,
    )


@router.patch("/{tipo_lancamento_id}", response_model=TipoLancamentoResponse)
def atualizar_tipo(
    tipo_lancamento_id: str,
    payload: AtualizarTipoLancamentoRequest,
    actor: ActorContext = Depends(get_actor_context),
    container: ServiceContainer = Depends(get_container),
) -> TipoLancamentoResponse:
    try:
        item = container.atualizar_tipo.execute(
            command=AtualizarTipoLancamentoCommand(
                tipo_lancamento_id=tipo_lancamento_id,
                patch=TipoLancamentoPatch(
                    nome=payload.nome,
                    natureza=payload.natureza,
                    ativo=payload.ativo,
                ),
                correlation_id=payload.correlation_id,
            ),
            actor=actor,
        )
    except PermissaoNegadaError as exc:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=str(exc)) from exc
    except TipoLancamentoNaoEncontradoError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc

    return TipoLancamentoResponse(
        id=item.id,
        nome=item.nome,
        natureza=item.natureza.value,
        ativo=item.ativo,
        created_at=item.created_at,
    )
