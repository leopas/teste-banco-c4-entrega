# CRP-004 — integração local, docker compose e observabilidade mínima

## Branch
`crp-004-integracao-local-observabilidade`

## Objetivo
Subir a solução completa localmente com os dois serviços, broker, persistência e observabilidade mínima.

## Escopo
- criar `docker-compose.yml` na raiz;
- integrar `svc-lancamentos` e `svc-consolidado`;
- configurar broker local;
- configurar bancos locais;
- padronizar variáveis de ambiente;
- adicionar logs estruturados, `correlation_id`, health/readiness e métricas básicas.

## Zona proibida
- não implantar tracing distribuído completo;
- não introduzir infraestrutura específica de cloud;
- não adicionar stack de observabilidade exagerada.

## Testes obrigatórios
- smoke local de subida dos serviços;
- validação de health checks;
- fluxo básico: registrar lançamento e consultar consolidado depois do processamento.

## Preparação para integração/E2E
- expor endpoints e portas estáveis no compose;
- criar script de bootstrap para dados seed;
- preparar ambiente para Playwright via URL única do frontend.

## DoD
- `docker compose up` sobe ambiente funcional;
- fluxo mínimo end-to-end local está demonstrável;
- logs e métricas básicas disponíveis;
- instruções de execução documentadas.

## Prompt sugerido
Implemente o CRP-004 na branch `crp-004-integracao-local-observabilidade`. Monte o ambiente local completo com docker compose, broker, persistência e os dois serviços integrados. Inclua logs estruturados, correlation_id, health/readiness e métricas mínimas. Adicione smoke tests simples e deixe o ambiente pronto para testes integrados e E2E.

## Execucao atual

### Resumo objetivo
- objetivo: subir localmente os dois servicos com broker, persistencia e observabilidade minima;
- escopo: `docker-compose.yml`, Dockerfiles, `Postgres + RabbitMQ`, `health`, `ready`, logs com `correlation_id`, metricas basicas e scripts de bootstrap/smoke;
- zona proibida: sem tracing distribuido completo, sem stack de observabilidade exagerada, sem cloud-specific;
- testes obrigatorios: smoke de subida, health checks e fluxo de registrar lancamento seguido de consulta do consolidado;
- DoD: compose funcional, fluxo local demonstravel, logs/metricas disponiveis e instrucoes documentadas.

### Evidencias implementadas
- compose e containers adicionados na raiz e nos dois servicos;
- adapters reais opcionais de `Postgres` e `RabbitMQ` adicionados sem quebrar os testes unitarios;
- endpoints `/ready` e `/metrics` adicionados nos servicos;
- scripts `scripts/bootstrap_local.py` e `scripts/smoke_local.py` preparados.

### Observacao de validacao
- a execucao de `docker compose up --build` ficou bloqueada no ambiente atual porque o daemon Docker local nao estava acessivel no momento da verificacao.
