# ADR-003 — arquitetura hexagonal leve com adapters locais

## Status
Aceita

## Contexto
O projeto precisa ser fácil de testar, rodar localmente e evoluir sem acoplamento prematuro a infraestrutura específica.

## Decisão
Adotar arquitetura hexagonal leve:
- domínio isolado;
- portas explícitas para persistência, mensageria e cache;
- adapters locais/in-memory para testes;
- adapters docker/local para execução do MVP.

## Consequências
### Positivas
- melhora testabilidade;
- simplifica troca de infraestrutura;
- reduz dependência acidental de framework e SDK.

### Negativas
- adiciona disciplina de design;
- exige manter contratos de portas coerentes.

## Deliberação importante
A noção de multi-cloud fica apenas como possibilidade futura, não como objetivo principal deste teste.
