# Resumo — carga principal (escrita e leitura)

Valores consolidados de uma rodada de referência (k6 + stack local), reproduzíveis com `load-tests/run-load-tests.ps1` e cenários em `load-tests/*.js`. Detalhes e limitações: [docs/RELATORIO-DE-CARGA-E-RESILIENCIA.md](../../docs/RELATORIO-DE-CARGA-E-RESILIENCIA.md).

## Escrita — `svc-lancamentos`

| Indicador | Valor observado (rodada de referência) |
|-----------|----------------------------------------|
| Throughput | ~85,1 req/s |
| Requisições | 102 124 |
| Latência p95 | ~26 ms |
| Latência média | ~11 ms |
| Checks de status | 100% sucesso |

## Leitura — `svc-consolidado` (50 RPS alvo)

| Indicador | Valor observado (rodada de referência) |
|-----------|----------------------------------------|
| Throughput | ~50,0 req/s |
| Requisições | 30 003 |
| Latência p95 | ~13 ms |
| Latência média | ~7 ms |
| Checks | 100% sucesso |
| `http_reqs.rate` (k6) | ~50,007 req/s |

**Critério 50 RPS:** atendido na rodada documentada no relatório principal.
