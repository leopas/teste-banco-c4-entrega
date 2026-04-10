from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone

from app.domain.models import AuditoriaLancamento, Natureza, TipoLancamento, Usuario, Perfil
from app.domain.ports import EventPublisherPort, LancamentoRegistradoEvent


class InMemoryTipoLancamentoRepository:
    def __init__(self, seed_data: list[TipoLancamento] | None = None) -> None:
        default_data = [
            TipoLancamento(
                id="tipo-credito-venda",
                nome="Venda",
                natureza=Natureza.CREDITO,
                ativo=True,
                created_at=datetime.now(timezone.utc),
            ),
            TipoLancamento(
                id="tipo-debito-fornecedor",
                nome="Fornecedor",
                natureza=Natureza.DEBITO,
                ativo=True,
                created_at=datetime.now(timezone.utc),
            ),
            TipoLancamento(
                id="tipo-inativo-teste",
                nome="Tipo inativo",
                natureza=Natureza.DEBITO,
                ativo=False,
                created_at=datetime.now(timezone.utc),
            ),
        ]
        self._tipos = {tipo.id: tipo for tipo in (seed_data or default_data)}

    def get_by_id(self, tipo_lancamento_id: str) -> TipoLancamento | None:
        return self._tipos.get(tipo_lancamento_id)

    def list_all(self) -> list[TipoLancamento]:
        return list(self._tipos.values())

    def add(self, tipo_lancamento: TipoLancamento) -> None:
        self._tipos[tipo_lancamento.id] = tipo_lancamento

    def update(self, tipo_lancamento: TipoLancamento) -> None:
        self._tipos[tipo_lancamento.id] = tipo_lancamento


class InMemoryLancamentoRepository:
    def __init__(self) -> None:
        self.items = []

    def add(self, lancamento) -> None:
        self.items.append(lancamento)

    def list_all(self) -> list:
        return list(self.items)


class InMemoryAuditoriaRepository:
    def __init__(self) -> None:
        self.items: list[AuditoriaLancamento] = []

    def add(self, auditoria: AuditoriaLancamento) -> None:
        self.items.append(auditoria)

    def list_all(self) -> list[AuditoriaLancamento]:
        return list(self.items)


class InMemoryEventPublisher(EventPublisherPort):
    def __init__(self, should_fail: bool = False) -> None:
        self.should_fail = should_fail
        self.published: list[tuple[str, LancamentoRegistradoEvent]] = []

    def publish(self, event_name: str, payload: LancamentoRegistradoEvent) -> None:
        if self.should_fail:
            raise RuntimeError("Falha simulada de publicacao.")
        self.published.append((event_name, payload))


@dataclass(frozen=True)
class SeedUserRecord:
    usuario: Usuario
    senha: str


class InMemoryUsuarioRepository:
    def __init__(self) -> None:
        records = [
            SeedUserRecord(
                usuario=Usuario(
                    id="operador-seed",
                    nome="Operador Seed",
                    email="operador@local",
                    perfil=Perfil.OPERADOR,
                    filial_id="filial-centro",
                ),
                senha="operador123",
            ),
            SeedUserRecord(
                usuario=Usuario(
                    id="supervisor-seed",
                    nome="Supervisor Seed",
                    email="supervisor@local",
                    perfil=Perfil.SUPERVISOR,
                    filial_id="filial-centro",
                ),
                senha="supervisor123",
            ),
            SeedUserRecord(
                usuario=Usuario(
                    id="operador-norte-seed",
                    nome="Operador Norte Seed",
                    email="operadornorte@local",
                    perfil=Perfil.OPERADOR,
                    filial_id="filial-norte",
                ),
                senha="operador123",
            ),
            SeedUserRecord(
                usuario=Usuario(
                    id="supervisor-norte-seed",
                    nome="Supervisor Norte Seed",
                    email="supervisornorte@local",
                    perfil=Perfil.SUPERVISOR,
                    filial_id="filial-norte",
                ),
                senha="supervisor123",
            ),
            SeedUserRecord(
                usuario=Usuario(
                    id="dono-seed",
                    nome="Dono Seed",
                    email="dono@local",
                    perfil=Perfil.DONO,
                    filial_id="filial-matriz",
                ),
                senha="dono123",
            ),
        ]
        self._by_id = {record.usuario.id: record for record in records}
        self._by_email = {record.usuario.email: record for record in records}

    def authenticate(self, email: str, senha: str) -> Usuario | None:
        record = self._by_email.get(email)
        if record is None or record.senha != senha:
            return None
        return record.usuario

    def get_by_id(self, user_id: str) -> Usuario | None:
        record = self._by_id.get(user_id)
        if record is None:
            return None
        return record.usuario

    def list_all(self) -> list[Usuario]:
        return [record.usuario for record in self._by_id.values()]
