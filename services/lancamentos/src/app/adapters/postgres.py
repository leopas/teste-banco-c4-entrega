from __future__ import annotations

import os
from datetime import datetime, timezone
from decimal import Decimal

import psycopg

from app.domain.models import AuditoriaLancamento, Lancamento, Natureza, TipoLancamento


def _dsn() -> str:
    return os.getenv("APP_DB_DSN", "postgresql://postgres:postgres@localhost:5432/lancamentos")


def init_db() -> None:
    with psycopg.connect(_dsn()) as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                create table if not exists tipos_lancamento (
                    id text primary key,
                    nome text not null,
                    natureza text not null,
                    ativo boolean not null,
                    created_at timestamptz not null
                );
                create table if not exists lancamentos (
                    id text primary key,
                    business_date date not null,
                    tipo_lancamento_id text not null,
                    natureza text not null,
                    valor numeric(14,2) not null,
                    descricao text not null,
                    filial_id text not null,
                    usuario_id text not null,
                    status text not null,
                    idempotency_key text not null,
                    correlation_id text not null,
                    created_at timestamptz not null
                );
                create table if not exists auditorias (
                    id text primary key,
                    acao text not null,
                    usuario_id text not null,
                    filial_id text not null,
                    timestamp timestamptz not null,
                    correlation_id text not null,
                    lancamento_id text null,
                    recurso text not null,
                    recurso_id text null
                );
                """
            )
            now = datetime.now(timezone.utc)
            cur.execute(
                """
                insert into tipos_lancamento (id, nome, natureza, ativo, created_at)
                values
                    (%s, %s, %s, %s, %s),
                    (%s, %s, %s, %s, %s),
                    (%s, %s, %s, %s, %s)
                on conflict (id) do nothing
                """,
                (
                    "tipo-credito-venda",
                    "Venda",
                    "CREDITO",
                    True,
                    now,
                    "tipo-debito-fornecedor",
                    "Fornecedor",
                    "DEBITO",
                    True,
                    now,
                    "tipo-inativo-teste",
                    "Tipo inativo",
                    "DEBITO",
                    False,
                    now,
                ),
            )
        conn.commit()


def ping_db() -> bool:
    with psycopg.connect(_dsn()) as conn:
        with conn.cursor() as cur:
            cur.execute("select 1")
            cur.fetchone()
    return True


class PostgresTipoLancamentoRepository:
    def get_by_id(self, tipo_lancamento_id: str) -> TipoLancamento | None:
        with psycopg.connect(_dsn()) as conn:
            with conn.cursor() as cur:
                cur.execute(
                    "select id, nome, natureza, ativo, created_at from tipos_lancamento where id = %s",
                    (tipo_lancamento_id,),
                )
                row = cur.fetchone()
        return _tipo_from_row(row)

    def list_all(self) -> list[TipoLancamento]:
        with psycopg.connect(_dsn()) as conn:
            with conn.cursor() as cur:
                cur.execute("select id, nome, natureza, ativo, created_at from tipos_lancamento order by nome")
                rows = cur.fetchall()
        return [_tipo_from_row(row) for row in rows if row is not None]

    def add(self, tipo_lancamento: TipoLancamento) -> None:
        with psycopg.connect(_dsn()) as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    insert into tipos_lancamento (id, nome, natureza, ativo, created_at)
                    values (%s, %s, %s, %s, %s)
                    """,
                    (
                        tipo_lancamento.id,
                        tipo_lancamento.nome,
                        tipo_lancamento.natureza.value,
                        tipo_lancamento.ativo,
                        tipo_lancamento.created_at,
                    ),
                )
            conn.commit()

    def update(self, tipo_lancamento: TipoLancamento) -> None:
        with psycopg.connect(_dsn()) as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    update tipos_lancamento
                    set nome = %s, natureza = %s, ativo = %s
                    where id = %s
                    """,
                    (
                        tipo_lancamento.nome,
                        tipo_lancamento.natureza.value,
                        tipo_lancamento.ativo,
                        tipo_lancamento.id,
                    ),
                )
            conn.commit()


class PostgresLancamentoRepository:
    def add(self, lancamento: Lancamento) -> None:
        with psycopg.connect(_dsn()) as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    insert into lancamentos (
                        id, business_date, tipo_lancamento_id, natureza, valor, descricao,
                        filial_id, usuario_id, status, idempotency_key, correlation_id, created_at
                    ) values (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                    """,
                    (
                        lancamento.id,
                        lancamento.business_date,
                        lancamento.tipo_lancamento_id,
                        lancamento.natureza.value,
                        lancamento.valor,
                        lancamento.descricao,
                        lancamento.filial_id,
                        lancamento.usuario_id,
                        lancamento.status.value,
                        lancamento.idempotency_key,
                        lancamento.correlation_id,
                        lancamento.created_at,
                    ),
                )
            conn.commit()

    def list_all(self) -> list[Lancamento]:
        with psycopg.connect(_dsn()) as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    select id, business_date, tipo_lancamento_id, natureza, valor, descricao,
                           filial_id, usuario_id, status, idempotency_key, correlation_id, created_at
                    from lancamentos
                    """
                )
                rows = cur.fetchall()
        return [_lancamento_from_row(row) for row in rows]


class PostgresAuditoriaRepository:
    def add(self, auditoria: AuditoriaLancamento) -> None:
        with psycopg.connect(_dsn()) as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    insert into auditorias (
                        id, acao, usuario_id, filial_id, timestamp, correlation_id,
                        lancamento_id, recurso, recurso_id
                    ) values (%s, %s, %s, %s, %s, %s, %s, %s, %s)
                    """,
                    (
                        auditoria.id,
                        auditoria.acao,
                        auditoria.usuario_id,
                        auditoria.filial_id,
                        auditoria.timestamp,
                        auditoria.correlation_id,
                        auditoria.lancamento_id,
                        auditoria.recurso,
                        auditoria.recurso_id,
                    ),
                )
            conn.commit()

    def list_all(self) -> list[AuditoriaLancamento]:
        with psycopg.connect(_dsn()) as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    select id, acao, usuario_id, filial_id, timestamp, correlation_id,
                           lancamento_id, recurso, recurso_id
                    from auditorias
                    """
                )
                rows = cur.fetchall()
        return [
            AuditoriaLancamento(
                id=row[0],
                acao=row[1],
                usuario_id=row[2],
                filial_id=row[3],
                timestamp=row[4],
                correlation_id=row[5],
                lancamento_id=row[6],
                recurso=row[7],
                recurso_id=row[8],
            )
            for row in rows
        ]


def _tipo_from_row(row) -> TipoLancamento | None:
    if row is None:
        return None
    return TipoLancamento(
        id=row[0],
        nome=row[1],
        natureza=Natureza(row[2]),
        ativo=row[3],
        created_at=row[4],
    )


def _lancamento_from_row(row) -> Lancamento:
    from app.domain.models import StatusLancamento

    return Lancamento(
        id=row[0],
        business_date=row[1],
        tipo_lancamento_id=row[2],
        natureza=Natureza(row[3]),
        valor=Decimal(str(row[4])),
        descricao=row[5],
        filial_id=row[6],
        usuario_id=row[7],
        status=StatusLancamento(row[8]),
        idempotency_key=row[9],
        correlation_id=row[10],
        created_at=row[11],
    )
