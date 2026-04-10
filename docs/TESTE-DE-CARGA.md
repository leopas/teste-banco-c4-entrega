# Teste de Carga e Resiliencia (k6)

## Objetivo

Executar cenarios massivos reproduziveis com coleta automatizada de evidencias para throughput, latencia, erro e resiliencia operacional.

## Estrutura

- `load-tests/lancamentos-write.js`
- `load-tests/consolidado-read.js`
- `load-tests/resilience-consolidado-down.js`
- `load-tests/run-load-tests.ps1`

## Cenarios

1. Escrita massiva (`lancamentos-write.js`)
   - carga de escrita com operadores simulados.
2. Leitura massiva (`consolidado-read.js`)
   - 50 RPS agregados (30 geral + 20 por filial).
3. Resiliencia (`resilience-consolidado-down.js`)
   - queda do `svc-consolidado` durante escrita no `svc-lancamentos` e religamento.

## Como executar ponta a ponta

Pre-requisitos:

- Docker Desktop ativo
- k6 instalado e no PATH
- stack de observabilidade do CRP-019 disponivel no compose

Comando:

```powershell
.\load-tests\run-load-tests.ps1
```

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
