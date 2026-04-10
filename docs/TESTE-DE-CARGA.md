# Teste de Carga e Resiliencia (k6)

## Objetivo

Executar cenarios massivos reproduziveis com coleta automatizada de evidencias para throughput, latencia, erro e resiliencia operacional.

## Estrutura

- `load-tests/lancamentos-write.js`
- `load-tests/consolidado-read.js`
- `load-tests/resilience-consolidado-down.js`
- `load-tests/run-load-tests.ps1`
- `load-tests/run-queue-backlog-evidence.ps1` (cenário fila RabbitMQ: cresce e drena)

## Cenarios

1. Escrita massiva (`lancamentos-write.js`)
   - carga de escrita com operadores simulados.
2. Leitura massiva (`consolidado-read.js`)
   - 50 RPS agregados (30 geral + 20 por filial).
3. Resiliencia (`resilience-consolidado-down.js`)
   - queda do `svc-consolidado` durante escrita no `svc-lancamentos` e religamento.

4. Resiliencia com evidencia de backlog no RabbitMQ (fila cresce e drena)
   - parada do `svc-consolidado` + escrita autenticada (k6 em container) para crescer `messages_ready`
   - retorno do `svc-consolidado` com `APP_CONSUMER_DELAY_MS` (represar consumo) e `APP_CONSUMER_PREFETCH` (vazao)
   - remocao do delay + espera ate drenar (amostragem via API de management do RabbitMQ + `query_range` no Prometheus quando disponivel)

## Como executar ponta a ponta

Pre-requisitos:

- Docker Desktop ativo
- k6 instalado e no PATH
- stack de observabilidade (Prometheus, Grafana, exporters) disponivel no compose

Comando:

```powershell
.\load-tests\run-load-tests.ps1
```

### Cenario de fila — evidencia de backlog (recomendado para banca)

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

Artefatos (local — dumps **nao** versionados; ver `evidencias-carga/README.md` e `.gitignore`):

- sob `evidencias-carga/`, pastas com timestamp criadas pelo script (k6, Prometheus, logs, `run-metadata.json`, etc.);
- resumos aceitos no remoto apenas em `evidencias-carga/public/`.

## Artefatos gerados

Em `load-tests/artifacts/`:

- `k6/*.json` (sumarios dos cenarios)
- `prometheus/*.json` (queries relevantes)
- `docker-stats/*.csv`
- `logs/*.log`

## Observacoes importantes

- Este fluxo nao forja resultados: os dados saem dos cenarios executados.
- Artefatos pesados ficam fora do versionamento; a entrega publica apoia-se em `docs/RELATORIO-DE-CARGA-E-RESILIENCIA.md` e em `evidencias-carga/public/`.
- O cenario de leitura massiva e o primeiro candidato para validacao do requisito de 50 RPS.
