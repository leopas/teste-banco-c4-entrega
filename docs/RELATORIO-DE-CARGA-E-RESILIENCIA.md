# Relatorio de Carga e Resiliencia

## Objetivo do experimento

Avaliar a solucao sob carga massiva e cenarios de resiliencia para sustentar discussao tecnica em banca, com foco em throughput, latencia, erro e comportamento em falha controlada.

## Ambiente e composicao

- Arquitetura do MVP com `svc-lancamentos`, `svc-consolidado`, RabbitMQ, PostgreSQL e UI/proxy.
- Stack de observabilidade prevista para carga: Prometheus, Grafana, cAdvisor e exporters.
- Suite de carga prevista em `load-tests/` com k6.

## Carga aplicada

### Cenario 1 — Escrita massiva
- Script: `load-tests/lancamentos-write.js`
- Objetivo: exercitar registro de debitos/creditos em volume.

### Cenario 2 — Leitura massiva
- Script: `load-tests/consolidado-read.js`
- Objetivo: validar sustentacao de 50 RPS no consolidado.

### Cenario 3 — Resiliencia com queda do consolidado
- Script: `load-tests/resilience-consolidado-down.js`
- Objetivo: observar continuidade da escrita no `svc-lancamentos` e recuperacao do consolidado.

## KPIs observados (contrato)

Referencia em `docs/KPIS-E-SLOS.md`:

- throughput e latencia p50/p95/p99 por servico;
- taxa de erro;
- backlog e filas no RabbitMQ;
- conexoes/TPS/latencia em PostgreSQL;
- latencia e erro no proxy UI;
- CPU/memoria/network/restarts de containers.

## Resultado por servico

### `svc-lancamentos`
- Status: **nao avaliado nesta branch** (sem execucao de carga registrada aqui).
- Evidencia esperada: sumario k6 + metricas Prometheus.

### `svc-consolidado`
- Status: **nao avaliado nesta branch**.
- Evidencia esperada: req/s, p95 e taxa de erro em janela sustentada.

### RabbitMQ
- Status: **nao avaliado nesta branch**.
- Evidencia esperada: `messages_ready`, `messages_unacked`, consumidores ativos e backlog.

### PostgreSQL (`lancamentos` / `consolidado`)
- Status: **nao avaliado nesta branch**.
- Evidencia esperada: conexoes, TPS, latencia de query e locks.

### UI / proxy
- Status: **nao avaliado nesta branch**.
- Evidencia esperada: latencia e erro das rotas server-side.

## Validacao do requisito de 50 RPS

- Resultado atual: **pendente de execucao empirica nesta branch**.
- Criterio alvo: 50 RPS sustentados no consolidado com ate 5% de erro.
- Decisao atual: **nao concluido ainda (sem dados reais anexados)**.

## Resiliencia com queda do consolidado

- Resultado atual: **pendente de execucao empirica nesta branch**.
- Criterio alvo: escrita no lancamentos segue funcional com recuperacao observavel apos religar consolidado.
- Decisao atual: **nao concluido ainda (sem evidencias reais anexadas)**.

## Graficos e snapshots

Quando executar a suite de carga, anexar/referenciar:

- consultas exportadas do Prometheus;
- snapshots de dashboard do Grafana;
- sumarios k6 em JSON;
- `docker stats` e logs relevantes.

## Gargalos observados

Sem execucao de carga registrada nesta branch, nao ha gargalos empiricos confirmados.

## Limitacoes

- Este relatorio nao mistura hipotese com resultado real.
- Sem rodada de carga executada nesta branch, conclusoes quantitativas ficam bloqueadas.
- A estrutura de teste e coleta deve ser executada para fechamento numerico.

## Conclusao executiva (honesta)

**Estado atual:** passou parcialmente no aspecto de preparacao (contrato de KPI, instrumentacao e roteiro), mas **nao passou ainda na validacao empirica de carga/resiliencia** por ausencia de resultados medidos nesta branch.

Para conclusao final de banca, executar os cenarios de carga e atualizar este documento com os numeros reais e evidencias correspondentes.
