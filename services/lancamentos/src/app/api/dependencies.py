from __future__ import annotations

from dataclasses import dataclass
import os
from typing import Any

import jwt
from fastapi import Depends, HTTPException, Request, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from app.adapters.in_memory import (
    InMemoryAuditoriaRepository,
    InMemoryEventPublisher,
    InMemoryLancamentoRepository,
    InMemoryTipoLancamentoRepository,
    InMemoryUsuarioRepository,
)
from app.adapters.jwt_auth import JwtTokenService
from app.adapters.postgres import (
    PostgresAuditoriaRepository,
    PostgresLancamentoRepository,
    PostgresTipoLancamentoRepository,
    init_db,
    ping_db,
)
from app.adapters.rabbitmq import RabbitMqEventPublisher, ping_broker
from app.application.use_cases import (
    AutenticarUsuarioUseCase,
    CriarTipoLancamentoUseCase,
    ListarLancamentosUseCase,
    ListarTiposLancamentoUseCase,
    RegistrarLancamentoUseCase,
    AtualizarTipoLancamentoUseCase,
)
from app.domain.models import Perfil, Usuario
from app.domain.ports import ActorContext


@dataclass
class ServiceContainer:
    tipo_repository: Any
    lancamento_repository: Any
    auditoria_repository: Any
    publisher: Any
    usuario_repository: InMemoryUsuarioRepository
    token_service: JwtTokenService
    storage_mode: str
    broker_mode: str

    @property
    def registrar_lancamento(self) -> RegistrarLancamentoUseCase:
        return RegistrarLancamentoUseCase(
            tipo_repository=self.tipo_repository,
            lancamento_repository=self.lancamento_repository,
            auditoria_repository=self.auditoria_repository,
            publisher=self.publisher,
        )

    @property
    def autenticar_usuario(self) -> AutenticarUsuarioUseCase:
        return AutenticarUsuarioUseCase(
            usuario_repository=self.usuario_repository,
            token_service=self.token_service,
        )

    @property
    def listar_tipos(self) -> ListarTiposLancamentoUseCase:
        return ListarTiposLancamentoUseCase(tipo_repository=self.tipo_repository)

    @property
    def criar_tipo(self) -> CriarTipoLancamentoUseCase:
        return CriarTipoLancamentoUseCase(
            tipo_repository=self.tipo_repository,
            auditoria_repository=self.auditoria_repository,
        )

    @property
    def atualizar_tipo(self) -> AtualizarTipoLancamentoUseCase:
        return AtualizarTipoLancamentoUseCase(
            tipo_repository=self.tipo_repository,
            auditoria_repository=self.auditoria_repository,
        )

    @property
    def listar_lancamentos(self) -> ListarLancamentosUseCase:
        return ListarLancamentosUseCase(lancamento_repository=self.lancamento_repository)


def build_container() -> ServiceContainer:
    storage_mode = os.getenv("APP_STORAGE_MODE", "memory")
    broker_mode = os.getenv("APP_BROKER_MODE", "memory")
    if storage_mode == "postgres":
        tipo_repository = PostgresTipoLancamentoRepository()
        lancamento_repository = PostgresLancamentoRepository()
        auditoria_repository = PostgresAuditoriaRepository()
    else:
        tipo_repository = InMemoryTipoLancamentoRepository()
        lancamento_repository = InMemoryLancamentoRepository()
        auditoria_repository = InMemoryAuditoriaRepository()

    if broker_mode == "rabbitmq":
        publisher = RabbitMqEventPublisher()
    else:
        publisher = InMemoryEventPublisher()

    return ServiceContainer(
        tipo_repository=tipo_repository,
        lancamento_repository=lancamento_repository,
        auditoria_repository=auditoria_repository,
        publisher=publisher,
        usuario_repository=InMemoryUsuarioRepository(),
        token_service=JwtTokenService(),
        storage_mode=storage_mode,
        broker_mode=broker_mode,
    )


def bootstrap_infra(container: ServiceContainer) -> None:
    if container.storage_mode == "postgres":
        init_db()


def readiness_snapshot(container: ServiceContainer) -> dict[str, bool]:
    db_ok = True
    broker_ok = True
    if container.storage_mode == "postgres":
        db_ok = ping_db()
    if container.broker_mode == "rabbitmq":
        broker_ok = ping_broker()
    return {"db": db_ok, "broker": broker_ok}


bearer_scheme = HTTPBearer(auto_error=False)


def get_container(request: Request) -> ServiceContainer:
    return request.app.state.container


def _usuario_para_actor(usuario: Usuario) -> ActorContext:
    return ActorContext(
        user_id=usuario.id,
        filial_id=usuario.filial_id,
        perfil=usuario.perfil,
    )


def get_actor_context(
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer_scheme),
    container: ServiceContainer = Depends(get_container),
) -> ActorContext:
    if credentials is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token ausente.")
    try:
        claims = container.token_service.verify(credentials.credentials)
    except jwt.PyJWTError as exc:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token invalido.") from exc

    usuario = container.usuario_repository.get_by_id(claims.user_id)
    if usuario is None or not usuario.ativo:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Usuario inativo ou inexistente.")
    return _usuario_para_actor(usuario)


def require_roles(*allowed_roles: Perfil):
    def dependency(actor: ActorContext = Depends(get_actor_context)) -> ActorContext:
        if actor.perfil not in allowed_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Perfil sem permissao para esta operacao.",
            )
        return actor

    return dependency
