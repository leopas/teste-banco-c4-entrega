from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime, timezone
from decimal import Decimal
from enum import StrEnum


class Natureza(StrEnum):
    DEBITO = "DEBITO"
    CREDITO = "CREDITO"


class Perfil(StrEnum):
    OPERADOR = "OPERADOR"
    SUPERVISOR = "SUPERVISOR"
    DONO = "DONO"


class StatusLancamento(StrEnum):
    REGISTRADO = "REGISTRADO"
    PROCESSADO = "PROCESSADO"
    FALHA_PROCESSAMENTO = "FALHA_PROCESSAMENTO"


@dataclass(frozen=True)
class TipoLancamento:
    id: str
    nome: str
    natureza: Natureza
    ativo: bool
    created_at: datetime


@dataclass(frozen=True)
class Usuario:
    id: str
    nome: str
    email: str
    perfil: Perfil
    filial_id: str
    ativo: bool = True


@dataclass(frozen=True)
class Filial:
    id: str
    nome: str
    codigo: str
    ativo: bool = True


@dataclass(frozen=True)
class Lancamento:
    id: str
    business_date: date
    tipo_lancamento_id: str
    natureza: Natureza
    valor: Decimal
    descricao: str
    filial_id: str
    usuario_id: str
    status: StatusLancamento
    idempotency_key: str
    correlation_id: str
    created_at: datetime


@dataclass(frozen=True)
class AuditoriaLancamento:
    id: str
    acao: str
    usuario_id: str
    filial_id: str
    timestamp: datetime
    correlation_id: str
    lancamento_id: str | None = None
    recurso: str = "LANCAMENTO"
    recurso_id: str | None = None


@dataclass(frozen=True)
class SessaoAutenticada:
    access_token: str
    expires_in: int
    usuario: Usuario


@dataclass(frozen=True)
class TipoLancamentoPatch:
    nome: str | None = None
    natureza: Natureza | None = None
    ativo: bool | None = None


@dataclass(frozen=True)
class TokenClaims:
    user_id: str
    email: str
    perfil: Perfil
    filial_id: str


def utcnow() -> datetime:
    return datetime.now(timezone.utc)
