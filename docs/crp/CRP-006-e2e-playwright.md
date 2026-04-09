# CRP-006 — smoke E2E com Playwright/Chromium

## Branch
`crp-006-e2e-playwright-smoke`

## Objetivo
Preparar e automatizar um fluxo E2E mínimo para demonstrar a aplicação funcionando de ponta a ponta.

## Escopo
- criar estrutura `e2e/`;
- configurar Playwright com Chromium;
- criar fluxo de login;
- criar fluxo de cadastro de tipo de lançamento;
- criar fluxo de registro de lançamento;
- criar fluxo de consulta do consolidado.

## Zona proibida
- não transformar E2E em suíte gigante;
- não cobrir cenários marginais nesta etapa;
- não depender de infraestrutura externa.

## Testes E2E obrigatórios
- login com usuário seed;
- cadastro de tipo;
- registro de um crédito;
- consulta do consolidado refletindo o processamento assíncrono;
- validação visual mínima de mensagens de sucesso/erro.

## Preparação para integração contínua
- permitir execução headless;
- documentar comando único de execução;
- desacoplar dados de ambiente via `.env.test`.

## DoD
- fluxo smoke E2E executa em Chromium local;
- cenários principais do MVP ficam demonstráveis;
- documentação orienta como rodar em pipeline futuro.

## Prompt sugerido
Implemente o CRP-006 na branch `crp-006-e2e-playwright-smoke`. Configure Playwright com Chromium para executar um smoke E2E mínimo: login, cadastro de tipo, registro de lançamento e consulta do consolidado. Mantenha a suíte pequena, confiável e apta a rodar localmente e depois em pipeline.
