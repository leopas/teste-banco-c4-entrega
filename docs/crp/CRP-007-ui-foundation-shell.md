# CRP-007 — fundação da UI e shell de navegação

## Branch
`crp-007-ui-foundation-shell`

## Objetivo
Criar a base da UI web com shell, autenticação simples de sessão, layout navegável e convenções para automação E2E.

## Escopo
- estruturar `ui/`;
- configurar framework web (preferência: Next.js + TypeScript);
- criar layout base com header, menu e área de conteúdo;
- criar página de login;
- criar guarda de rota simples por sessão;
- padronizar `data-testid` nos componentes principais.

## Zona proibida
- não construir design system sofisticado;
- não introduzir PWA/offline nesta etapa;
- não acoplar UI diretamente ao banco;
- não antecipar gráficos complexos.

## Testes unitários obrigatórios
- render do layout base;
- render e validação do formulário de login;
- proteção de rota para usuário não autenticado;
- presença de `data-testid` essenciais.

## Preparação para integração/E2E
- URL base configurável por ambiente;
- cliente HTTP isolado;
- mocks simples para desenvolvimento;
- rota de health visual opcional para smoke.

## DoD
- UI sobe localmente;
- login navega para área autenticada;
- layout base está pronto para telas seguintes;
- testes unitários passam.

## Prompt sugerido
Implemente o CRP-007 no repositório `teste-banco-c4` na branch `crp-007-ui-foundation-shell`. Crie a fundação da UI com Next.js e TypeScript, incluindo layout base, página de login, proteção simples de rotas, cliente HTTP isolado e `data-testid` em todos os elementos críticos. Escreva testes unitários focados em login, renderização e guarda de rota. Não introduza PWA, design system sofisticado nem gráficos avançados.

## Execucao atual

### Resumo objetivo
- objetivo: criar a base da UI web com shell, sessao simples e convencoes para automacao;
- escopo: Next.js + TypeScript, login local previsivel, layout com header/menu, guarda de rota e `data-testid` essenciais;
- zona proibida: sem design system sofisticado, sem PWA/offline, sem graficos complexos;
- testes obrigatorios: render do shell, formulario de login, protecao de rota e seletores essenciais;
- DoD: UI sobe localmente, login navega para area autenticada, layout base pronto e testes unitarios passando.

### Evidencias implementadas
- estrutura criada em `ui/`;
- shell com paginas placeholder de `dashboard`, `lancamentos` e `tipos`;
- cliente HTTP isolado em `ui/lib/http.ts`;
- testes unitarios em `ui/tests/*.test.tsx`.
