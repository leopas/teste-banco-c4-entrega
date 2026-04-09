# CRP-008 — UI de lançamentos e catálogo de tipos

## Branch
`crp-008-ui-lancamentos-catalogo`

## Objetivo
Implementar as telas operacionais do MVP: cadastro de lançamento, listagem básica e gerenciamento simples do catálogo de tipos.

## Escopo
- criar página de lançamentos;
- criar formulário de débito/crédito;
- listar últimos lançamentos visíveis ao usuário;
- criar página de catálogo de tipos;
- permitir cadastro e inativação de tipos;
- tratar estados de loading, sucesso e erro.

## Zona proibida
- não implementar filtros avançados;
- não construir auditoria visual completa;
- não criar dashboards nesta etapa;
- não introduzir edição massiva ou workflows complexos.

## Testes unitários obrigatórios
- submissão válida de lançamento;
- feedback de erro para payload inválido;
- render da listagem básica;
- cadastro de tipo válido;
- inativação simples de tipo.

## Preparação para integração/E2E
- alinhar contratos com `svc-lancamentos`;
- mockar falhas de API para testes de UI;
- garantir `data-testid` em formulário, tabela e ações.

## DoD
- operação básica de lançamento demonstrável;
- catálogo de tipos funcional no MVP;
- UI usa cliente HTTP desacoplado;
- testes unitários passam.

## Prompt sugerido
Implemente o CRP-008 na branch `crp-008-ui-lancamentos-catalogo`. Crie as telas operacionais do MVP: formulário de lançamento, listagem básica e gerenciamento simples do catálogo de tipos. Consuma contratos do `svc-lancamentos`, trate loading/sucesso/erro e escreva testes unitários para os fluxos principais. Não implemente filtros avançados, dashboards ou fluxos administrativos amplos.

## Execucao atual

### Resumo objetivo
- objetivo: implementar as telas operacionais do MVP para lancamentos e catalogo;
- escopo: formulario de lancamento, listagem basica, cadastro de tipo e inativacao simples, com feedback de loading/sucesso/erro;
- zona proibida: sem filtros avancados, sem dashboards e sem auditoria visual ampla;
- testes obrigatorios: submissao valida, erro de payload, render da listagem, cadastro de tipo e inativacao simples;
- DoD: operacao basica demonstravel, catalogo funcional, cliente desacoplado e testes unitarios passando.

### Evidencias implementadas
- telas em `ui/components/lancamentos-screen.tsx` e `ui/components/tipos-screen.tsx`;
- camada mock local alinhada aos contratos em `ui/lib/mock-backend.ts`;
- testes unitarios cobrindo os fluxos principais em `ui/tests/lancamentos-screen.test.tsx` e `ui/tests/tipos-screen.test.tsx`.
