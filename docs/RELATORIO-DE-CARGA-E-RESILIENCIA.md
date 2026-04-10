# Relatorio de Carga e Resiliencia

## Objetivo do experimento

Avaliar a solucao sob carga massiva e cenarios de resiliencia para sustentar discussao tecnica em banca, com foco em throughput, latencia, erro e comportamento em falha controlada.

## Ambiente e composicao

- Arquitetura do MVP com `svc-lancamentos`, `svc-consolidado`, RabbitMQ, PostgreSQL e UI/proxy.
- Stack de observabilidade para carga: Prometheus, Grafana, cAdvisor e exporters.
- Suite de carga em `load-tests/` com k6 (execucao via container `grafana/k6` quando necessario).

**Evidencia no repositorio publico:** numeros consolidados e tabelas resumidas em `evidencias-carga/public/*.md`. Dumps brutos de execucao (JSON k6, Prometheus, logs) permanecem **fora do Git**; ver `evidencias-carga/README.md` e `.gitignore`.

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

### Cenario 4 — Fila RabbitMQ: cresce e drena
- Script: `load-tests/run-queue-backlog-evidence.ps1`
- Objetivo: evidenciar backlog real no RabbitMQ com `svc-consolidado` parado (crescimento) e drenagem apos retorno (sem carga extra na fase de drenagem), com represamento opcional do consumidor.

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
- Status: **avaliado** (rodada de referencia executada localmente; reproduzivel via `load-tests/`).
- Resumo numerico versionado: [evidencias-carga/public/carga-principal-resumo.md](../evidencias-carga/public/carga-principal-resumo.md)
  - throughput: **85.10 req/s** (`102124` requests);
  - latencia: **p95 26.01 ms**, media `11.24 ms`;
  - checks da regra de status: `100%` de sucesso.

### `svc-consolidado`
- Status: **avaliado** (rodada de referencia executada localmente).
- Resumo numerico versionado: [evidencias-carga/public/carga-principal-resumo.md](../evidencias-carga/public/carga-principal-resumo.md)
  - throughput: **50.01 req/s** (`30003` requests);
  - latencia: **p95 13.08 ms**, media `7.31 ms`;
  - checks dos cenarios de leitura: `100%` de sucesso.

### RabbitMQ
- Status: **avaliado** (cenario de fila com serie temporal e amostras de profundidade).
- Resumo: [evidencias-carga/public/resiliencia-resumo.md](../evidencias-carga/public/resiliencia-resumo.md)
  - amostragem de profundidade (management API), arquivo tipico `queue-depth-poll.jsonl` na saida **local** do script;
    - amostras: **30**
    - minimo: **0**
    - maximo: **1710**
    - primeira amostra (inicio da fase monitorada): **1710**
    - ultima amostra: **0**
  - serie Prometheus (`queue-ready-range` / `rabbitmq_queue_messages_ready{queue="lancamentos.registrados"}`), na saida **local**:
    - pontos: **44**
    - minimo: **0**
    - maximo: **1637**
    - primeira amostra: **0**
    - ultima amostra: **0**

### PostgreSQL (`lancamentos` / `consolidado`)
- Status: **avaliado parcialmente** (stack com exporters em execucao nas rodadas de referencia).
- Evidencias: exporters em estado `UP`; snapshots de recursos em saida local do runner (pasta ignorada pelo Git).

### UI / proxy
- Status: **avaliado indiretamente** (stack ativa durante cenarios e endpoint de metricas exposto).
- Contexto: [evidencias-carga/public/baseline-resumo.md](../evidencias-carga/public/baseline-resumo.md)

## Validacao do requisito de 50 RPS

- Criterio alvo: 50 RPS sustentados no consolidado com ate 5% de erro.
- Resultado observado (rodada de referencia, extraida de sumario k6 local):
  - `http_reqs.rate`: **50.0065 req/s**;
  - `http_req_duration p95`: **13.08 ms**.
- Decisao: **passou** no criterio de throughput e latencia do cenario de leitura.

## Resiliencia com queda do consolidado

- Criterio alvo: escrita no lancamentos segue funcional com recuperacao observavel apos religar consolidado.
- Resultado observado (rodada de referencia): ver [evidencias-carga/public/resiliencia-resumo.md](../evidencias-carga/public/resiliencia-resumo.md)
  - throughput durante falha: **48.11 req/s**;
  - latencia p95: **24.21 ms**;
  - checks do cenario: `100%` na regra de status configurada na epoca.
- Evidencia de recuperacao: `svc-consolidado` reiniciado ao final do cenario com container ativo novamente (log de execucao da suite).
- Decisao: **passou parcialmente** (resiliencia funcional validada, com necessidade de refinamento da interpretacao de `http_req_failed` em cenarios com resposta degradada).

## Cenario de fila — evidencia de backlog (sobe e desce)

### Metodo (reproduzivel)

Script: `load-tests/run-queue-backlog-evidence.ps1`

Fases:
1. `docker compose stop svc-consolidado` + escrita autenticada (k6) para publicar eventos com **HTTP 201**.
2. `docker compose up -d --force-recreate svc-consolidado` com represamento:
   - `APP_CONSUMER_DELAY_MS` (ex.: `500ms` por mensagem)
   - `APP_CONSUMER_PREFETCH` menor na fase de “throttle” (ex.: `20`)
3. remover represamento:
   - `APP_CONSUMER_DELAY_MS=0`
   - `APP_CONSUMER_PREFETCH` maior na drenagem (ex.: `800`)
4. aguardar drenagem monitorando `messages_ready + messages_unacknowledged` via management API (`queue-depth-poll.jsonl` na saida local).
5. exportar `query_range` no Prometheus (quando disponivel) para curva auditavel.

Parametros usados na rodada citada (detalhes em `run-metadata.json` gerado **localmente** pelo script):
- `consumer_delay_ms`: **500**
- `throttle_prefetch`: **20**
- `drain_prefetch`: **800**
- `growth_duration`: **30s** (`k6/growth.json`: **966** requests, **~31.93 req/s**, p95 **~568.82 ms**)
- `throttle_duration`: **20s** (`k6/throttled.json`: **593** requests, **~29.20 req/s**, p95 **~298.62 ms**)
- criterio de parada: `total <= 5` mensagens (atingido: **0**)

### Interpretacao tecnica

- Com o `svc-consolidado` parado, a fila acumula mensagens publicadas pelo `svc-lancamentos` (crescimento).
- Com o consumidor de volta, o backlog tende a drenar quando a taxa de consumo supera a taxa de entrada; neste roteiro, a fase de drenagem **nao mantem k6 ativo**, isolando o efeito do consumidor.
- O represamento (`APP_CONSUMER_DELAY_MS` + `APP_CONSUMER_PREFETCH`) existe para tornar o fenomeno visivel em janelas curtas de teste (nao e regra de negocio).

### Ajustes de implementacao necessarios para a evidencia fechar

- `svc-consolidado` deixou de executar `ping_broker()` a cada `/ready` (healthcheck frequente abria conexao AMQP repetidamente e competia com o consumidor).
- `PostgresConsolidadoRepository` passa a persistir o consolidado “geral” com `filial_id` sentinel `""` no Postgres (PK composta nao aceita `NULL`), mapeando de volta para `null` no dominio na leitura.
- `RabbitMqConsumer` passa a tratar falha de processamento com `basic_nack(requeue=True)` para evitar “sumir mensagem” em caso de erro transiente (com risco de loop se houver bug persistente — monitorar DLQ em evolucoes).

## Graficos e snapshots

- Reproducao: executar os roteiros em `docs/TESTE-DE-CARGA.md`; artefatos brutos ficam em diretorios locais com timestamp sob `evidencias-carga/` (ignorados pelo Git).
- Leitura consolidada: tabelas em `evidencias-carga/public/` e este relatorio.

## Gargalos observados

- Sob carga, healthcheck e operacoes auxiliares que abrem conexoes AMQP com alta frequencia podem degradar o consumidor; a evidencia deste cenario depende de consumidor estavel.
- Cenarios de resiliencia precisam separar “degradacao esperada” de “falha real” ao interpretar `http_req_failed`.

## Limitacoes

- Dumps completos de `evidencias-carga/` nao fazem parte do pacote publico versionado; apenas `README.md` e `public/` sao rastreados (ver `.gitignore`).
- `basic_nack(requeue=True)` nao substitui estrategia madura de DLQ/reprocessamento; e um mecanismo de seguranca do MVP para testes.

## Conclusao executiva (honesta)

**Estado atual:** validacao empirica executada com evidencias locais. O requisito de **50 RPS no consolidado foi atendido** no cenario de leitura massiva. O cenario de resiliencia historico validou continuidade operacional da escrita durante queda controlada do consolidado, com necessidade de refinamento analitico do criterio `http_req_failed`.

O cenario de fila fecha a lacuna mais importante para banca: **backlog do RabbitMQ cresce com consolidado indisponivel/represado e retorna a zero apos retorno/remocao do represamento**, com serie temporal exportada e roteiro reproduzivel.
