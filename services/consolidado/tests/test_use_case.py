from datetime import date, datetime
from decimal import Decimal

from app.adapters.in_memory import (
    InMemoryCache,
    InMemoryConsolidadoRepository,
    InMemoryMetrics,
    InMemoryProcessedEventRepository,
)
from app.application.use_cases import (
    ConsultarConsolidadoUseCase,
    ProcessarLancamentoRegistradoUseCase,
)
from app.domain.models import LancamentoRegistrado, Natureza
from app.domain.ports import ConsultaConsolidado


def build_process_use_case():
    repository = InMemoryConsolidadoRepository()
    processed_repository = InMemoryProcessedEventRepository()
    cache = InMemoryCache()
    metrics = InMemoryMetrics()
    use_case = ProcessarLancamentoRegistradoUseCase(
        consolidado_repository=repository,
        processed_event_repository=processed_repository,
        cache=cache,
        metrics=metrics,
    )
    return use_case, repository, cache, metrics


def evento(
    *,
    event_id: str = "evento-1",
    natureza: Natureza = Natureza.CREDITO,
    valor: str = "10.00",
    filial_id: str = "filial-centro",
) -> LancamentoRegistrado:
    return LancamentoRegistrado(
        id=event_id,
        business_date=date(2026, 4, 9),
        tipo_lancamento_id="tipo-1",
        natureza=natureza,
        valor=Decimal(valor),
        descricao="Lancamento de teste",
        filial_id=filial_id,
        usuario_id="operador-seed",
        status="REGISTRADO",
        idempotency_key=f"idem-{event_id}",
        correlation_id=f"corr-{event_id}",
        created_at=datetime(2026, 4, 9, 12, 0, 0),
    )


def test_processa_evento_de_credito() -> None:
    use_case, repository, _, _ = build_process_use_case()

    result = use_case.execute(evento(natureza=Natureza.CREDITO, valor="100.00"))

    assert result.processed is True
    geral = repository.get(date(2026, 4, 9), None)
    assert geral is not None
    assert geral.total_creditos == Decimal("100.00")
    assert geral.saldo == Decimal("100.00")


def test_processa_evento_de_debito() -> None:
    use_case, repository, _, _ = build_process_use_case()

    result = use_case.execute(evento(natureza=Natureza.DEBITO, valor="40.00"))

    assert result.processed is True
    geral = repository.get(date(2026, 4, 9), None)
    assert geral is not None
    assert geral.total_debitos == Decimal("40.00")
    assert geral.saldo == Decimal("-40.00")


def test_consumidor_e_idempotente() -> None:
    use_case, repository, _, metrics = build_process_use_case()
    event = evento(event_id="evento-unico", valor="55.00")

    first = use_case.execute(event)
    second = use_case.execute(event)

    assert first.processed is True
    assert second.processed is False
    geral = repository.get(date(2026, 4, 9), None)
    assert geral is not None
    assert geral.quantidade_lancamentos == 1
    assert metrics.snapshot().eventos_duplicados == 1


def test_projecao_geral_e_por_filial() -> None:
    use_case, repository, _, _ = build_process_use_case()

    use_case.execute(evento(event_id="evento-1", valor="100.00", filial_id="filial-centro"))
    use_case.execute(evento(event_id="evento-2", valor="50.00", filial_id="filial-leste"))

    geral = repository.get(date(2026, 4, 9), None)
    centro = repository.get(date(2026, 4, 9), "filial-centro")
    leste = repository.get(date(2026, 4, 9), "filial-leste")

    assert geral is not None and geral.saldo == Decimal("150.00")
    assert centro is not None and centro.saldo == Decimal("100.00")
    assert leste is not None and leste.saldo == Decimal("50.00")


def test_invalida_e_refaz_cache() -> None:
    process_use_case, repository, cache, metrics = build_process_use_case()
    query_use_case = ConsultarConsolidadoUseCase(
        consolidado_repository=repository,
        cache=cache,
        metrics=metrics,
    )

    vazio = query_use_case.execute(ConsultaConsolidado(date(2026, 4, 9)))
    assert vazio.quantidade_lancamentos == 0
    assert metrics.snapshot().cache_misses == 1

    cache_hit = query_use_case.execute(ConsultaConsolidado(date(2026, 4, 9)))
    assert cache_hit.quantidade_lancamentos == 0
    assert metrics.snapshot().cache_hits == 1

    process_use_case.execute(evento(event_id="evento-cache", valor="77.00"))
    atualizado = query_use_case.execute(ConsultaConsolidado(date(2026, 4, 9)))
    assert atualizado.quantidade_lancamentos == 1
    assert atualizado.saldo == Decimal("77.00")
