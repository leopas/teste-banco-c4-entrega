from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from decimal import Decimal
from typing import Protocol

from app.domain.models import (
    AuditoriaLancamento,
    Lancamento,
    Perfil,
    TipoLancamento,
    TipoLancamentoPatch,
    TokenClaims,
    Usuario,
)


@dataclass(frozen=True)
class ActorContext:
    user_id: str
    filial_id: str
    perfil: Perfil


@dataclass(frozen=True)
class RegistrarLancamentoCommand:
    business_date: date
    tipo_lancamento_id: str
    valor: Decimal
    descricao: str
    filial_id: str | None = None
    idempotency_key: str | None = None
    correlation_id: str | None = None


@dataclass(frozen=True)
class LancamentoRegistradoEvent:
    id: str
    business_date: str
    tipo_lancamento_id: str
    natureza: str
    valor: str
    descricao: str
    filial_id: str
    usuario_id: str
    status: str
    idempotency_key: str
    correlation_id: str
    created_at: str


@dataclass(frozen=True)
class AutenticarUsuarioCommand:
    email: str
    senha: str


@dataclass(frozen=True)
class CriarTipoLancamentoCommand:
    nome: str
    natureza: str
    ativo: bool = True
    correlation_id: str | None = None


@dataclass(frozen=True)
class AtualizarTipoLancamentoCommand:
    tipo_lancamento_id: str
    patch: TipoLancamentoPatch
    correlation_id: str | None = None


@dataclass(frozen=True)
class ListarLancamentosQuery:
    business_date: date | None = None
    filial_id: str | None = None
    usuario_id: str | None = None


class TipoLancamentoRepositoryPort(Protocol):
    def get_by_id(self, tipo_lancamento_id: str) -> TipoLancamento | None:
        ...

    def list_all(self) -> list[TipoLancamento]:
        ...

    def add(self, tipo_lancamento: TipoLancamento) -> None:
        ...

    def update(self, tipo_lancamento: TipoLancamento) -> None:
        ...


class LancamentoRepositoryPort(Protocol):
    def add(self, lancamento: Lancamento) -> None:
        ...

    def list_all(self) -> list[Lancamento]:
        ...


class AuditoriaRepositoryPort(Protocol):
    def add(self, auditoria: AuditoriaLancamento) -> None:
        ...

    def list_all(self) -> list[AuditoriaLancamento]:
        ...


class EventPublisherPort(Protocol):
    def publish(self, event_name: str, payload: LancamentoRegistradoEvent) -> None:
        ...


class UsuarioRepositoryPort(Protocol):
    def authenticate(self, email: str, senha: str) -> Usuario | None:
        ...

    def get_by_id(self, user_id: str) -> Usuario | None:
        ...

    def list_all(self) -> list[Usuario]:
        ...


class AuthTokenServicePort(Protocol):
    def issue(self, usuario: Usuario) -> tuple[str, int]:
        ...

    def verify(self, token: str) -> TokenClaims:
        ...
