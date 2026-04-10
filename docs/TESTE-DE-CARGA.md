# Teste de Carga e Resiliencia (k6)

## Objetivo

Executar cenarios massivos reproduziveis com coleta automatizada de evidencias para throughput, latencia, erro e resiliencia operacional.

## Estrutura

- `load-tests/lancamentos-write.js`
- `load-tests/consolidado-read.js`
- `load-tests/resilience-consolidado-down.js`
- `load-tests/run-load-tests.ps1`
- `load-tests/run-queue-backlog-evidence.ps1` (CRP-023 — fila cresce e drena)

## Cenarios

1. Escrita massiva (`lancamentos-write.js`)
   - carga de escrita com operadores simulados.
2. Leitura massiva (`consolidado-read.js`)
   - 50 RPS agregados (30 geral + 20 por filial).
3. Resiliencia (`resilience-consolidado-down.js`)
   - queda do `svc-consolidado` durante escrita no `svc-lancamentos` e religamento.

4. Resiliencia com evidencia de backlog no RabbitMQ (CRP-023)
   - parada do `svc-consolidado` + escrita autenticada (k6 em container) para crescer `messages_ready`
   - retorno do `svc-consolidado` com `APP_CONSUMER_DELAY_MS` (represar consumo) e `APP_CONSUMER_PREFETCH` (vazao)
   - remocao do delay + espera ate drenar (amostragem via API de management do RabbitMQ + `query_range` no Prometheus quando disponivel)

## Como executar ponta a ponta

Pre-requisitos:

- Docker Desktop ativo
- k6 instalado e no PATH
- stack de observabilidade do CRP-019 disponivel no compose

Comando:

```powershell
.\load-tests\run-load-tests.ps1
```

### CRP-023 — evidencia de fila (recomendado para banca)

Pre-requisitos:

- Docker Desktop ativo
- portas `8000` (lancamentos), `15672` (RabbitMQ management) e `9090` (Prometheus) acessiveis no host durante a coleta

Comando (ajuste duracoes conforme necessidade):

```powershell
docker compose exec -T rabbitmq rabbitmqctl purge_queue -p / lancamentos.registrados
.\load-tests\run-queue-backlog-evidence.ps1 `
  -GrowthDuration 30s `
  -ThrottleDuration 20s `
  -ConsumerDelayMs 500 `
  -ThrottlePrefetch 20 `
  -DrainPrefetch 800 `
  -DrainWaitSeconds 240 `
  -DrainPollSeconds 5 `
  -DrainTargetMessages 5
```

Artefatos (local, fora do git — ver `.gitignore`):

- `evidencias-carga/backlog-<timestamp>/k6/*.json`
- `evidencias-carga/backlog-<timestamp>/prometheus/*.json` (+ `queue-depth-poll.jsonl`)
- `evidencias-carga/backlog-<timestamp>/logs/*.log`
- `evidencias-carga/backlog-<timestamp>/run-metadata.json`

## Artefatos gerados

Em `load-tests/artifacts/`:

- `k6/*.json` (sumarios dos cenarios)
- `prometheus/*.json` (queries relevantes)
- `docker-stats/*.csv`
- `logs/*.log`

## Observacoes importantes

- Este fluxo nao forja resultados: os dados saem dos cenarios executados.
- Artefatos pesados ficam fora do versionamento.
- O cenario de leitura massiva e o primeiro candidato para validacao do requisito de 50 RPS.
