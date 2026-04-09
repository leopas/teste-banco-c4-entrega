# CRP-000 — contexto, modelagem e baseline arquitetural

## Branch
`crp-000-contexto-modelagem-baseline`

## Objetivo
Consolidar a leitura do desafio, registrar hipóteses, readequar a modelagem e fixar ADRs coerentes com o teste.

## Escopo
- criar `README.md` inicial;
- criar pasta `docs/`;
- registrar contexto do desafio;
- registrar modelagem readequada;
- registrar arquitetura alvo, transição e roadmap;
- escrever ADR-001 a ADR-004.

## Zona proibida
- não implementar features de negócio;
- não introduzir multi-cloud como centro do projeto;
- não documentar offline-first como parte obrigatória do MVP.

## Testes mínimos
- validação de links internos do README e docs;
- checagem de estrutura do repositório.

## Preparação para integração/E2E
- reservar pasta `e2e/`;
- declarar convenção de environment variables;
- declarar fluxos que serão cobertos por smoke E2E.

## DoD
- todos os documentos-base presentes no repositório;
- ADRs escritas e consistentes entre si;
- README orientando execução local e visão do projeto.

## Prompt sugerido
Implemente o CRP-000 no repositório `teste-banco-c4` seguindo Vibecoding Industrial. Crie a branch `crp-000-contexto-modelagem-baseline`. Gere README, docs de contexto, modelagem readequada, arquitetura alvo do MVP, arquitetura de transição, roadmap de evolução e ADR-001 a ADR-004. Não introduza overengineering; tudo que for sofisticado demais deve ir para transição ou evolução. Inclua checagem simples de consistência documental e prepare a estrutura para integração e E2E.
