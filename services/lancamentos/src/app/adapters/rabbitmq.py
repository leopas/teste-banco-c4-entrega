from __future__ import annotations

import json
import os

import pika


def _connection_parameters() -> pika.ConnectionParameters:
    return pika.URLParameters(
        os.getenv("APP_BROKER_URL", "amqp://guest:guest@localhost:5672/%2F")
    )


def _queue_name() -> str:
    return os.getenv("APP_BROKER_QUEUE", "lancamentos.registrados")


class RabbitMqEventPublisher:
    def publish(self, event_name: str, payload) -> None:
        connection = pika.BlockingConnection(_connection_parameters())
        try:
            channel = connection.channel()
            channel.queue_declare(queue=_queue_name(), durable=True)
            channel.basic_publish(
                exchange="",
                routing_key=_queue_name(),
                body=json.dumps(payload.__dict__).encode("utf-8"),
                properties=pika.BasicProperties(
                    content_type="application/json",
                    delivery_mode=2,
                    headers={"event_name": event_name},
                ),
            )
        finally:
            connection.close()


def ping_broker() -> bool:
    connection = pika.BlockingConnection(_connection_parameters())
    try:
        channel = connection.channel()
        channel.queue_declare(queue=_queue_name(), durable=True)
    finally:
        connection.close()
    return True
