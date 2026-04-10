# KPIs, SLIs e Contrato de Medicao

## 1) Objetivo

Definir o contrato de medicao para testes massivos do projeto, incluindo KPIs por camada, semantica das metricas, origem dos dados, ferramenta de coleta, criterio de aceite e evidencias esperadas.

## 2) Escopo de medicao

Camadas cobertas:

- `svc-lancamentos`
- `svc-consolidado`
- `rabbitmq`
- `postgres-lancamentos`
- `postgres-consolidado`
- `ui` (proxy Next)
- containers em geral

## 3) Cenarios de teste onde os KPIs serao aplicados

- Escrita massiva em lancamentos.
- Leitura massiva no consolidado.
- Falha controlada do consolidado com continuidade de escrita no lancamentos.

## 4) Nomenclatura padrao

Padrao adotado:

- `<dominio>_<alvo>_<metrica>_<unidade?>`
- contadores com sufixo `_total`
- histogramas de latencia com sufixo `_seconds`
- gauges sem sufixo obrigatorio

Exemplos:

- `lancamentos_http_requests_total`
- `lancamentos_http_request_duration_seconds`
- `consolidado_cache_hits_total`
- `ui_proxy_requests_total`

## 5) Criterios de aceite (SLOs de referencia para a banca)

Os criterios abaixo sao alvo inicial para validacao; resultado real sera registrado no relatorio de carga:

- Consolidado leitura: sustentar **50 RPS** com taxa de erro <= **5%**.
- `svc-lancamentos` escrita: taxa de erro <= **2%** no cenario sem falha induzida.
- Latencia p95 de leitura consolidado <= **800 ms** em carga nominal do experimento.
- Em falha controlada do consolidado, escrita no lancamentos deve permanecer operacional (degradacao aceitavel sem indisponibilidade total).

## 6) KPIs por camada

### 6.1 `svc-lancamentos`

- Throughput (`requests/s`)
- Latencia p50/p95/p99 por rota
- Taxa de erro por rota/status
- Total de lancamentos registrados
- Falhas de persistencia
- Falhas de publicacao de evento

### 6.2 `svc-consolidado`

- Throughput (`requests/s`)
- Latencia p50/p95/p99 por rota
- Taxa de erro por rota/status
- Tempo de processamento de evento (quando instrumentado)
- Backlog percebido/gauge de fila (quando disponivel)
- Cache hit/miss
- Eventos duplicados descartados

### 6.3 RabbitMQ

- Mensagens publicadas por segundo
- Mensagens consumidas por segundo
- Profundidade de fila
- Consumidores ativos
- `messages_ready` vs `messages_unacked`

### 6.4 PostgreSQL (`lancamentos` e `consolidado`)

- Conexoes ativas
- TPS
- Latencia de query
- Locks relevantes
- CPU/memoria do container do banco

### 6.5 UI / proxy Next

- Tempo de resposta das rotas proxy (`/app/api/*`)
- Taxa de erro por rota proxy

### 6.6 Containers

- CPU
- Memoria
- Network I/O
- Restart count

## 7) Matriz KPI -> origem -> ferramenta -> evidencia

| KPI | Origem | Ferramenta de coleta | Evidencia |
|---|---|---|---|
| `lancamentos_http_requests_total` | `/metrics` do `svc-lancamentos` | Prometheus/Grafana | Serie temporal por rota e status |
| `lancamentos_http_request_duration_seconds` | `/metrics` do `svc-lancamentos` | Prometheus/Grafana | p50/p95/p99 por janela |
| `lancamentos_registrados_total` | `svc-lancamentos` | Prometheus/Grafana | Curva acumulada durante carga |
| `lancamentos_persist_failures_total` | `svc-lancamentos` | Prometheus/Grafana + logs | Contador e correlacao com erro |
| `lancamentos_event_publish_failures_total` | `svc-lancamentos` | Prometheus/Grafana + logs | Picos durante degradacao |
| `consolidado_http_requests_total` | `/metrics` do `svc-consolidado` | Prometheus/Grafana | Throughput de leitura |
| `consolidado_http_request_duration_seconds` | `/metrics` do `svc-consolidado` | Prometheus/Grafana | Latencia por endpoint |
| `consolidado_events_processed_total` | `svc-consolidado` | Prometheus/Grafana | Volume processado |
| `consolidado_events_duplicate_total` | `svc-consolidado` | Prometheus/Grafana | Duplicatas descartadas |
| `consolidado_cache_hits_total` / `misses` | `svc-consolidado` | Prometheus/Grafana | Razao de acerto de cache |
| Queue depth | API metrics RabbitMQ | Prometheus/Grafana | Profundidade em picos |
| Postgres conexoes/TPS | exporter Postgres | Prometheus/Grafana | Saturacao de banco |
| `ui_proxy_requests_total` | Instrumentacao no Next | Prometheus/Grafana | Taxa de sucesso por rota proxy |
| `ui_proxy_request_duration_seconds` | Instrumentacao no Next | Prometheus/Grafana | Latencia p95 proxy |
| CPU/mem/network/restart | cAdvisor | Prometheus/Grafana | Saude de containers |

## 8) Separacao de KPI funcional, tecnico e infra

- Funcional: lancamentos registrados, eventos processados, duplicados descartados.
- Tecnico: throughput HTTP, latencia por rota, taxa de erro, cache hit/miss.
- Infra: fila RabbitMQ, conexoes/TPS de Postgres, CPU/memoria/restart de containers.

## 9) Evidencias esperadas por execucao

- Sumario de carga (k6) por cenario.
- Export de metricas/consultas chave do Prometheus.
- Dashboards/snapshots do Grafana.
- `docker stats` amostrado no periodo.
- Logs relevantes de incidentes e recuperacao.

## 10) Limites deste documento

- Nao instala stack de observabilidade.
- Nao executa carga.
- Nao apresenta resultado numerico observado.
