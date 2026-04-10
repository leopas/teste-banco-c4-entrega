# Fluxo de caixa multi-filial — entrega técnica (MVP)

Solução para o desafio **FCamara / Banco Carrefour**: registro de lançamentos (débito/crédito), consolidação diária assíncrona, UI autenticada com perfis e documentação de arquitetura, validação, segurança, custos e testes de carga.

O repositório está preparado para **execução local reprodutível** (Docker Compose), com testes automatizados nos serviços, integração entre serviços e smoke E2E.

## Objetivo da solução

Demonstrar, de forma simples e defensável:

1. **Serviço de lançamentos** — validação por tipo, auditoria básica, associação a usuário e filial, publicação de evento ao registrar.
2. **Serviço de consolidado diário** — consumo assíncrono do evento, projeção por dia e filial, cache de leitura e APIs de consulta.
3. **Desacoplamento** — o lançamento não depende da disponibilidade do consolidado; a integração é via fila (RabbitMQ).
4. **Evidências** — testes unitários, teste de integração, E2E Playwright e, opcionalmente, carga com k6 e stack Prometheus/Grafana descrita na documentação.

## Arquitetura (resumo)

- **Backends:** `svc-lancamentos` (FastAPI) e `svc-consolidado` (FastAPI), cada um com Postgres dedicado no compose.
- **Mensageria:** RabbitMQ; fila de eventos `lancamentos.registrados`.
- **UI:** Next.js com rotas `app/api` fazendo proxy server-side para os serviços (CORS simplificado no browser).
- **Observabilidade (local):** Prometheus, Grafana, cAdvisor e exporters no `docker-compose.yml`, com dashboards em `monitoring/`.

Detalhes: [docs/ARQUITETURA-ALVO-MVP.md](docs/ARQUITETURA-ALVO-MVP.md), [docs/ARQUITETURA-DE-TRANSICAO.md](docs/ARQUITETURA-DE-TRANSICAO.md) e ADRs em [docs/adr/](docs/adr/).

## MVP, transição e evolução

- **MVP (este repositório):** prova o núcleo do desafio com stack local, JWT e RBAC mínimos, sem vendê-la como plataforma enterprise completa.
- **Transição:** itens plausíveis no curto prazo que ainda não são obrigatórios para a primeira entrega — ver [docs/ARQUITETURA-DE-TRANSICAO.md](docs/ARQUITETURA-DE-TRANSICAO.md) e [docs/UI-TRANSICAO-E-EVOLUCAO.md](docs/UI-TRANSICAO-E-EVOLUCAO.md).
- **Evolução:** hardening, escala e custos de produção ampliada — [docs/ROADMAP-EVOLUCAO.md](docs/ROADMAP-EVOLUCAO.md) e [docs/ESTIMATIVA-DE-CUSTOS.md](docs/ESTIMATIVA-DE-CUSTOS.md).

## Como rodar (container-first)

Na raiz do repositório:

```bash
docker compose up --build
```

Serviços úteis (host): lançamentos `8000`, consolidado `8001`, UI `3102`, RabbitMQ management `15672`, Prometheus `9090`, Grafana `3001`.

Dados seed e fluxo rápido:

```bash
python scripts/bootstrap_local.py
python scripts/smoke_local.py
```

## Como rodar a UI fora do Compose (opcional)

Com os backends já no host:

```bash
cd ui
npm install
```

No Windows (PowerShell):

```powershell
$env:NEXT_PUBLIC_LANCAMENTOS_API_URL="http://127.0.0.1:8000"
$env:NEXT_PUBLIC_CONSOLIDADO_API_URL="http://127.0.0.1:8001"
npm run dev
```

Em ambientes Unix:

```bash
export NEXT_PUBLIC_LANCAMENTOS_API_URL=http://127.0.0.1:8000
export NEXT_PUBLIC_CONSOLIDADO_API_URL=http://127.0.0.1:8001
npm run dev
```

## Como testar

Na raiz do repositório (ajuste separadores se usar PowerShell apenas com `cd`):

```bash
cd services/lancamentos && pytest
cd ../consolidado && pytest
cd ../.. && pytest tests/integration/test_services.py
cd e2e && npx playwright test tests/smoke-ui.spec.ts
```

Ou, a partir da raiz, comando único em Unix:

```bash
( cd services/lancamentos && pytest ) && ( cd services/consolidado && pytest ) && pytest tests/integration/test_services.py
```

Vitest (UI):

```bash
cd ui && npm test
```

Evidências E2E (vídeo, trace, screenshots): [docs/EVIDENCIAS-OPERACIONAIS-E2E.md](docs/EVIDENCIAS-OPERACIONAIS-E2E.md) e, na pasta `e2e/`, `npm run test:evidence` quando configurado no `package.json`.

## Diagramas

Fluxos rastreáveis ao código: [docs/DIAGRAMAS-RASTREAVEIS.md](docs/DIAGRAMAS-RASTREAVEIS.md)

- Fontes Mermaid: `docs/diagrams/*.mmd`
- SVG estáveis: `docs/diagrams/rendered/*.svg`
- Visualizador local: `docs/diagrams/index.html` (servir o repositório via HTTP, por exemplo `python -m http.server` na raiz)

## Documentação por tema

| Tema | Documento |
|------|-----------|
| Contexto do problema | [docs/CONTEXTO.md](docs/CONTEXTO.md) |
| Modelagem | [docs/MODELAGEM-READEQUADA.md](docs/MODELAGEM-READEQUADA.md) |
| Validação do MVP | [docs/VALIDACAO-E-EVIDENCIAS.md](docs/VALIDACAO-E-EVIDENCIAS.md) |
| Segurança de integração | [docs/SEGURANCA-DE-INTEGRACAO.md](docs/SEGURANCA-DE-INTEGRACAO.md) |
| Observabilidade operacional | [docs/MONITORAMENTO-E-OBSERVABILIDADE.md](docs/MONITORAMENTO-E-OBSERVABILIDADE.md) |
| Carga e stack de métricas | [docs/MONITORAMENTO-CARGA.md](docs/MONITORAMENTO-CARGA.md), [docs/METRICAS-EXPOSTAS.md](docs/METRICAS-EXPOSTAS.md), [docs/KPIS-E-SLOS.md](docs/KPIS-E-SLOS.md) |
| Testes k6 e roteiros | [docs/TESTE-DE-CARGA.md](docs/TESTE-DE-CARGA.md) |
| Relatório de carga e resiliência | [docs/RELATORIO-DE-CARGA-E-RESILIENCIA.md](docs/RELATORIO-DE-CARGA-E-RESILIENCIA.md) |
| Resumos numéricos de carga (curadoria) | [evidencias-carga/public/](evidencias-carga/public/) — ver [evidencias-carga/README.md](evidencias-carga/README.md) |
| Custos | [docs/ESTIMATIVA-DE-CUSTOS.md](docs/ESTIMATIVA-DE-CUSTOS.md) |
| Roteiro rápido para banca | [docs/GUIA-DE-AVALIACAO-RAPIDA.md](docs/GUIA-DE-AVALIACAO-RAPIDA.md) |
| UI do MVP | [docs/UI-MVP.md](docs/UI-MVP.md) |
| Pós-limpeza / publicação | [docs/VALIDACAO-POS-LIMPEZA.md](docs/VALIDACAO-POS-LIMPEZA.md), [docs/CHECKLIST-PUBLICACAO-GITHUB.md](docs/CHECKLIST-PUBLICACAO-GITHUB.md), [docs/RELATORIO-FINAL-PUBLICACAO.md](docs/RELATORIO-FINAL-PUBLICACAO.md) |

## Estrutura do repositório

```text
repo/
├── README.md
├── docker-compose.yml
├── docs/           # documentação e ADRs
├── monitoring/     # Prometheus e Grafana (compose)
├── scripts/        # bootstrap, smoke, evidências E2E
├── load-tests/     # k6 e scripts PowerShell de coleta
├── evidencias-carga/  # dumps locais (gitignore); versionados: README + public/
├── services/
│   ├── lancamentos/
│   └── consolidado/
├── tests/integration/
├── ui/
└── e2e/
```

## Mensagem para a banca

Posicionar a entrega como solução **enxuta, desacoplada e evolutiva** para fluxo de caixa multi-filial — não como plataforma enterprise completa. Os limites conscientes do MVP e o caminho de transição estão documentados nos arquivos citados acima.
