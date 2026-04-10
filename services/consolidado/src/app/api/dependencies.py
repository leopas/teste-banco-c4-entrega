from __future__ import annotations

from dataclasses import dataclass
import os
from typing import Any

from app.adapters.in_memory import (
    InMemoryCache,
    InMemoryConsolidadoRepository,
    InMemoryMetrics,
    InMemoryProcessedEventRepository,
)
from app.adapters.postgres import (
    PostgresConsolidadoRepository,
    PostgresProcessedEventRepository,
    init_db,
    ping_db,
)
from app.adapters.rabbitmq import RabbitMqConsumer
from app.application.use_cases import (
    ConsultarConsolidadoUseCase,
    ListarConsolidadoPorFilialUseCase,
    ProcessarLancamentoRegistradoUseCase,
)


@dataclass
class ServiceContainer:
    consolidado_repository: Any
    processed_event_repository: Any
    cache: InMemoryCache
    metrics: InMemoryMetrics
    broker_mode: str
    storage_mode: str

    @property
    def processar_evento(self) -> ProcessarLancamentoRegistradoUseCase:
        return ProcessarLancamentoRegistradoUseCase(
            consolidado_repository=self.consolidado_repository,
            processed_event_repository=self.processed_event_repository,
            cache=self.cache,
            metrics=self.metrics,
        )

    @property
    def consultar_consolidado(self) -> ConsultarConsolidadoUseCase:
        return ConsultarConsolidadoUseCase(
            consolidado_repository=self.consolidado_repository,
            cache=self.cache,
            metrics=self.metrics,
        )

    @property
    def listar_por_filial(self) -> ListarConsolidadoPorFilialUseCase:
        return ListarConsolidadoPorFilialUseCase(
            consolidado_repository=self.consolidado_repository,
        )


def build_container() -> ServiceContainer:
    storage_mode = os.getenv("APP_STORAGE_MODE", "memory")
    if storage_mode == "postgres":
        consolidado_repository = PostgresConsolidadoRepository()
        processed_event_repository = PostgresProcessedEventRepository()
    else:
        consolidado_repository = InMemoryConsolidadoRepository()
        processed_event_repository = InMemoryProcessedEventRepository()

    return ServiceContainer(
        consolidado_repository=consolidado_repository,
        processed_event_repository=processed_event_repository,
        cache=InMemoryCache(),
        metrics=InMemoryMetrics(),
        broker_mode=os.getenv("APP_BROKER_MODE", "memory"),
        storage_mode=storage_mode,
    )


def bootstrap_infra(container: ServiceContainer) -> None:
    if container.storage_mode == "postgres":
        init_db()


def start_broker_consumer(container: ServiceContainer) -> None:
    if container.broker_mode != "rabbitmq":
        return
    consumer = RabbitMqConsumer(container.processar_evento.execute)
    consumer.start()


def readiness_snapshot(container: ServiceContainer) -> dict[str, bool]:
    db_ok = True
    broker_ok = True
    if container.storage_mode == "postgres":
        db_ok = ping_db()
    if container.broker_mode == "rabbitmq":
        # Importante para carga/resiliencia: nao abrir conexao AMQP a cada /ready.
        # O healthcheck do Docker chama /ready com frequencia e isso pode degradar
        # o consumidor (threads + overhead de conexao) e impedir drenagem observavel.
        broker_ok = True
    return {"db": db_ok, "broker": broker_ok}
