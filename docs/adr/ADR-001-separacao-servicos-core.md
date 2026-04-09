# ADR-001 — separação dos serviços core

## Status
Aceita

## Contexto
O teste exige dois serviços principais e explicita que o serviço de lançamentos não pode ficar indisponível se o consolidado cair.

## Decisão
Adotar dois serviços core:
- `svc-lancamentos`
- `svc-consolidado`

Catálogo de tipos, autenticação simples e auditoria básica permanecem internos ao `svc-lancamentos` na v1.

## Consequências
### Positivas
- atende o requisito principal de disponibilidade por desenho;
- facilita demonstrar bounded contexts e responsabilidades claras;
- permite evolução incremental.

### Negativas
- há comunicação distribuída entre serviços;
- exige contrato de integração e testes específicos.
