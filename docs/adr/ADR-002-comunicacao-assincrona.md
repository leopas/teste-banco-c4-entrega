# ADR-002 — comunicação assíncrona entre lançamentos e consolidado

## Status
Aceita

## Contexto
O consolidado depende dos lançamentos, mas não pode bloquear a operação transacional.

## Decisão
Usar comunicação assíncrona via broker/fila entre `svc-lancamentos` e `svc-consolidado`.

## Consequências
### Positivas
- desacoplamento de disponibilidade;
- absorção melhor de picos;
- evolução futura para retry, DLQ e outbox.

### Negativas
- consistência eventual no consolidado;
- necessidade de consumidor idempotente.

## Fora do MVP
- outbox pattern;
- CDC;
- sync offline.

Esses itens ficam registrados em arquitetura de transição/evolução.
