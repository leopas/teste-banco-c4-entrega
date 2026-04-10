from __future__ import annotations

from prometheus_client import Counter, Gauge, Histogram

consolidado_http_requests_total = Counter(
    "consolidado_http_requests_total",
    "Total de requests HTTP do svc-consolidado.",
    ["method", "route", "status_code"],
)

consolidado_http_request_duration_seconds = Histogram(
    "consolidado_http_request_duration_seconds",
    "Latencia de requests HTTP do svc-consolidado em segundos.",
    ["method", "route"],
    buckets=(0.01, 0.025, 0.05, 0.1, 0.2, 0.5, 1, 2, 5),
)

consolidado_events_processed_total = Counter(
    "consolidado_events_processed_total",
    "Total de eventos de lancamento processados.",
)

consolidado_events_duplicate_total = Counter(
    "consolidado_events_duplicate_total",
    "Total de eventos duplicados descartados.",
)

consolidado_cache_hits_total = Counter(
    "consolidado_cache_hits_total",
    "Total de cache hits no consolidado.",
)

consolidado_cache_misses_total = Counter(
    "consolidado_cache_misses_total",
    "Total de cache misses no consolidado.",
)

consolidado_event_processing_duration_seconds = Histogram(
    "consolidado_event_processing_duration_seconds",
    "Tempo de processamento de evento de lancamento em segundos.",
    buckets=(0.001, 0.005, 0.01, 0.05, 0.1, 0.25, 0.5, 1),
)

consolidado_backlog_estimated = Gauge(
    "consolidado_backlog_estimated",
    "Estimativa de backlog local no consolidado (placeholder para modo MVP).",
)
