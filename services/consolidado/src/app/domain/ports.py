from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from typing import Protocol

from app.domain.models import ConsolidadoDiario, ConsolidadoMetricas, LancamentoRegistrado


@dataclass(frozen=True)
class ConsultaConsolidado:
    business_date: date
    filial_id: str | None = None


class ConsolidadoRepositoryPort(Protocol):
    def get(self, business_date: date, filial_id: str | None) -> ConsolidadoDiario | None:
        ...

    def upsert(self, consolidado: ConsolidadoDiario) -> None:
        ...

    def list_by_date(self, business_date: date) -> list[ConsolidadoDiario]:
        ...


class ProcessedEventRepositoryPort(Protocol):
    def has(self, event_id: str) -> bool:
        ...

    def add(self, event_id: str) -> None:
        ...


class CachePort(Protocol):
    def get(self, key: str):
        ...

    def set(self, key: str, value) -> None:
        ...

    def invalidate_prefix(self, prefix: str) -> None:
        ...


class MetricsPort(Protocol):
    def increment_processed(self) -> None:
        ...

    def increment_duplicate(self) -> None:
        ...

    def increment_cache_hit(self) -> None:
        ...

    def increment_cache_miss(self) -> None:
        ...

    def snapshot(self) -> ConsolidadoMetricas:
        ...
