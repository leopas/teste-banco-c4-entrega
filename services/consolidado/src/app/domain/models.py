from __future__ import annotations

from dataclasses import dataclass, replace
from datetime import date, datetime, timezone
from decimal import Decimal
from enum import StrEnum


class Natureza(StrEnum):
    DEBITO = "DEBITO"
    CREDITO = "CREDITO"


@dataclass(frozen=True)
class LancamentoRegistrado:
    id: str
    business_date: date
    tipo_lancamento_id: str
    natureza: Natureza
    valor: Decimal
    descricao: str
    filial_id: str
    usuario_id: str
    status: str
    idempotency_key: str
    correlation_id: str
    created_at: datetime


@dataclass(frozen=True)
class ConsolidadoDiario:
    business_date: date
    filial_id: str | None
    total_creditos: Decimal
    total_debitos: Decimal
    saldo: Decimal
    quantidade_lancamentos: int
    updated_at: datetime


@dataclass(frozen=True)
class ConsolidadoMetricas:
    eventos_processados: int = 0
    eventos_duplicados: int = 0
    cache_hits: int = 0
    cache_misses: int = 0


def utcnow() -> datetime:
    return datetime.now(timezone.utc)


def consolidado_vazio(*, business_date: date, filial_id: str | None) -> ConsolidadoDiario:
    now = utcnow()
    return ConsolidadoDiario(
        business_date=business_date,
        filial_id=filial_id,
        total_creditos=Decimal("0"),
        total_debitos=Decimal("0"),
        saldo=Decimal("0"),
        quantidade_lancamentos=0,
        updated_at=now,
    )


def aplicar_lancamento(
    consolidado: ConsolidadoDiario,
    lancamento: LancamentoRegistrado,
) -> ConsolidadoDiario:
    total_creditos = consolidado.total_creditos
    total_debitos = consolidado.total_debitos
    saldo = consolidado.saldo

    if lancamento.natureza is Natureza.CREDITO:
        total_creditos += lancamento.valor
        saldo += lancamento.valor
    else:
        total_debitos += lancamento.valor
        saldo -= lancamento.valor

    return replace(
        consolidado,
        total_creditos=total_creditos,
        total_debitos=total_debitos,
        saldo=saldo,
        quantidade_lancamentos=consolidado.quantidade_lancamentos + 1,
        updated_at=utcnow(),
    )
