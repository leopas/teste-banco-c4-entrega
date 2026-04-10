# Diagramas Rastreaveis

## Objetivo

Este documento explica como ler os diagramas Mermaid rastreaveis do MVP atual. O foco e mostrar o fluxo ponta a ponta com base no codigo real do repositorio, sem caixas genericas desconectadas da implementacao.

Cada diagrama liga explicitamente:

- a etapa funcional do fluxo;
- o componente real acionado;
- o arquivo responsavel pela chamada, persistencia, publicacao, consumo ou processamento.

## Legenda de leitura

- `[Componente: ...]`: mostra qual servico, banco, broker ou parte da UI participa daquela etapa.
- `[Arquivo: ...]`: aponta o arquivo principal responsavel pela etapa.
- Quando uma etapa depende de mais de um arquivo, os arquivos aparecem juntos no mesmo no ou participante.
- Nos fluxos HTTP da UI, o frontend chama rotas `app/api` do Next e essas rotas fazem proxy para os servicos Python.

## Componentes reais do ambiente

- `svc-lancamentos`
- `svc-consolidado`
- `postgres-lancamentos`
- `postgres-consolidado`
- `rabbitmq`
- `ui`

## Formas de visualizacao

- Fonte editavel: arquivos `docs/diagrams/*.mmd`
- Versao estavel para Markdown: arquivos `docs/diagrams/rendered/*.svg`
- Visualizador HTML local: `docs/diagrams/index.html`

Para abrir o visualizador HTML com os `.mmd` renderizados no browser, sirva o repositorio por HTTP local e acesse `docs/diagrams/index.html`. Exemplo:

```bash
python -m http.server 8080
```

Depois abra `http://127.0.0.1:8080/docs/diagrams/index.html`.

## Diagramas gerados

### 1. Fluxo de registro de lancamento

Arquivo: `docs/diagrams/fluxo-registro-lancamento.mmd`

Mostra o caminho de uma requisicao de registro desde a UI/cliente HTTP ate:

- rota FastAPI de lancamentos;
- resolucao de dependencias e autenticacao;
- caso de uso `RegistrarLancamentoUseCase`;
- leitura do tipo de lancamento;
- persistencia do lancamento;
- persistencia da auditoria;
- publicacao do evento `LancamentoRegistrado`;
- resposta HTTP com `event_published`.

### 2. Fluxo de sincronizacao com consolidado

Arquivo: `docs/diagrams/fluxo-sincronizacao-consolidado.mmd`

Mostra o fluxo assincrono entre servicos:

- publicacao no broker pelo `svc-lancamentos`;
- entrega da mensagem na fila `lancamentos.registrados`;
- bootstrap do consumidor no `svc-consolidado`;
- callback do `RabbitMqConsumer`;
- verificacao idempotente em `processed_events`;
- atualizacao do consolidado geral e por filial;
- invalidacao de cache e atualizacao de metricas.

### 3. Fluxo de consulta do dashboard

Arquivo: `docs/diagrams/fluxo-consulta-dashboard.mmd`

Mostra a consulta do dashboard pelo frontend:

- `DashboardScreen.refresh()` na UI;
- cliente HTTP de `ui/lib/backend.ts`;
- proxies Next para `/api/consolidado` e `/api/consolidado/filiais`;
- endpoints FastAPI do `svc-consolidado`;
- consulta com cache para o consolidado geral;
- consulta por filial no repositorio de leitura;
- retorno dos totais e do drilldown para a UI.

### 4. Mapa de componentes e arquivos

Arquivo: `docs/diagrams/mapa-componentes-e-arquivos.mmd`

Mostra a relacao estrutural entre:

- UI;
- proxies Next;
- `svc-lancamentos`;
- `svc-consolidado`;
- `postgres-lancamentos`;
- `postgres-consolidado`;
- `rabbitmq`;
- principais arquivos Python e TypeScript por responsabilidade.

## Observacoes sobre consistencia eventual

- O desenho arquitetural do MVP assume que o `svc-lancamentos` registra o fato de caixa e publica o evento `LancamentoRegistrado`.
- O `svc-consolidado` consome esse evento de forma assincrona via `RabbitMQ`.
- Isso significa que o dashboard e as consultas de consolidado podem refletir o lancamento alguns instantes depois da resposta `201` do `svc-lancamentos`.
- A idempotencia do consumo e tratada por `ProcessarLancamentoRegistradoUseCase.execute()` usando o repositorio `processed_events`.

## Diferencas entre fluxo arquitetural e fluxo de smoke/teste local

- No fluxo arquitetural principal, a sincronizacao entre os servicos ocorre pela fila `lancamentos.registrados` do `RabbitMQ`.
- Nos smoke tests backend-first e UI E2E, o evento tambem e reenviado manualmente para o endpoint interno `POST /api/internal/eventos/lancamentos`.
- Isso aparece em:
  - `e2e/tests/smoke-backend.spec.ts`
  - `e2e/tests/smoke-ui.spec.ts`
  - `tests/integration/test_services.py`
- Essa diferenca existe para tornar os testes locais mais controlados e menos sujeitos a timing fragil no ambiente de automacao.
- Portanto, os diagramas principais priorizam o fluxo arquitetural real com broker, enquanto esta variacao de teste fica registrada aqui como observacao.

## Evidencias de rastreabilidade

- Bootstrap e composicao de containers: `docker-compose.yml`
- Entrada HTTP do `svc-lancamentos`: `services/lancamentos/src/app/api/routes/lancamentos.py`
- Injecao e selecao de adapters do `svc-lancamentos`: `services/lancamentos/src/app/api/dependencies.py`
- Persistencia e auditoria do `svc-lancamentos`: `services/lancamentos/src/app/adapters/postgres.py`
- Publicacao de eventos: `services/lancamentos/src/app/adapters/rabbitmq.py`
- Entrada HTTP e endpoint interno do `svc-consolidado`: `services/consolidado/src/app/api/routes/consolidado.py`
- Bootstrap do consumidor do `svc-consolidado`: `services/consolidado/src/app/api/dependencies.py`
- Consumo RabbitMQ: `services/consolidado/src/app/adapters/rabbitmq.py`
- Processamento idempotente e cache: `services/consolidado/src/app/application/use_cases.py`
- Persistencia de leitura do consolidado: `services/consolidado/src/app/adapters/postgres.py`
- Cliente/proxy do dashboard: `ui/lib/backend.ts`, `ui/lib/server-proxy.ts`, `ui/app/api/consolidado/route.ts`, `ui/app/api/consolidado/filiais/route.ts`
