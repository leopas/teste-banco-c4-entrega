# teste-banco-c4 — pacote readequado de arquitetura e CRPs

Este pacote readequa a solução para o desafio da FCamara / Banco Carrefour com foco em **aderência ao enunciado**, **defensabilidade em banca** e **execução disciplinada via Vibecoding Industrial**.

## O que mudou

A versão anterior estava tecnicamente boa, mas sofisticada demais para o problema. Nesta readequação:

- o **MVP** fica concentrado em provar o coração do desafio;
- a **arquitetura de transição** absorve o que é plausível, mas não essencial para a primeira entrega;
- a **evolução futura** recebe os itens de hardening e expansão que fariam sentido em produção ampliada.

## Escopo do MVP

O MVP deve provar, de forma clara e executável, os requisitos centrais do teste:

1. **Serviço de Lançamentos**
   - registra débitos e créditos;
   - valida tipos de lançamento;
   - associa lançamento a usuário e filial;
   - mantém trilha de auditoria básica.

2. **Serviço de Consolidado Diário**
   - consolida saldo diário;
   - expõe drilldown por filial;
   - suporta cache de leitura.

3. **Desacoplamento entre os serviços**
   - o serviço de lançamentos **não depende** da disponibilidade do consolidado;
   - integração assíncrona por broker/fila.

4. **Testabilidade e reprodutibilidade**
   - testes unitários por serviço;
   - preparação de testes integrados;
   - preparação de E2E via Playwright/Chromium.

## Estrutura sugerida do repositório

```text
repo/
├── README.md
├── docs/
│   ├── CONTEXTO.md
│   ├── MODELAGEM-READEQUADA.md
│   ├── ARQUITETURA-ALVO-MVP.md
│   ├── ARQUITETURA-DE-TRANSICAO.md
│   ├── ROADMAP-EVOLUCAO.md
│   ├── REPO-GOVERNANCA-CRP.md
│   ├── adr/
│   └── crp/
├── services/
│   ├── lancamentos/
│   └── consolidado/
└── e2e/
```

## Ordem recomendada de execução

1. CRP-000 — consolidar contexto, modelagem e ADRs.
2. CRP-001 — estruturar repositório e fundação do serviço de lançamentos.
3. CRP-002 — implementar catálogo de tipos, autenticação simples e auditoria básica.
4. CRP-003 — implementar serviço de consolidado e consumo assíncrono.
5. CRP-004 — integração local, docker compose, observabilidade mínima.
6. CRP-005 — testes integrados e contrato entre serviços.
7. CRP-006 — smoke E2E com Playwright/Chromium.

## Estado atual do repositorio

- `CRP-000` concluido na camada documental.
- `CRP-001` concluido com a fundacao do `svc-lancamentos`.
- `CRP-002` concluido com JWT simples, catalogo de tipos, RBAC minimo e consultas filtradas por perfil.
- `CRP-003` concluido com `svc-consolidado`, projecao diaria, cache in-memory e consumo local do evento.
- `CRP-004` concluiu compose local, persistencia opcional e observabilidade minima.
- `CRP-005` adicionou testes integrados entre `svc-lancamentos` e `svc-consolidado`.
- `CRP-006` adicionou smoke backend-first com Playwright.
- `CRP-007` estruturou a UI em Next.js/TypeScript com shell autenticado.
- `CRP-008` implementou UI de catalogo e lancamentos.
- `CRP-009` implementou dashboard do dono.
- `CRP-010` integrou a UI aos servicos reais via proxy server-side do Next e ampliou o smoke E2E ponta a ponta.

## Mapa da documentacao

Indice executivo para avaliacao rapida:

- Validacao e evidencias do MVP: [docs/VALIDACAO-E-EVIDENCIAS.md](docs/VALIDACAO-E-EVIDENCIAS.md)
- Estimativa de custos: [docs/ESTIMATIVA-DE-CUSTOS.md](docs/ESTIMATIVA-DE-CUSTOS.md)
- Monitoramento e observabilidade: [docs/MONITORAMENTO-E-OBSERVABILIDADE.md](docs/MONITORAMENTO-E-OBSERVABILIDADE.md)
- Seguranca de integracao: [docs/SEGURANCA-DE-INTEGRACAO.md](docs/SEGURANCA-DE-INTEGRACAO.md)
- Guia de avaliacao rapida: [docs/GUIA-DE-AVALIACAO-RAPIDA.md](docs/GUIA-DE-AVALIACAO-RAPIDA.md)
- Evidencias operacionais E2E: [docs/EVIDENCIAS-OPERACIONAIS-E2E.md](docs/EVIDENCIAS-OPERACIONAIS-E2E.md)
- Arquitetura alvo (MVP): [docs/ARQUITETURA-ALVO-MVP.md](docs/ARQUITETURA-ALVO-MVP.md)
- Arquitetura de transicao: [docs/ARQUITETURA-DE-TRANSICAO.md](docs/ARQUITETURA-DE-TRANSICAO.md)
- Diagramas rastreaveis: [docs/DIAGRAMAS-RASTREAVEIS.md](docs/DIAGRAMAS-RASTREAVEIS.md)
- Metricas expostas para testes de carga: [docs/METRICAS-EXPOSTAS.md](docs/METRICAS-EXPOSTAS.md)
- Relatorio de carga e resiliencia: [docs/RELATORIO-DE-CARGA-E-RESILIENCIA.md](docs/RELATORIO-DE-CARGA-E-RESILIENCIA.md)
- Testes massivos com k6: [docs/TESTE-DE-CARGA.md](docs/TESTE-DE-CARGA.md)
- CRP-023 (fila cresce e drena): [docs/crp/CRP-023-resiliencia-fila-cresce-e-drena.md](docs/crp/CRP-023-resiliencia-fila-cresce-e-drena.md)

## Validacao de carga e resiliencia

Relatorio tecnico-executivo para banca:

- [docs/RELATORIO-DE-CARGA-E-RESILIENCIA.md](docs/RELATORIO-DE-CARGA-E-RESILIENCIA.md)

## Diagramas rastreaveis

Documentacao dos fluxos reais do MVP, vinculada a componentes e arquivos do codigo:

- `docs/DIAGRAMAS-RASTREAVEIS.md`
- `docs/diagrams/index.html`
- `docs/diagrams/fluxo-registro-lancamento.mmd`
- `docs/diagrams/fluxo-sincronizacao-consolidado.mmd`
- `docs/diagrams/fluxo-consulta-dashboard.mmd`
- `docs/diagrams/mapa-componentes-e-arquivos.mmd`

## Execucao local do servico ja implementado

O primeiro servico entregue neste repositorio e o `svc-lancamentos`, com:

- endpoint `GET /health`;
- endpoint `POST /api/auth/login`;
- endpoints `GET/POST/PATCH /api/tipos-lancamento`;
- endpoints `POST/GET /api/lancamentos`;
- adapters in-memory para persistencia, auditoria e publicacao de evento;
- contrato inicial do evento `LancamentoRegistrado`;
- usuarios seed locais e JWT simples para preparar integracao futura com UI e E2E.

Para executar localmente:

```bash
cd services/lancamentos
pip install -e .[dev]
uvicorn app.main:app --reload
```

Para rodar os testes unitarios:

```bash
cd services/lancamentos
pytest
```

## Execucao local container-first

Para subir a stack local do MVP:

```bash
docker compose up --build
```

Para bootstrap rapido dos dados seed:

```bash
python scripts/bootstrap_local.py
```

Para smoke local do fluxo lancamento -> consolidado:

```bash
python scripts/smoke_local.py
```

## Execucao local da UI integrada

Para rodar a UI conectada aos servicos locais:

```bash
cd ui
npm install
set NEXT_PUBLIC_LANCAMENTOS_API_URL=http://127.0.0.1:8000
set NEXT_PUBLIC_CONSOLIDADO_API_URL=http://127.0.0.1:8001
npm run dev
```

A UI consome rotas `app/api` do proprio Next, que fazem proxy para os servicos reais. Isso mantem o browser desacoplado de detalhes de CORS e preserva os contratos HTTP dos servicos.

## Validacao automatizada do MVP

Testes principais executados no estado atual:

```bash
cd services/lancamentos && pytest
cd services/consolidado && pytest
cd ..\.. && pytest tests/integration/test_services.py
cd e2e && npx playwright test tests/smoke-ui.spec.ts
```

Evidências operacionais multi-perfil (vídeo, trace, screenshots): ver [docs/EVIDENCIAS-OPERACIONAIS-E2E.md](docs/EVIDENCIAS-OPERACIONAIS-E2E.md) e `cd e2e && npm run test:evidence`.

Validação consolidada do MVP (escopo, matriz requisito -> evidência e limitações): ver [docs/VALIDACAO-E-EVIDENCIAS.md](docs/VALIDACAO-E-EVIDENCIAS.md).

Estimativa arquitetural de custos (local, MVP gerenciado e evolução imediata): ver [docs/ESTIMATIVA-DE-CUSTOS.md](docs/ESTIMATIVA-DE-CUSTOS.md).

Guia operacional de saúde, métricas e sinais mínimos: ver [docs/MONITORAMENTO-E-OBSERVABILIDADE.md](docs/MONITORAMENTO-E-OBSERVABILIDADE.md).

Guia de segurança de integração (auth, RBAC e riscos residuais): ver [docs/SEGURANCA-DE-INTEGRACAO.md](docs/SEGURANCA-DE-INTEGRACAO.md).

Roteiro executivo para banca em poucos passos: ver [docs/GUIA-DE-AVALIACAO-RAPIDA.md](docs/GUIA-DE-AVALIACAO-RAPIDA.md).

## Regra de ouro para a banca

Não vender o projeto como “plataforma enterprise multi-cloud completa”.

Vender como:

> “Solução simples, desacoplada e evolutiva para fluxo de caixa multi-filial, com lançamento resiliente, consolidado assíncrono, rastreabilidade e espaço claro para transição e endurecimento arquitetural.”
