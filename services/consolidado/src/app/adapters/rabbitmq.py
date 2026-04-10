from __future__ import annotations

import json
import logging
import os
import time
import threading
from datetime import date, datetime
from decimal import Decimal

import pika

from app.domain.models import LancamentoRegistrado, Natureza

logger = logging.getLogger("svc-consolidado.rabbitmq-consumer")


def _connection_parameters() -> pika.ConnectionParameters:
    return pika.URLParameters(
        os.getenv("APP_BROKER_URL", "amqp://guest:guest@localhost:5672/%2F")
    )


def _queue_name() -> str:
    return os.getenv("APP_BROKER_QUEUE", "lancamentos.registrados")


def ping_broker() -> bool:
    connection = pika.BlockingConnection(_connection_parameters())
    try:
        channel = connection.channel()
        channel.queue_declare(queue=_queue_name(), durable=True)
    finally:
        connection.close()
    return True


class RabbitMqConsumer:
    def __init__(self, on_message) -> None:
        self._on_message = on_message
        self._thread = None

    def start(self) -> None:
        self._thread = threading.Thread(target=self._consume, daemon=True)
        self._thread.start()

    def _consume(self) -> None:
        delay_ms = int(os.getenv("APP_CONSUMER_DELAY_MS", "0"))
        prefetch = int(os.getenv("APP_CONSUMER_PREFETCH", "10"))
        if prefetch < 1:
            prefetch = 1
        connection = pika.BlockingConnection(_connection_parameters())
        channel = connection.channel()
        channel.queue_declare(queue=_queue_name(), durable=True)

        def callback(ch, method, properties, body):
            payload = json.loads(body.decode("utf-8"))
            try:
                self._on_message(_payload_to_event(payload))
                if delay_ms > 0:
                    time.sleep(delay_ms / 1000.0)
                ch.basic_ack(delivery_tag=method.delivery_tag)
            except Exception:
                logger.exception("falha ao processar mensagem; reencaminhando para fila")
                ch.basic_nack(delivery_tag=method.delivery_tag, requeue=True)

        channel.basic_qos(prefetch_count=prefetch)
        channel.basic_consume(queue=_queue_name(), on_message_callback=callback)
        channel.start_consuming()


def _payload_to_event(payload: dict) -> LancamentoRegistrado:
    return LancamentoRegistrado(
        id=payload["id"],
        business_date=date.fromisoformat(payload["business_date"]),
        tipo_lancamento_id=payload["tipo_lancamento_id"],
        natureza=Natureza(payload["natureza"]),
        valor=Decimal(payload["valor"]),
        descricao=payload["descricao"],
        filial_id=payload["filial_id"],
        usuario_id=payload["usuario_id"],
        status=payload["status"],
        idempotency_key=payload["idempotency_key"],
        correlation_id=payload["correlation_id"],
        created_at=datetime.fromisoformat(payload["created_at"].replace("Z", "+00:00")),
    )
