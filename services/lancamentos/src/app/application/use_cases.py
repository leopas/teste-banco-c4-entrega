from __future__ import annotations

from dataclasses import dataclass
from uuid import uuid4

from app.domain.models import (
    AuditoriaLancamento,
    Lancamento,
    Natureza,
    Perfil,
    SessaoAutenticada,
    StatusLancamento,
    TipoLancamento,
    utcnow,
)
from app.domain.ports import (
    ActorContext,
    AuthTokenServicePort,
    AutenticarUsuarioCommand,
    AtualizarTipoLancamentoCommand,
    CriarTipoLancamentoCommand,
    AuditoriaRepositoryPort,
    EventPublisherPort,
    LancamentoRegistradoEvent,
    LancamentoRepositoryPort,
    ListarLancamentosQuery,
    RegistrarLancamentoCommand,
    TipoLancamentoRepositoryPort,
    UsuarioRepositoryPort,
)
from app.observability import (
    lancamentos_event_publish_failures_total,
    lancamentos_persist_failures_total,
    lancamentos_registrados_total,
)

EVENT_NAME = "LancamentoRegistrado"


class TipoLancamentoInvalidoError(ValueError):
    pass


class AutenticacaoInvalidaError(ValueError):
    pass


class PermissaoNegadaError(PermissionError):
    pass


class TipoLancamentoNaoEncontradoError(LookupError):
    pass


class EscopoFilialInvalidoError(PermissionError):
    pass


@dataclass(frozen=True)
class RegistrarLancamentoResult:
    lancamento: Lancamento
    event_name: str
    event_published: bool


def _registrar_auditoria(
    auditoria_repository: AuditoriaRepositoryPort,
    *,
    acao: str,
    actor: ActorContext,
    correlation_id: str,
    lancamento_id: str | None = None,
    recurso: str = "LANCAMENTO",
    recurso_id: str | None = None,
) -> None:
    auditoria_repository.add(
        AuditoriaLancamento(
            id=str(uuid4()),
            acao=acao,
            usuario_id=actor.user_id,
            filial_id=actor.filial_id,
            timestamp=utcnow(),
            correlation_id=correlation_id,
            lancamento_id=lancamento_id,
            recurso=recurso,
            recurso_id=recurso_id,
        )
    )


def _ensure_owner(actor: ActorContext) -> None:
    if actor.perfil is not Perfil.DONO:
        raise PermissaoNegadaError("Operacao permitida apenas para o perfil DONO.")


class RegistrarLancamentoUseCase:
    def __init__(
        self,
        tipo_repository: TipoLancamentoRepositoryPort,
        lancamento_repository: LancamentoRepositoryPort,
        auditoria_repository: AuditoriaRepositoryPort,
        publisher: EventPublisherPort,
    ) -> None:
        self._tipo_repository = tipo_repository
        self._lancamento_repository = lancamento_repository
        self._auditoria_repository = auditoria_repository
        self._publisher = publisher

    def execute(
        self,
        command: RegistrarLancamentoCommand,
        actor: ActorContext,
    ) -> RegistrarLancamentoResult:
        tipo = self._tipo_repository.get_by_id(command.tipo_lancamento_id)
        if tipo is None or not tipo.ativo:
            raise TipoLancamentoInvalidoError("Tipo de lancamento inexistente ou inativo.")
        if actor.perfil is not Perfil.DONO and command.filial_id and command.filial_id != actor.filial_id:
            raise EscopoFilialInvalidoError("Perfil atual nao pode registrar lancamentos em outra filial.")

        created_at = utcnow()
        lancamento = Lancamento(
            id=str(uuid4()),
            business_date=command.business_date,
            tipo_lancamento_id=tipo.id,
            natureza=tipo.natureza,
            valor=command.valor,
            descricao=command.descricao,
            filial_id=command.filial_id or actor.filial_id,
            usuario_id=actor.user_id,
            status=StatusLancamento.REGISTRADO,
            idempotency_key=command.idempotency_key or str(uuid4()),
            correlation_id=command.correlation_id or str(uuid4()),
            created_at=created_at,
        )
        try:
            self._lancamento_repository.add(lancamento)
        except Exception:
            lancamentos_persist_failures_total.inc()
            raise

        self._auditoria_repository.add(
            AuditoriaLancamento(
                id=str(uuid4()),
                lancamento_id=lancamento.id,
                acao="LANCAMENTO_REGISTRADO",
                usuario_id=actor.user_id,
                filial_id=lancamento.filial_id,
                timestamp=created_at,
                correlation_id=lancamento.correlation_id,
                recurso="LANCAMENTO",
                recurso_id=lancamento.id,
            )
        )

        event = LancamentoRegistradoEvent(
            id=lancamento.id,
            business_date=lancamento.business_date.isoformat(),
            tipo_lancamento_id=lancamento.tipo_lancamento_id,
            natureza=lancamento.natureza.value,
            valor=str(lancamento.valor),
            descricao=lancamento.descricao,
            filial_id=lancamento.filial_id,
            usuario_id=lancamento.usuario_id,
            status=lancamento.status.value,
            idempotency_key=lancamento.idempotency_key,
            correlation_id=lancamento.correlation_id,
            created_at=lancamento.created_at.isoformat(),
        )

        event_published = True
        try:
            self._publisher.publish(EVENT_NAME, event)
        except Exception:
            event_published = False
            lancamentos_event_publish_failures_total.inc()

        lancamentos_registrados_total.inc()

        return RegistrarLancamentoResult(
            lancamento=lancamento,
            event_name=EVENT_NAME,
            event_published=event_published,
        )


class AutenticarUsuarioUseCase:
    def __init__(
        self,
        usuario_repository: UsuarioRepositoryPort,
        token_service: AuthTokenServicePort,
    ) -> None:
        self._usuario_repository = usuario_repository
        self._token_service = token_service

    def execute(self, command: AutenticarUsuarioCommand) -> SessaoAutenticada:
        usuario = self._usuario_repository.authenticate(command.email, command.senha)
        if usuario is None or not usuario.ativo:
            raise AutenticacaoInvalidaError("Credenciais invalidas.")
        access_token, expires_in = self._token_service.issue(usuario)
        return SessaoAutenticada(access_token=access_token, expires_in=expires_in, usuario=usuario)


class ListarTiposLancamentoUseCase:
    def __init__(self, tipo_repository: TipoLancamentoRepositoryPort) -> None:
        self._tipo_repository = tipo_repository

    def execute(self) -> list[TipoLancamento]:
        return self._tipo_repository.list_all()


class CriarTipoLancamentoUseCase:
    def __init__(
        self,
        tipo_repository: TipoLancamentoRepositoryPort,
        auditoria_repository: AuditoriaRepositoryPort,
    ) -> None:
        self._tipo_repository = tipo_repository
        self._auditoria_repository = auditoria_repository

    def execute(self, command: CriarTipoLancamentoCommand, actor: ActorContext) -> TipoLancamento:
        _ensure_owner(actor)
        correlation_id = command.correlation_id or str(uuid4())
        tipo = TipoLancamento(
            id=str(uuid4()),
            nome=command.nome,
            natureza=Natureza(command.natureza),
            ativo=command.ativo,
            created_at=utcnow(),
        )
        self._tipo_repository.add(tipo)
        _registrar_auditoria(
            self._auditoria_repository,
            acao="TIPO_LANCAMENTO_CRIADO",
            actor=actor,
            correlation_id=correlation_id,
            recurso="TIPO_LANCAMENTO",
            recurso_id=tipo.id,
        )
        return tipo


class AtualizarTipoLancamentoUseCase:
    def __init__(
        self,
        tipo_repository: TipoLancamentoRepositoryPort,
        auditoria_repository: AuditoriaRepositoryPort,
    ) -> None:
        self._tipo_repository = tipo_repository
        self._auditoria_repository = auditoria_repository

    def execute(self, command: AtualizarTipoLancamentoCommand, actor: ActorContext) -> TipoLancamento:
        _ensure_owner(actor)
        tipo = self._tipo_repository.get_by_id(command.tipo_lancamento_id)
        if tipo is None:
            raise TipoLancamentoNaoEncontradoError("Tipo de lancamento nao encontrado.")
        atualizado = TipoLancamento(
            id=tipo.id,
            nome=command.patch.nome or tipo.nome,
            natureza=command.patch.natureza or tipo.natureza,
            ativo=tipo.ativo if command.patch.ativo is None else command.patch.ativo,
            created_at=tipo.created_at,
        )
        self._tipo_repository.update(atualizado)
        _registrar_auditoria(
            self._auditoria_repository,
            acao="TIPO_LANCAMENTO_ATUALIZADO",
            actor=actor,
            correlation_id=command.correlation_id or str(uuid4()),
            recurso="TIPO_LANCAMENTO",
            recurso_id=tipo.id,
        )
        return atualizado


class ListarLancamentosUseCase:
    def __init__(self, lancamento_repository: LancamentoRepositoryPort) -> None:
        self._lancamento_repository = lancamento_repository

    def execute(self, actor: ActorContext, query: ListarLancamentosQuery) -> list[Lancamento]:
        lancamentos = self._lancamento_repository.list_all()

        if actor.perfil is Perfil.OPERADOR:
            lancamentos = [item for item in lancamentos if item.usuario_id == actor.user_id]
        elif actor.perfil is Perfil.SUPERVISOR:
            lancamentos = [item for item in lancamentos if item.filial_id == actor.filial_id]

        if query.business_date is not None:
            lancamentos = [item for item in lancamentos if item.business_date == query.business_date]

        if query.filial_id is not None:
            if actor.perfil is not Perfil.DONO and query.filial_id != actor.filial_id:
                raise PermissaoNegadaError("Perfil atual nao pode consultar outra filial.")
            lancamentos = [item for item in lancamentos if item.filial_id == query.filial_id]

        if query.usuario_id is not None:
            if actor.perfil is Perfil.OPERADOR and query.usuario_id != actor.user_id:
                raise PermissaoNegadaError("Operador pode consultar apenas os proprios lancamentos.")
            lancamentos = [item for item in lancamentos if item.usuario_id == query.usuario_id]

        return sorted(lancamentos, key=lambda item: item.created_at, reverse=True)
