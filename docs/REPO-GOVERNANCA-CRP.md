# REPO E GOVERNANÇA DE CRPs

## Os CRPs devem ficar expostos no repositório?

**Sim, mas de forma curada.**

A melhor estratégia é deixar os CRPs visíveis como parte da documentação de engenharia do projeto. Isso joga a seu favor porque mostra:

- método de trabalho;
- rastreabilidade de decisão;
- disciplina de escopo;
- critérios de aceite claros;
- preparo para evolução incremental.

## O que expor

- CRPs finais e saneados;
- objetivo, escopo, zona proibida, branch, DoD e estratégia de testes;
- relação com ADRs e artefatos gerados;
- histórico da evolução arquitetural.

## O que não expor

- prompts brutos com ruído de brainstorming;
- raciocínio interno desorganizado de LLM;
- alternativas descartadas sem contexto;
- segredos, tokens, URLs privadas e qualquer dado sensível.

## Forma recomendada

Criar uma pasta `docs/crp/` com arquivos nomeados assim:

- `CRP-000-contexto-e-modelagem.md`
- `CRP-001-fundacao-servico-lancamentos.md`
- `CRP-002-catalogo-auth-auditoria.md`
- `CRP-003-servico-consolidado.md`
- `CRP-004-integracao-local-observabilidade.md`
- `CRP-005-testes-integrados-contratos.md`
- `CRP-006-e2e-playwright.md`

## Resposta curta para a banca

Se alguém perguntar por que os CRPs estão no repositório:

> “Porque eles são parte do método de entrega. Servem para dar rastreabilidade, delimitar escopo, explicitar critérios de aceite e tornar a evolução do projeto auditável.”
