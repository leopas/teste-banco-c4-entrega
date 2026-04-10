# Evidências operacionais E2E (CRP-010A)

Suíte Playwright/Chromium que gera **evidências reproduzíveis** do MVP multi-perfil (operador, supervisor, dono), com vídeo, trace e screenshots em marcos do fluxo.

## O que esta suíte prova

- **Operador** registra múltiplos lançamentos de crédito e débito na própria filial; há feedback de sucesso e reflexo na listagem visível ao perfil.
- **Supervisor** consulta lançamentos no escopo da filial e, no dashboard, vê **apenas o consolidado da própria filial** (sem tabela multi-filial do dono).
- **Dono** consulta o consolidado **geral** (totais do dia agregando filiais), a tabela por filial e o **drilldown** por filial, com valores coerentes com os lançamentos inseridos nos cenários anteriores.
- **Fluxo serial** em um único ambiente in-memory de serviços demonstra **consistência funcional** ponta a ponta após “entrega” dos eventos ao consolidado (ver limitações abaixo).

Perfis e regras de lançamento seguem o RBAC já existente em `svc-lancamentos`. A UI não foi redesenhada; foram feitos ajustes mínimos para que operador/supervisor consumam apenas o endpoint de consolidado por filial na tela de dashboard, alinhado ao [UI-MVP.md](./UI-MVP.md).

## O que esta suíte não prova

- **Não** é teste formal de **carga**, **stress**, **throughput** ou capacidade sustentada.
- **Não** afirma latência, SLA, disponibilidade percentual ou escalabilidade.
- **Não** substitui testes de contrato completos entre todos os modos de broker (RabbitMQ compartilhado, etc.).
- **Não** garante isolamento forte de dados no `svc-consolidado` via JWT nas APIs de leitura: a segregação “não ver outras filiais” é garantida na **camada de UI** para operador/supervisor no dashboard (o dono continua usando visão geral).

## Usuários e filiais (seed)

| Perfil | Email | Senha | Filial |
|--------|-------|-------|--------|
| Operador (centro) | `operador@local` | `operador123` | `filial-centro` |
| Operador (norte) | `operadornorte@local` | `operador123` | `filial-norte` |
| Supervisor (centro) | `supervisor@local` | `supervisor123` | `filial-centro` |
| Supervisor (norte) | `supervisornorte@local` | `supervisor123` | `filial-norte` |
| Dono | `dono@local` | `dono123` | `filial-matriz` (escopo dono) |

Tipos de lançamento seed usados nos testes: **Venda** (crédito), **Fornecedor** (débito). Data de negócio fixa nos cenários: `2026-04-09`.

## Cenários implementados

Arquivo: [`e2e/tests/multirole-operacional.spec.ts`](../e2e/tests/multirole-operacional.spec.ts)

1. **Cenário A** — Operador `filial-centro`: vários créditos e débitos; validação de sucesso e listagem.
2. **Setup multi-filial** — Dono: lançamentos em `filial-norte` (campo de filial permitido ao perfil) para habilitar consolidado da segunda filial.
3. **Cenário B** — Supervisor `filial-centro`: lançamentos só da filial; dashboard sem linha `filial-norte`; drilldown da filial centro. O perfil `supervisornorte@local` permanece no seed para demonstração manual da visão exclusiva da filial norte.
4. **Cenários C e D** — Dono: totais gerais, duas filiais na tabela, drilldown em centro e norte (após movimentos do operador em centro e do dono em norte), com asserções de coerência entre cards e linhas da tabela.

Os testes rodam em **modo serial** para compartilhar o estado dos serviços levantados pelo harness; cada caso usa um **novo contexto de navegador** (sessão limpa), mantendo apenas o estado **no backend** do processo de teste.

O helper `loginAs` chama `POST /api/auth/login` diretamente no `svc-lancamentos`, grava a sessão no `localStorage` (mesmo formato do fluxo pela UI) e abre o dashboard no Next. O JWT é o mesmo usado pelo proxy `app/api` nas demais telas; evita o formulário ficar longos períodos em “Entrando…” quando o dev server do Next está ocupado compilando.

## Pré-requisitos

- Python 3.11+ com `svc-lancamentos` e `svc-consolidado` instaláveis (`pip install -e .[dev]` em cada serviço, se for rodar serviços manualmente).
- Node.js para `e2e/` e `ui/`.
- Browsers Playwright: `cd e2e && npx playwright install chromium`.

## Como rodar

Na pasta `e2e/`:

```bash
npm install
npx playwright install chromium
npm run test:evidence
```

Com browser visível:

```bash
npm run test:evidence:headed
```

Abrir o último relatório HTML:

```bash
npm run test:evidence:report
```

Alternativa pelo repositório (PowerShell):

```powershell
.\scripts\run_e2e_evidencias.ps1
```

Suítes existentes (smoke) continuam no projeto Playwright `chromium`:

```bash
npx playwright test --project=chromium
```

## Onde ficam os artefatos

Ver [e2e/artifacts/README.md](../e2e/artifacts/README.md).

## Limitação conhecida: supervisor norte na automação

Em sequências longas de logins contra o mesmo `svc-lancamentos` no harness local, o quarto login automatizado (`supervisornorte@local`) apresentou `401` intermitente em ambiente Windows, embora o mesmo usuário autentique corretamente via `TestClient` e manualmente. Por isso, a suíte **E2E** cobre explicitamente o supervisor de **filial-centro** e deixa o supervisor de **filial-norte** documentado para uso manual com as credenciais seed.

## Limitação conhecida: broker in-memory entre processos

O harness E2E sobe `svc-lancamentos` e `svc-consolidado` em **processos separados** com `APP_BROKER_MODE=memory`. Nesse modo, o publisher in-memory **não** entrega eventos de um processo ao outro.

Os testes reproduzem a integração real chamando `POST /api/internal/eventos/lancamentos` no consolidado com o payload do lançamento criado — o **mesmo padrão** já usado em [`e2e/tests/smoke-ui.spec.ts`](../e2e/tests/smoke-ui.spec.ts). Isso corresponde ao processamento pelo consumidor sem mockar a UI; **não** mede o tempo de fila entre serviços.

## DoD (definição de prontidão)

- Existe a suíte multi-perfil em `e2e/tests/multirole-operacional.spec.ts`.
- O projeto `chromium-evidence` grava **vídeo** e **trace** por teste; screenshots são tirados nos marcos definidos no spec.
- Há documentação neste arquivo e em `e2e/artifacts/README.md`.
- O repositório ignora saídas pesadas em `e2e/artifacts/playwright-output/` (e relatórios Playwright já cobertos por `.gitignore`).
- `npm run test:evidence` conclui com exit code 0 em ambiente preparado.

**Evidência de execução:** registrar o comando, data, exit code 0 e caminho da pasta `e2e/artifacts/playwright-output/` (e opcionalmente `e2e/playwright-report/`) após uma rodada bem-sucedida.
