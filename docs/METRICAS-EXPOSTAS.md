# Metricas Expostas para Carga

## Backend `svc-lancamentos`

- `lancamentos_http_requests_total{method,route,status_code}`
- `lancamentos_http_request_duration_seconds{method,route}`
- `lancamentos_registrados_total`
- `lancamentos_persist_failures_total`
- `lancamentos_event_publish_failures_total`

Endpoint de exposicao: `GET /metrics`.

## Backend `svc-consolidado`

- `consolidado_http_requests_total{method,route,status_code}`
- `consolidado_http_request_duration_seconds{method,route}`
- `consolidado_events_processed_total`
- `consolidado_events_duplicate_total`
- `consolidado_cache_hits_total`
- `consolidado_cache_misses_total`
- `consolidado_event_processing_duration_seconds`
- `consolidado_backlog_estimated`

Endpoint de exposicao: `GET /api/metrics`.

### Parametros operacionais (MVP / testes de carga)

Estes parametros nao aparecem como metricas, mas impactam diretamente backlog e latencia do consumo:

- `APP_CONSUMER_DELAY_MS`: atraso artificial por mensagem no consumidor (util para evidenciar fila crescendo em janelas curtas).
- `APP_CONSUMER_PREFETCH`: `basic_qos(prefetch_count=...)` do consumidor AMQP (ajusta paralelismo de entrega).

## UI / Proxy Next

- `ui_proxy_requests_total{method,route,target,status_code}`
- `ui_proxy_request_duration_seconds{method,route,target}`

Endpoint de exposicao: `GET /api/metrics`.

## Semantica rapida

- Contadores (`*_total`) sao cumulativos desde o start do processo.
- Histogramas (`*_duration_seconds`) suportam p50/p95/p99 via PromQL.
- `consolidado_backlog_estimated` e gauge inicial de referencia em modo MVP.
