# Resumo — resiliência (consolidado indisponível e fila RabbitMQ)

## Queda do consolidado durante escrita

Cenário: `load-tests/resilience-consolidado-down.js` (suite em `run-load-tests.ps1`).

| Indicador | Valor observado (rodada de referência) |
|-----------|----------------------------------------|
| Throughput com consolidado fora | ~48,1 req/s |
| Latência p95 | ~24 ms |
| Checks (regra de status da época) | 100% |

**Interpretação:** escrita no lançamentos permanece operacional; decisão registrada como “passou parcialmente” no relatório por causa do refinamento desejado em `http_req_failed` vs. degradação esperada. Ver [docs/RELATORIO-DE-CARGA-E-RESILIENCIA.md](../../docs/RELATORIO-DE-CARGA-E-RESILIENCIA.md).

## Fila — cresce e drena

Cenário: `load-tests/run-queue-backlog-evidence.ps1`.

| Fenômeno | Observação (rodada de referência) |
|----------|-----------------------------------|
| Backlog máximo (amostras management API) | até ~1710 mensagens ready/unacked na janela monitorada |
| Série Prometheus `messages_ready` | pico ~1637; retorno a zero após drenagem |
| Critério de parada | fila efetivamente zerada (≤ limiar configurado no script) |

Parâmetros típicos (exemplos): `APP_CONSUMER_DELAY_MS`, `APP_CONSUMER_PREFETCH`, durações de growth/throttle — constam no relatório principal e no `run-metadata.json` **local** emitido pelo script.
