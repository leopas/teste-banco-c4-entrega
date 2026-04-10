from __future__ import annotations

from dataclasses import dataclass
from time import perf_counter

from app.domain.models import (
    ConsolidadoDiario,
    LancamentoRegistrado,
    aplicar_lancamento,
    consolidado_vazio,
)
from app.domain.ports import (
    CachePort,
    ConsolidadoRepositoryPort,
    ConsultaConsolidado,
    MetricsPort,
    ProcessedEventRepositoryPort,
)
from app.observability import (
    consolidado_backlog_estimated,
    consolidado_cache_hits_total,
    consolidado_cache_misses_total,
    consolidado_event_processing_duration_seconds,
    consolidado_events_duplicate_total,
    consolidado_events_processed_total,
)


@dataclass(frozen=True)
class ProcessarEventoResult:
    processed: bool
    geral: ConsolidadoDiario
    filial: ConsolidadoDiario


def _cache_key(query: ConsultaConsolidado) -> str:
    filial = query.filial_id or "geral"
    return f"{query.business_date.isoformat()}:{filial}"


class ProcessarLancamentoRegistradoUseCase:
    def __init__(
        self,
        consolidado_repository: ConsolidadoRepositoryPort,
        processed_event_repository: ProcessedEventRepositoryPort,
        cache: CachePort,
        metrics: MetricsPort,
    ) -> None:
        self._consolidado_repository = consolidado_repository
        self._processed_event_repository = processed_event_repository
        self._cache = cache
        self._metrics = metrics

    def execute(self, event: LancamentoRegistrado) -> ProcessarEventoResult:
        timer = perf_counter()
        if self._processed_event_repository.has(event.id):
            self._metrics.increment_duplicate()
            consolidado_events_duplicate_total.inc()
            consolidado_backlog_estimated.set(0)
            geral = self._obter_ou_criar(event.business_date, None)
            filial = self._obter_ou_criar(event.business_date, event.filial_id)
            return ProcessarEventoResult(processed=False, geral=geral, filial=filial)

        geral = aplicar_lancamento(self._obter_ou_criar(event.business_date, None), event)
        filial = aplicar_lancamento(self._obter_ou_criar(event.business_date, event.filial_id), event)
        self._consolidado_repository.upsert(geral)
        self._consolidado_repository.upsert(filial)
        self._processed_event_repository.add(event.id)
        self._cache.invalidate_prefix(event.business_date.isoformat())
        self._metrics.increment_processed()
        consolidado_events_processed_total.inc()
        consolidado_event_processing_duration_seconds.observe(perf_counter() - timer)
        consolidado_backlog_estimated.set(0)
        return ProcessarEventoResult(processed=True, geral=geral, filial=filial)

    def _obter_ou_criar(self, business_date, filial_id):
        current = self._consolidado_repository.get(business_date, filial_id)
        if current is not None:
            return current
        return consolidado_vazio(business_date=business_date, filial_id=filial_id)


class ConsultarConsolidadoUseCase:
    def __init__(
        self,
        consolidado_repository: ConsolidadoRepositoryPort,
        cache: CachePort,
        metrics: MetricsPort,
    ) -> None:
        self._consolidado_repository = consolidado_repository
        self._cache = cache
        self._metrics = metrics

    def execute(self, query: ConsultaConsolidado) -> ConsolidadoDiario:
        key = _cache_key(query)
        cached = self._cache.get(key)
        if cached is not None:
            self._metrics.increment_cache_hit()
            consolidado_cache_hits_total.inc()
            return cached

        self._metrics.increment_cache_miss()
        consolidado_cache_misses_total.inc()
        consolidado = self._consolidado_repository.get(query.business_date, query.filial_id)
        if consolidado is None:
            consolidado = consolidado_vazio(
                business_date=query.business_date,
                filial_id=query.filial_id,
            )
        self._cache.set(key, consolidado)
        return consolidado


class ListarConsolidadoPorFilialUseCase:
    def __init__(self, consolidado_repository: ConsolidadoRepositoryPort) -> None:
        self._consolidado_repository = consolidado_repository

    def execute(self, business_date) -> list[ConsolidadoDiario]:
        items = self._consolidado_repository.list_by_date(business_date)
        items = [item for item in items if item.filial_id is not None]
        return sorted(items, key=lambda item: item.filial_id or "")
