from __future__ import annotations

import os
from decimal import Decimal

import psycopg

from app.domain.models import ConsolidadoDiario


def _dsn() -> str:
    return os.getenv("APP_DB_DSN", "postgresql://postgres:postgres@localhost:5433/consolidado")


def init_db() -> None:
    with psycopg.connect(_dsn()) as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                create table if not exists consolidado_diario (
                    business_date date not null,
                    filial_id text not null,
                    total_creditos numeric(14,2) not null,
                    total_debitos numeric(14,2) not null,
                    saldo numeric(14,2) not null,
                    quantidade_lancamentos integer not null,
                    updated_at timestamptz not null,
                    primary key (business_date, filial_id)
                );
                create table if not exists processed_events (
                    event_id text primary key
                );

                -- Migracao leve (MVP): consolidado "geral" usa sentinel vazio no Postgres
                -- porque PK composta nao aceita NULL em filial_id.
                update consolidado_diario
                set filial_id = ''
                where filial_id is null;

                alter table consolidado_diario
                    alter column filial_id set not null;
                """
            )
        conn.commit()


def ping_db() -> bool:
    with psycopg.connect(_dsn()) as conn:
        with conn.cursor() as cur:
            cur.execute("select 1")
            cur.fetchone()
    return True


class PostgresConsolidadoRepository:
    def get(self, business_date, filial_id):
        filial_key = "" if filial_id is None else filial_id
        with psycopg.connect(_dsn()) as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    select business_date, filial_id, total_creditos, total_debitos, saldo,
                           quantidade_lancamentos, updated_at
                    from consolidado_diario
                    where business_date = %s and filial_id = %s
                    """,
                    (business_date, filial_key),
                )
                row = cur.fetchone()
        return _from_row(row)

    def upsert(self, consolidado: ConsolidadoDiario) -> None:
        filial_key = "" if consolidado.filial_id is None else consolidado.filial_id
        with psycopg.connect(_dsn()) as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    insert into consolidado_diario (
                        business_date, filial_id, total_creditos, total_debitos, saldo,
                        quantidade_lancamentos, updated_at
                    ) values (%s, %s, %s, %s, %s, %s, %s)
                    on conflict (business_date, filial_id) do update
                    set total_creditos = excluded.total_creditos,
                        total_debitos = excluded.total_debitos,
                        saldo = excluded.saldo,
                        quantidade_lancamentos = excluded.quantidade_lancamentos,
                        updated_at = excluded.updated_at
                    """,
                    (
                        consolidado.business_date,
                        filial_key,
                        consolidado.total_creditos,
                        consolidado.total_debitos,
                        consolidado.saldo,
                        consolidado.quantidade_lancamentos,
                        consolidado.updated_at,
                    ),
                )
            conn.commit()

    def list_by_date(self, business_date):
        with psycopg.connect(_dsn()) as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    select business_date, filial_id, total_creditos, total_debitos, saldo,
                           quantidade_lancamentos, updated_at
                    from consolidado_diario
                    where business_date = %s
                    """,
                    (business_date,),
                )
                rows = cur.fetchall()
        return [_from_row(row) for row in rows if row is not None]


class PostgresProcessedEventRepository:
    def has(self, event_id: str) -> bool:
        with psycopg.connect(_dsn()) as conn:
            with conn.cursor() as cur:
                cur.execute("select 1 from processed_events where event_id = %s", (event_id,))
                return cur.fetchone() is not None

    def add(self, event_id: str) -> None:
        with psycopg.connect(_dsn()) as conn:
            with conn.cursor() as cur:
                cur.execute(
                    "insert into processed_events (event_id) values (%s) on conflict do nothing",
                    (event_id,),
                )
            conn.commit()


def _from_row(row) -> ConsolidadoDiario | None:
    if row is None:
        return None
    filial_id = row[1]
    if filial_id == "":
        filial_id = None
    return ConsolidadoDiario(
        business_date=row[0],
        filial_id=filial_id,
        total_creditos=Decimal(str(row[2])),
        total_debitos=Decimal(str(row[3])),
        saldo=Decimal(str(row[4])),
        quantidade_lancamentos=row[5],
        updated_at=row[6],
    )
