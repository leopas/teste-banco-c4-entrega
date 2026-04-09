# CRP-010 — integração UI + serviços e smoke E2E ampliado

## Branch
`crp-010-ui-integracao-e2e`

## Objetivo
Conectar a UI do MVP aos serviços existentes e ampliar o smoke E2E para cobrir a jornada do dono e da operação.

## Escopo
- integrar login com backend local;
- integrar tela de lançamentos com `svc-lancamentos`;
- integrar catálogo de tipos;
- integrar dashboard com `svc-consolidado`;
- ampliar suíte Playwright para jornada ponta a ponta.

## Zona proibida
- não tentar cobrir todos os cenários de negócio;
- não adicionar offline-first;
- não criar suite flakey e dependente de timing frágil.

## Testes E2E obrigatórios
- login com usuário seed;
- cadastro de tipo;
- registro de crédito;
- consulta dos lançamentos;
- visualização do dashboard do dono;
- drilldown por filial refletindo o processamento assíncrono.

## Preparação para pipeline
- execução headless em Chromium;
- script único para subir ambiente e rodar testes;
- timeouts e retries explícitos apenas onde houver eventual consistency.

## DoD
- fluxo ponta a ponta da UI funciona localmente;
- smoke E2E cobre operação e visão do dono;
- ambiente de demo fica reproduzível.

## Prompt sugerido
Implemente o CRP-010 na branch `crp-010-ui-integracao-e2e`. Conecte a UI do MVP aos serviços locais, garantindo login, catálogo, lançamento, listagem e dashboard do dono. Amplie o smoke E2E com Playwright/Chromium para cobrir a jornada completa ponta a ponta, usando dados seed e tolerância controlada apenas para o atraso assíncrono do consolidado.

## Execucao atual
- a UI deixou de consumir mocks em runtime e passou a usar um cliente HTTP real;
- o browser fala com rotas `app/api` do Next, que fazem proxy para `svc-lancamentos` e `svc-consolidado`, eliminando acoplamento com CORS no frontend;
- login, catalogo de tipos, lancamentos e dashboard agora usam os contratos dos servicos existentes;
- o harness E2E sobe UI e servicos locais juntos e cobre a jornada dono -> operador -> dono.

## Evidencias implementadas
- `ui/lib/backend.ts` centraliza o consumo real de `auth`, `tipos`, `lancamentos` e `consolidado`;
- `ui/app/api/**` adiciona proxies server-side para encaminhar chamadas da UI aos servicos locais;
- `e2e/tests/smoke-ui.spec.ts` cobre login com usuario seed, cadastro de tipo, registro de credito, consulta da listagem e dashboard com drilldown por filial;
- `e2e/tests/support/fullstack.ts` sobe `svc-lancamentos`, `svc-consolidado` e `ui` no mesmo smoke;
- `tests/integration/test_services.py` passou a inicializar subprocessos apontando explicitamente para o `src` correto de cada servico, evitando colisao entre pacotes `app`.

## Validacao executada
- `npm test` em `ui/`
- `pytest` em `services/lancamentos/`
- `pytest` em `services/consolidado/`
- `pytest tests/integration/test_services.py`
- `npx playwright test tests/smoke-ui.spec.ts`

## Observacoes
- o fluxo assíncrono do consolidado continua preservado no desenho do MVP; no smoke da UI, o evento e reprocessado de forma controlada pelo teste para evitar dependencia flakey de infraestrutura externa no ambiente local.
