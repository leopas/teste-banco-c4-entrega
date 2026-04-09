from datetime import date
from decimal import Decimal

import pytest

from app.adapters.in_memory import (
    InMemoryAuditoriaRepository,
    InMemoryEventPublisher,
    InMemoryLancamentoRepository,
    InMemoryTipoLancamentoRepository,
    InMemoryUsuarioRepository,
)
from app.adapters.jwt_auth import JwtTokenService
from app.application.use_cases import (
    AutenticarUsuarioUseCase,
    CriarTipoLancamentoUseCase,
    ListarLancamentosUseCase,
    PermissaoNegadaError,
    RegistrarLancamentoUseCase,
    TipoLancamentoInvalidoError,
)
from app.domain.models import Perfil
from app.domain.ports import (
    ActorContext,
    AutenticarUsuarioCommand,
    CriarTipoLancamentoCommand,
    ListarLancamentosQuery,
    RegistrarLancamentoCommand,
)


def build_use_case(*, publisher_should_fail: bool = False) -> tuple[
    RegistrarLancamentoUseCase,
    InMemoryLancamentoRepository,
    InMemoryAuditoriaRepository,
    InMemoryEventPublisher,
]:
    lancamento_repository = InMemoryLancamentoRepository()
    auditoria_repository = InMemoryAuditoriaRepository()
    publisher = InMemoryEventPublisher(should_fail=publisher_should_fail)
    use_case = RegistrarLancamentoUseCase(
        tipo_repository=InMemoryTipoLancamentoRepository(),
        lancamento_repository=lancamento_repository,
        auditoria_repository=auditoria_repository,
        publisher=publisher,
    )
    return use_case, lancamento_repository, auditoria_repository, publisher


def actor() -> ActorContext:
    return ActorContext(
        user_id="operador-seed",
        filial_id="filial-centro",
        perfil=Perfil.OPERADOR,
    )


def supervisor() -> ActorContext:
    return ActorContext(
        user_id="supervisor-seed",
        filial_id="filial-centro",
        perfil=Perfil.SUPERVISOR,
    )


def owner() -> ActorContext:
    return ActorContext(
        user_id="dono-seed",
        filial_id="filial-matriz",
        perfil=Perfil.DONO,
    )


def test_registra_lancamento_valido() -> None:
    use_case, lancamentos, auditorias, publisher = build_use_case()

    result = use_case.execute(
        command=RegistrarLancamentoCommand(
            business_date=date(2026, 4, 9),
            tipo_lancamento_id="tipo-credito-venda",
            valor=Decimal("125.90"),
            descricao="Venda balcão",
        ),
        actor=actor(),
    )

    assert result.lancamento.natureza.value == "CREDITO"
    assert len(lancamentos.items) == 1
    assert len(auditorias.items) == 1
    assert publisher.published[0][0] == "LancamentoRegistrado"


def test_rejeita_tipo_inexistente_ou_inativo() -> None:
    use_case, _, _, _ = build_use_case()

    with pytest.raises(TipoLancamentoInvalidoError):
        use_case.execute(
            command=RegistrarLancamentoCommand(
                business_date=date(2026, 4, 9),
                tipo_lancamento_id="tipo-ausente",
                valor=Decimal("50.00"),
                descricao="Tipo inexistente",
            ),
            actor=actor(),
        )

    with pytest.raises(TipoLancamentoInvalidoError):
        use_case.execute(
            command=RegistrarLancamentoCommand(
                business_date=date(2026, 4, 9),
                tipo_lancamento_id="tipo-inativo-teste",
                valor=Decimal("50.00"),
                descricao="Tipo inativo",
            ),
            actor=actor(),
        )


def test_gera_idempotency_key_e_correlation_id_quando_nao_informados() -> None:
    use_case, _, _, _ = build_use_case()

    result = use_case.execute(
        command=RegistrarLancamentoCommand(
            business_date=date(2026, 4, 9),
            tipo_lancamento_id="tipo-debito-fornecedor",
            valor=Decimal("10.00"),
            descricao="Conta de fornecedor",
        ),
        actor=actor(),
    )

    assert result.lancamento.idempotency_key
    assert result.lancamento.correlation_id


def test_persistencia_e_auditoria_basica() -> None:
    use_case, lancamentos, auditorias, _ = build_use_case()

    result = use_case.execute(
        command=RegistrarLancamentoCommand(
            business_date=date(2026, 4, 9),
            tipo_lancamento_id="tipo-debito-fornecedor",
            valor=Decimal("49.99"),
            descricao="Despesa operacional",
            filial_id="filial-leste",
            idempotency_key="idem-123",
            correlation_id="corr-123",
        ),
        actor=owner(),
    )

    assert lancamentos.items[0].filial_id == "filial-leste"
    assert lancamentos.items[0].idempotency_key == "idem-123"
    assert auditorias.items[0].lancamento_id == result.lancamento.id
    assert auditorias.items[0].correlation_id == "corr-123"


def test_publicacao_best_effort_nao_bloqueia_registro() -> None:
    use_case, lancamentos, auditorias, publisher = build_use_case(publisher_should_fail=True)

    result = use_case.execute(
        command=RegistrarLancamentoCommand(
            business_date=date(2026, 4, 9),
            tipo_lancamento_id="tipo-credito-venda",
            valor=Decimal("88.00"),
            descricao="Venda com falha de publicacao",
        ),
        actor=actor(),
    )

    assert result.event_published is False
    assert len(lancamentos.items) == 1
    assert len(auditorias.items) == 1
    assert publisher.published == []


def test_emite_e_valida_token() -> None:
    secret = "segredo-super-longo-para-teste-jwt-123456"
    use_case = AutenticarUsuarioUseCase(
        usuario_repository=InMemoryUsuarioRepository(),
        token_service=JwtTokenService(secret_key=secret),
    )

    result = use_case.execute(
        AutenticarUsuarioCommand(email="operador@local", senha="operador123")
    )

    claims = JwtTokenService(secret_key=secret).verify(result.access_token)
    assert claims.user_id == "operador-seed"
    assert claims.perfil.value == "OPERADOR"


def test_restricao_por_perfil_na_listagem() -> None:
    use_case, lancamento_repository, _, _ = build_use_case()
    query_use_case = ListarLancamentosUseCase(lancamento_repository)

    use_case.execute(
        RegistrarLancamentoCommand(
            business_date=date(2026, 4, 9),
            tipo_lancamento_id="tipo-credito-venda",
            valor=Decimal("10.00"),
            descricao="Venda operador",
        ),
        actor=actor(),
    )
    use_case.execute(
        RegistrarLancamentoCommand(
            business_date=date(2026, 4, 9),
            tipo_lancamento_id="tipo-credito-venda",
            valor=Decimal("20.00"),
            descricao="Venda supervisor",
        ),
        actor=supervisor(),
    )
    use_case.execute(
        RegistrarLancamentoCommand(
            business_date=date(2026, 4, 9),
            tipo_lancamento_id="tipo-credito-venda",
            valor=Decimal("30.00"),
            descricao="Venda dono",
            filial_id="filial-matriz",
        ),
        actor=owner(),
    )

    operador_items = query_use_case.execute(actor=actor(), query=ListarLancamentosQuery())
    supervisor_items = query_use_case.execute(actor=supervisor(), query=ListarLancamentosQuery())
    dono_items = query_use_case.execute(actor=owner(), query=ListarLancamentosQuery())

    assert len(operador_items) == 1
    assert len(supervisor_items) == 2
    assert len(dono_items) == 3


def test_operador_nao_gerencia_tipos() -> None:
    use_case = CriarTipoLancamentoUseCase(
        tipo_repository=InMemoryTipoLancamentoRepository(),
        auditoria_repository=InMemoryAuditoriaRepository(),
    )

    with pytest.raises(PermissaoNegadaError):
        use_case.execute(
            command=CriarTipoLancamentoCommand(nome="Frete", natureza="DEBITO"),
            actor=actor(),
        )


def test_grava_auditoria_por_operacao_de_catalogo() -> None:
    auditoria_repository = InMemoryAuditoriaRepository()
    use_case = CriarTipoLancamentoUseCase(
        tipo_repository=InMemoryTipoLancamentoRepository(),
        auditoria_repository=auditoria_repository,
    )

    result = use_case.execute(
        command=CriarTipoLancamentoCommand(
            nome="Frete",
            natureza="DEBITO",
            correlation_id="corr-tipo-1",
        ),
        actor=owner(),
    )

    assert result.nome == "Frete"
    assert len(auditoria_repository.items) == 1
    assert auditoria_repository.items[0].acao == "TIPO_LANCAMENTO_CRIADO"
    assert auditoria_repository.items[0].correlation_id == "corr-tipo-1"
