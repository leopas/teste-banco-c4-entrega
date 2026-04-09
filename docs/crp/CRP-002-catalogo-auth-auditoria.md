# CRP-002 — catálogo de tipos, autenticação simples e auditoria básica

## Branch
`crp-002-catalogo-auth-auditoria`

## Objetivo
Completar o `svc-lancamentos` com catálogo de tipos, autenticação simples via JWT e RBAC mínimo.

## Escopo
- CRUD básico de tipos de lançamento;
- autenticação simples para ambiente do teste;
- RBAC por perfil;
- auditoria append-only básica;
- filtros de consulta por perfil e filial.

## Zona proibida
- não separar auth service;
- não implementar OIDC/JWKS completo;
- não implementar autenticação offline.

## Testes unitários obrigatórios
- emissão e validação de token;
- restrição por perfil;
- operador vendo apenas seus lançamentos;
- supervisor vendo sua filial;
- dono vendo visão total;
- gravação de auditoria por operação.

## Preparação para integração/E2E
- criar usuários seed para ambiente local;
- manter rotas previsíveis para login e consulta;
- garantir respostas estáveis para automação Playwright.

## DoD
- login funcional em ambiente local;
- catálogo de tipos operacional;
- RBAC básico coberto por testes;
- auditoria mínima registrada.

## Prompt sugerido
Implemente o CRP-002 na branch `crp-002-catalogo-auth-auditoria`. Evolua o `svc-lancamentos` com catálogo de tipos, autenticação simples por JWT, RBAC por perfil e auditoria append-only básica. Priorize simplicidade defensável. Adicione testes unitários completos e prepare dados seed e contratos estáveis para futura automação integrada e E2E.

## Execucao atual

### Resumo objetivo
- objetivo: completar o `svc-lancamentos` com login JWT simples, catalogo de tipos, RBAC minimo e auditoria append-only;
- escopo: login local por seeds, listagem e gestao basica de tipos, consulta de lancamentos por escopo do perfil e trilha de auditoria em operacoes de escrita;
- zona proibida: sem auth service dedicado, sem OIDC/JWKS, sem autenticacao offline;
- testes obrigatorios: emissao e validacao de token, restricao por perfil, visibilidade por operador/supervisor/dono e gravacao de auditoria;
- DoD: login funcional, catalogo operacional, RBAC coberto por testes e auditoria minima registrada.

### Evidencias esperadas neste CRP
- rotas estaveis: `/api/auth/login`, `/api/tipos-lancamento` e `/api/lancamentos`;
- usuarios seed locais documentados para ambiente do teste;
- JWT simples com RBAC por perfil;
- testes unitarios e de API cobrindo os cenarios obrigatorios do CRP.
