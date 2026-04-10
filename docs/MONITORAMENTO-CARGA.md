# Monitoramento de Carga

## Objetivo

Definir e operar uma stack leve de observabilidade para testes massivos, com coleta de metricas de backends, RabbitMQ, PostgreSQL e containers em tempo real.

## Componentes adicionados

- Prometheus (`:9090`) para coleta e consulta de metricas.
- Grafana (`:3001`) para visualizacao com dashboard inicial.
- cAdvisor (`:8080`) para metricas de containers.
- `postgres-exporter` para `postgres-lancamentos` e `postgres-consolidado`.
- `rabbitmq-exporter` para filas, consumidores e backlog.

## Endpoints e targets de scrape

- `svc-lancamentos:8000/metrics`
- `svc-consolidado:8001/metrics`
- `rabbitmq-exporter:9419/metrics`
- `postgres-exporter-lancamentos:9187/metrics`
- `postgres-exporter-consolidado:9187/metrics`
- `cadvisor:8080/metrics`

Configuracao em: `monitoring/prometheus/prometheus.yml`.

## Como subir

Na raiz do repositorio:

```bash
docker compose up --build
```

## Como acessar

- Prometheus: `http://localhost:9090`
- Grafana: `http://localhost:3001` (usuario `admin`, senha `admin`)
- cAdvisor: `http://localhost:8080`
- RabbitMQ UI: `http://localhost:15672`

## Dashboard inicial

Provisionado automaticamente em Grafana:

- arquivo: `monitoring/grafana/dashboards/mvp-carga-inicial.json`
- folder: `Carga`
- foco inicial:
  - req/s e tendencias de API
  - cache hit/miss no consolidado
  - backlog em fila RabbitMQ
  - uso de CPU/memoria por container

## Uso recomendado durante carga

1. Confirmar estado `UP` dos targets no Prometheus (`Status -> Targets`).
2. Abrir dashboard `MVP Carga Inicial` no Grafana.
3. Rodar o cenario de carga.
4. Registrar evidencias de picos, latencia e erro.
5. Exportar consultas/graficos relevantes para o relatorio final.

## Limites desta fase

- Sem tracing distribuido.
- Sem stack pesada de logs (ELK/Loki/Tempo/Jaeger).
- Dashboards sao baseline e podem ser refinados conforme os cenarios de carga.
