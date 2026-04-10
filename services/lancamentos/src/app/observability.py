from __future__ import annotations

from prometheus_client import Counter, Histogram

lancamentos_http_requests_total = Counter(
    "lancamentos_http_requests_total",
    "Total de requests HTTP do svc-lancamentos.",
    ["method", "route", "status_code"],
)

lancamentos_http_request_duration_seconds = Histogram(
    "lancamentos_http_request_duration_seconds",
    "Latencia de requests HTTP do svc-lancamentos em segundos.",
    ["method", "route"],
    buckets=(0.01, 0.025, 0.05, 0.1, 0.2, 0.5, 1, 2, 5),
)

lancamentos_registrados_total = Counter(
    "lancamentos_registrados_total",
    "Total de lancamentos registrados com sucesso.",
)

lancamentos_persist_failures_total = Counter(
    "lancamentos_persist_failures_total",
    "Falhas de persistencia durante registro de lancamento.",
)

lancamentos_event_publish_failures_total = Counter(
    "lancamentos_event_publish_failures_total",
    "Falhas de publicacao de evento LancamentoRegistrado.",
)
