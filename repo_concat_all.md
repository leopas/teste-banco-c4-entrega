# Repository Snapshot (All text files)
- Root: `c:\Projetos\teste-banco-c4`
- Generated at: 2026-04-09 19:50:03
- Git commit: c893117
- Mode: smart
- Files included: 163 (max 2000000 bytes per file, text-only heuristic)

# Table of Contents

- [Project Intelligence](#project-intelligence)
- [File Index](#file-index)
- [Files](#files)

---

# Project Intelligence

## 📦 Repository: teste-banco-c4
- **Root**: `c:\Projetos\teste-banco-c4`
- **Git commit**: c893117
- **Generated at**: 2026-04-09 19:50:03

## 📁 Repository Tree

```
├── README.md
├── concat_repo_all_text.py
├── repo_concat_all.md
└── tests/
```

## 🛠️ Stack Detected

- **Languages**: Python, JavaScript/TypeScript
- **Frameworks**: Next.js
- **Infrastructure**: Docker, Docker Compose

### Languages by file count
- **python**: 43 files
- **markdown**: 31 files
- **ts**: 23 files
- **tsx**: 19 files
- **json**: 18 files
- **js**: 9 files
- **toml**: 2 files
- **html**: 1 files
- **yaml**: 1 files
- **css**: 1 files

## 🔐 Security Report

- **Files excluded by filename/path**: 0
- **Files redacted by content**: 11
  - Redacted files:
    - `docker-compose.yml`
    - `services/lancamentos/src/app/api/routes/auth.py`
    - `concat_repo_all_text.py`
    - `scripts/bootstrap_local.py`
    - `services/lancamentos/src/app/adapters/jwt_auth.py`
    - `services/lancamentos/src/app/application/use_cases.py`
    - `services/lancamentos/tests/test_api.py`
    - `services/lancamentos/tests/test_use_case.py`
    - `ui/lib/backend.ts`
    - `ui/lib/mock-auth.ts`
  - Patterns detected:
    - `TOKEN`: 13 occurrences
    - `PASSWORD`: 11 occurrences
    - `API_KEY`: 3 occurrences
    - `SECRET`: 2 occurrences

## 🚀 How to Run

### Docker Compose services
- `docker-compose up postgres-lancamentos`
- `docker-compose up environment`
- `docker-compose up ports`
- `docker-compose up healthcheck`
- `docker-compose up postgres-consolidado`
- `docker-compose up environment`
- `docker-compose up ports`
- `docker-compose up healthcheck`
- `docker-compose up rabbitmq`
- `docker-compose up ports`
- `docker-compose up healthcheck`
- `docker-compose up svc-lancamentos`
- `docker-compose up build`
- `docker-compose up environment`
- `docker-compose up ports`
- `docker-compose up depends_on`
- `docker-compose up postgres-lancamentos`
- `docker-compose up rabbitmq`
- `docker-compose up healthcheck`
- `docker-compose up test`

## 🎯 Entrypoints

- `services/consolidado/src/app/main.py`
- `services/lancamentos/src/app/main.py`

## 🔐 Environment Variables (names only)

- `APP_STORAGE_MODE` (appears 2x) - services/consolidado/src/app/api/dependencies.py, services/lancamentos/src/app/api/dependencies.py
- `APP_BROKER_MODE` (appears 2x) - services/consolidado/src/app/api/dependencies.py, services/lancamentos/src/app/api/dependencies.py
- `APP_DB_DSN` (appears 2x) - services/consolidado/src/app/adapters/postgres.py, services/lancamentos/src/app/adapters/postgres.py
- `APP_BROKER_URL` (appears 2x) - services/consolidado/src/app/adapters/rabbitmq.py, services/lancamentos/src/app/adapters/rabbitmq.py
- `APP_BROKER_QUEUE` (appears 2x) - services/consolidado/src/app/adapters/rabbitmq.py, services/lancamentos/src/app/adapters/rabbitmq.py
- `__NEXT_BUILD_ID` (appears 2x) - ui/next-runtime/server/middleware-build-manifest.js
- `CONCAT_ROOT` (appears 1x) - concat_repo_all_text.py
- `MAX_FILE_BYTES` (appears 1x) - concat_repo_all_text.py
- `CONCAT_ROOTS` (appears 1x) - concat_repo_all_text.py
- `CONCAT_OUT_BASENAME` (appears 1x) - concat_repo_all_text.py
- `CONCAT_OUT_PATH` (appears 1x) - concat_repo_all_text.py
- `CONCAT_MODE` (appears 1x) - concat_repo_all_text.py
- `SMART_TRUNCATE_BYTES` (appears 1x) - concat_repo_all_text.py
- `MAX_TOTAL_BYTES` (appears 1x) - concat_repo_all_text.py
- `CONCAT_SIDE_CAR_JSON` (appears 1x) - concat_repo_all_text.py
- `C` (appears 1x) - e2e/tests/support/fullstack.ts
- `PLAYWRIGHT_LANCAMENTOS_URL` (appears 1x) - e2e/tests/support/services.ts
- `PLAYWRIGHT_CONSOLIDADO_URL` (appears 1x) - e2e/tests/support/services.ts
- `NEXT_PUBLIC_LANCAMENTOS_API_URL` (appears 1x) - ui/lib/env.ts
- `NEXT_PUBLIC_CONSOLIDADO_API_URL` (appears 1x) - ui/lib/env.ts
- `NEXT_SERVER_ACTIONS_ENCRYPTION_KEY` (appears 1x) - ui/next-runtime/server/server-reference-manifest.js

## 🌐 API Surface

- `POST /internal/eventos/lancamentos` → `services/consolidado/src/app/api/routes/consolidado.py`
- `GET /consolidado` → `services/consolidado/src/app/api/routes/consolidado.py`
- `GET /consolidado/filiais/{filial_id}` → `services/consolidado/src/app/api/routes/consolidado.py`
- `GET /consolidado/filiais` → `services/consolidado/src/app/api/routes/consolidado.py`
- `GET /metrics` → `services/consolidado/src/app/api/routes/consolidado.py`
- `POST /internal/eventos/lancamentos` → `services/consolidado/src/app/api/routes/consolidado.py`
- `GET /consolidado` → `services/consolidado/src/app/api/routes/consolidado.py`
- `GET /consolidado/filiais/{filial_id}` → `services/consolidado/src/app/api/routes/consolidado.py`
- `GET /consolidado/filiais` → `services/consolidado/src/app/api/routes/consolidado.py`
- `GET /metrics` → `services/consolidado/src/app/api/routes/consolidado.py`
- `GET /health` → `services/consolidado/src/app/api/routes/health.py`
- `GET /ready` → `services/consolidado/src/app/api/routes/health.py`
- `GET /health` → `services/consolidado/src/app/api/routes/health.py`
- `GET /ready` → `services/consolidado/src/app/api/routes/health.py`
- `POST /login` → `services/lancamentos/src/app/api/routes/auth.py`
- `POST /login` → `services/lancamentos/src/app/api/routes/auth.py`
- `GET /health` → `services/lancamentos/src/app/api/routes/health.py`
- `GET /ready` → `services/lancamentos/src/app/api/routes/health.py`
- `GET /metrics` → `services/lancamentos/src/app/api/routes/health.py`
- `GET /health` → `services/lancamentos/src/app/api/routes/health.py`
- `GET /ready` → `services/lancamentos/src/app/api/routes/health.py`
- `GET /metrics` → `services/lancamentos/src/app/api/routes/health.py`
- `PATCH /{tipo_lancamento_id}` → `services/lancamentos/src/app/api/routes/tipos.py`
- `PATCH /{tipo_lancamento_id}` → `services/lancamentos/src/app/api/routes/tipos.py`

## 🤖 RAG/LLM & Observability Signals

### RAG/LLM
- `docs/DIAGRAMAS-RASTREAVEIS.md`
- `docs/PROMPT-CONTEXTO-VIBECODING-INDUSTRIAL.md`
- `docs/REPO-GOVERNANCA-CRP.md`
- `docker-compose.yml`
- `services/consolidado/src/app/api/dependencies.py`
- `services/lancamentos/src/app/api/dependencies.py`
- `.gitignore`
- `concat_repo_all_text.py`
- `e2e/tests/support/fullstack.ts`
- `e2e/tests/support/services.ts`

### Observability
- `concat_repo_all_text.py`
- `ui/package-lock.json`

## ⚠️ Smells / Gaps

### Top TODOs/FIXMEs
- `concat_repo_all_text.py`: 14 occurrences
- `ui/next-env.d.ts`: 1 occurrences

- **Tests present**: Yes (11 test files)
- **.env files found**: No .env files detected

### Largest files
- `ui/next-runtime/static/chunks/polyfills.js`: 110.0 KB
- `ui/package-lock.json`: 106.7 KB
- `concat_repo_all_text.py`: 85.8 KB
- `services/lancamentos/src/app/application/use_cases.py`: 9.7 KB
- `services/lancamentos/src/app/adapters/postgres.py`: 9.4 KB
- `services/lancamentos/tests/test_use_case.py`: 8.2 KB
- `services/lancamentos/tests/test_api.py`: 6.2 KB
- `ui/next-runtime/types/cache-life.d.ts`: 5.7 KB
- `tests/integration/test_services.py`: 5.6 KB
- `services/lancamentos/src/app/api/dependencies.py`: 5.6 KB

## File Index

| # | Path | Size (bytes) | Modified | Language |
|---|------|--------------|----------|----------|
| 1 | `README.md` | 5653 | 2026-04-09T17:41:20.240458 | markdown |
| 2 | `docs/ARQUITETURA-ALVO-MVP.md` | 4067 | 2026-04-09T17:41:16.473753 | markdown |
| 3 | `docs/ARQUITETURA-DE-TRANSICAO.md` | 1220 | 2026-04-09T11:47:49.855318 | markdown |
| 4 | `docs/CONTEXTO.md` | 2332 | 2026-04-09T11:47:49.840119 | markdown |
| 5 | `docs/DIAGRAMAS-RASTREAVEIS.md` | 5634 | 2026-04-09T17:41:11.702763 | markdown |
| 6 | `docs/MODELAGEM-READEQUADA.md` | 2993 | 2026-04-09T11:47:49.847350 | markdown |
| 7 | `docs/PROMPT-CONTEXTO-VIBECODING-INDUSTRIAL.md` | 2823 | 2026-04-09T11:47:49.871225 | markdown |
| 8 | `docs/REPO-GOVERNANCA-CRP.md` | 1446 | 2026-04-09T11:47:49.871225 | markdown |
| 9 | `docs/ROADMAP-EVOLUCAO.md` | 801 | 2026-04-09T11:47:49.867470 | markdown |
| 10 | `docs/UI-MVP.md` | 1556 | 2026-04-09T11:59:48.281136 | markdown |
| 11 | `docs/UI-TRANSICAO-E-EVOLUCAO.md` | 622 | 2026-04-09T11:59:48.294641 | markdown |
| 12 | `docs/adr/ADR-001-separacao-servicos-core.md` | 723 | 2026-04-09T11:47:49.887134 | markdown |
| 13 | `docs/adr/ADR-002-comunicacao-assincrona.md` | 672 | 2026-04-09T11:47:49.893610 | markdown |
| 14 | `docs/adr/ADR-003-hexagonal-leve.md` | 809 | 2026-04-09T11:47:49.901671 | markdown |
| 15 | `docs/adr/ADR-004-seguranca-minima-defensavel.md` | 889 | 2026-04-09T11:47:49.905186 | markdown |
| 16 | `docs/adr/ADR-005-container-first-vs-serverless.md` | 2277 | 2026-04-09T11:59:48.316374 | markdown |
| 17 | `docs/crp/CRP-000-contexto-e-modelagem.md` | 1572 | 2026-04-09T11:47:49.918963 | markdown |
| 18 | `docs/crp/CRP-001-fundacao-servico-lancamentos.md` | 2692 | 2026-04-09T12:12:24.381301 | markdown |
| 19 | `docs/crp/CRP-002-catalogo-auth-auditoria.md` | 2447 | 2026-04-09T13:30:37.539537 | markdown |
| 20 | `docs/crp/CRP-003-servico-consolidado.md` | 2422 | 2026-04-09T13:34:26.753867 | markdown |
| 21 | `docs/crp/CRP-004-integracao-local-observabilidade.md` | 2798 | 2026-04-09T13:42:14.683103 | markdown |
| 22 | `docs/crp/CRP-005-testes-integrados-contratos.md` | 2641 | 2026-04-09T13:44:20.765916 | markdown |
| 23 | `docs/crp/CRP-006-e2e-playwright.md` | 1462 | 2026-04-09T11:47:49.956932 | markdown |
| 24 | `docs/crp/CRP-007-ui-foundation-shell.md` | 2459 | 2026-04-09T14:01:42.168677 | markdown |
| 25 | `docs/crp/CRP-008-ui-lancamentos-e-catalogo.md` | 2549 | 2026-04-09T14:04:00.266095 | markdown |
| 26 | `docs/crp/CRP-009-ui-dashboard-dono.md` | 2157 | 2026-04-09T14:05:55.589590 | markdown |
| 27 | `docs/crp/CRP-010-ui-integracao-e-e2e.md` | 3124 | 2026-04-09T14:53:41.930021 | markdown |
| 28 | `docs/diagrams/fluxo-consulta-dashboard.mmd` | 2548 | 2026-04-09T17:28:47.647273 | text |
| 29 | `docs/diagrams/fluxo-registro-lancamento.mmd` | 1956 | 2026-04-09T17:31:26.990205 | text |
| 30 | `docs/diagrams/fluxo-sincronizacao-consolidado.mmd` | 2283 | 2026-04-09T17:28:30.060147 | text |
| 31 | `docs/diagrams/index.html` | 2979 | 2026-04-09T17:41:35.867033 | html |
| 32 | `docs/diagrams/mapa-componentes-e-arquivos.mmd` | 2953 | 2026-04-09T17:29:12.614532 | text |
| 33 | `docs/diagrams/rendered-industrial/debug/fluxo_consulta_dashboard.mmd` | 2548 | 2026-04-09T19:28:37.524560 | text |
| 34 | `docs/diagrams/rendered-industrial/debug/fluxo_registro_lancamento.mmd` | 1956 | 2026-04-09T19:28:44.843889 | text |
| 35 | `docs/diagrams/rendered-industrial/debug/fluxo_sincronizacao_consolidado.mmd` | 2283 | 2026-04-09T19:28:50.976463 | text |
| 36 | `docs/diagrams/rendered-industrial/debug/mapa_componentes_e_arquivos.mmd` | 3025 | 2026-04-09T19:28:57.413657 | text |
| 37 | `docs/diagrams/rendered-industrial/index.md` | 1088 | 2026-04-09T19:29:03.498477 | markdown |
| 38 | `docs/diagrams/rendered-industrial/manifest.json` | 2406 | 2026-04-09T19:29:03.496956 | json |
| 39 | `docs/diagrams/viewer.js` | 2926 | 2026-04-09T17:40:54.686038 | js |
| 40 | `docker-compose.yml` | 2845 | 2026-04-09T16:48:12.010381 | yaml |
| 41 | `e2e/package.json` | 363 | 2026-04-09T14:22:20.933869 | json |
| 42 | `services/consolidado/pyproject.toml` | 631 | 2026-04-09T13:35:46.505180 | toml |
| 43 | `services/lancamentos/pyproject.toml` | 650 | 2026-04-09T13:35:39.485223 | toml |
| 44 | `ui/next-runtime/package.json` | 20 | 2026-04-09T16:46:42.821832 | json |
| 45 | `ui/next-runtime/types/package.json` | 18 | 2026-04-09T16:46:44.735772 | json |
| 46 | `ui/package.json` | 605 | 2026-04-09T13:47:55.530119 | json |
| 47 | `services/consolidado/src/app/api/__init__.py` | 1 | 2026-04-09T13:32:29.209219 | python |
| 48 | `services/consolidado/src/app/api/dependencies.py` | 3021 | 2026-04-09T13:38:00.623696 | python |
| 49 | `services/consolidado/src/app/api/routes/__init__.py` | 1 | 2026-04-09T13:32:31.633051 | python |
| 50 | `services/consolidado/src/app/api/routes/consolidado.py` | 3722 | 2026-04-09T13:32:20.283273 | python |
| 51 | `services/consolidado/src/app/api/routes/health.py` | 612 | 2026-04-09T13:38:13.037069 | python |
| 52 | `services/consolidado/src/app/main.py` | 2059 | 2026-04-09T14:43:17.010260 | python |
| 53 | `services/lancamentos/src/app/api/__init__.py` | 1 | 2026-04-09T12:11:18.468122 | python |
| 54 | `services/lancamentos/src/app/api/dependencies.py` | 5741 | 2026-04-09T13:36:44.150491 | python |
| 55 | `services/lancamentos/src/app/api/routes/__init__.py` | 1 | 2026-04-09T12:11:21.015929 | python |
| 56 | `services/lancamentos/src/app/api/routes/auth.py` | 1582 | 2026-04-09T13:26:48.542052 | python |
| 57 | `services/lancamentos/src/app/api/routes/health.py` | 926 | 2026-04-09T13:37:11.936660 | python |
| 58 | `services/lancamentos/src/app/api/routes/lancamentos.py` | 4726 | 2026-04-09T13:27:34.997168 | python |
| 59 | `services/lancamentos/src/app/api/routes/tipos.py` | 3842 | 2026-04-09T13:30:02.582009 | python |
| 60 | `services/lancamentos/src/app/main.py` | 2181 | 2026-04-09T14:43:12.135375 | python |
| 61 | `ui/app/api/auth/login/route.ts` | 215 | 2026-04-09T14:50:59.679447 | ts |
| 62 | `ui/app/api/consolidado/filiais/route.ts` | 265 | 2026-04-09T14:51:29.782827 | ts |
| 63 | `ui/app/api/consolidado/route.ts` | 257 | 2026-04-09T14:51:23.702191 | ts |
| 64 | `ui/app/api/lancamentos/route.ts` | 336 | 2026-04-09T14:51:15.445471 | ts |
| 65 | `ui/app/api/tipos-lancamento/[tipoId]/route.ts` | 332 | 2026-04-09T14:51:11.728429 | ts |
| 66 | `ui/app/api/tipos-lancamento/route.ts` | 346 | 2026-04-09T14:51:03.985491 | ts |
| 67 | `.gitignore` | 206 | 2026-04-09T15:06:38.687561 | text |
| 68 | `concat_repo_all_text.py` | 87876 | 2026-01-06T10:20:54.445351 | python |
| 69 | `e2e/.gitkeep` | 1 | 2026-04-09T12:12:17.362434 | text |
| 70 | `e2e/package-lock.json` | 2245 | 2026-04-09T13:46:31.556315 | json |
| 71 | `e2e/playwright.config.ts` | 306 | 2026-04-09T13:45:09.642076 | ts |
| 72 | `e2e/tests/smoke-backend.spec.ts` | 2670 | 2026-04-09T13:45:27.702385 | ts |
| 73 | `e2e/tests/smoke-ui.spec.ts` | 3698 | 2026-04-09T14:25:08.919260 | ts |
| 74 | `e2e/tests/support/fullstack.ts` | 3682 | 2026-04-09T14:49:21.107392 | ts |
| 75 | `e2e/tests/support/services.ts` | 2170 | 2026-04-09T13:45:53.040771 | ts |
| 76 | `scripts/bootstrap_local.py` | 1084 | 2026-04-09T13:39:12.620141 | python |
| 77 | `scripts/smoke_local.py` | 1972 | 2026-04-09T13:39:24.868054 | python |
| 78 | `services/consolidado/Dockerfile` | 204 | 2026-04-09T13:38:48.853648 | text |
| 79 | `services/consolidado/README.md` | 869 | 2026-04-09T13:33:17.097033 | markdown |
| 80 | `services/consolidado/src/app/__init__.py` | 1 | 2026-04-09T13:32:27.070720 | python |
| 81 | `services/consolidado/src/app/adapters/__init__.py` | 1 | 2026-04-09T13:32:40.543164 | python |
| 82 | `services/consolidado/src/app/adapters/in_memory.py` | 2850 | 2026-04-09T13:31:56.707794 | python |
| 83 | `services/consolidado/src/app/adapters/postgres.py` | 5391 | 2026-04-09T13:37:36.006937 | python |
| 84 | `services/consolidado/src/app/adapters/rabbitmq.py` | 2304 | 2026-04-09T13:37:47.953285 | python |
| 85 | `services/consolidado/src/app/application/__init__.py` | 1 | 2026-04-09T13:32:35.058594 | python |
| 86 | `services/consolidado/src/app/application/use_cases.py` | 3779 | 2026-04-09T13:31:46.833728 | python |
| 87 | `services/consolidado/src/app/domain/__init__.py` | 1 | 2026-04-09T13:32:38.397681 | python |
| 88 | `services/consolidado/src/app/domain/models.py` | 2103 | 2026-04-09T13:31:26.870068 | python |
| 89 | `services/consolidado/src/app/domain/ports.py` | 1304 | 2026-04-09T13:31:33.835622 | python |
| 90 | `services/consolidado/tests/test_api.py` | 2124 | 2026-04-09T13:33:08.816105 | python |
| 91 | `services/consolidado/tests/test_use_case.py` | 4383 | 2026-04-09T13:33:29.819628 | python |
| 92 | `services/lancamentos/Dockerfile` | 204 | 2026-04-09T13:38:42.635486 | text |
| 93 | `services/lancamentos/README.md` | 1191 | 2026-04-09T13:30:31.770936 | markdown |
| 94 | `services/lancamentos/src/app/__init__.py` | 1 | 2026-04-09T12:11:16.123078 | python |
| 95 | `services/lancamentos/src/app/adapters/__init__.py` | 1 | 2026-04-09T12:11:26.124328 | python |
| 96 | `services/lancamentos/src/app/adapters/in_memory.py` | 4579 | 2026-04-09T13:26:09.895357 | python |
| 97 | `services/lancamentos/src/app/adapters/jwt_auth.py` | 1319 | 2026-04-09T13:30:05.914186 | python |
| 98 | `services/lancamentos/src/app/adapters/postgres.py` | 9620 | 2026-04-09T13:36:21.965183 | python |
| 99 | `services/lancamentos/src/app/adapters/rabbitmq.py` | 1342 | 2026-04-09T13:36:28.229519 | python |
| 100 | `services/lancamentos/src/app/application/__init__.py` | 1 | 2026-04-09T12:11:22.772919 | python |
| 101 | `services/lancamentos/src/app/application/use_cases.py` | 9967 | 2026-04-09T13:27:21.111126 | python |
| 102 | `services/lancamentos/src/app/contracts/lancamento_registrado.json` | 1165 | 2026-04-09T12:11:33.490479 | json |
| 103 | `services/lancamentos/src/app/domain/__init__.py` | 1 | 2026-04-09T12:11:24.444540 | python |
| 104 | `services/lancamentos/src/app/domain/models.py` | 1893 | 2026-04-09T13:25:21.708130 | python |
| 105 | `services/lancamentos/src/app/domain/ports.py` | 2779 | 2026-04-09T13:25:32.310097 | python |
| 106 | `services/lancamentos/tests/test_api.py` | 6398 | 2026-04-09T13:28:08.492750 | python |
| 107 | `services/lancamentos/tests/test_use_case.py` | 8408 | 2026-04-09T13:29:43.587854 | python |
| 108 | `tests/integration/test_services.py` | 5757 | 2026-04-09T14:47:42.067780 | python |
| 109 | `ui/.dockerignore` | 68 | 2026-04-09T16:48:05.463938 | text |
| 110 | `ui/Dockerfile` | 233 | 2026-04-09T16:48:01.694659 | text |
| 111 | `ui/README.md` | 275 | 2026-04-09T14:01:35.889275 | markdown |
| 112 | `ui/app/(protected)/dashboard/page.tsx` | 140 | 2026-04-09T14:04:51.748893 | tsx |
| 113 | `ui/app/(protected)/lancamentos/page.tsx` | 148 | 2026-04-09T14:02:59.740031 | tsx |
| 114 | `ui/app/(protected)/layout.tsx` | 311 | 2026-04-09T13:49:50.530375 | tsx |
| 115 | `ui/app/(protected)/tipos/page.tsx` | 124 | 2026-04-09T14:03:03.454536 | tsx |
| 116 | `ui/app/globals.css` | 370 | 2026-04-09T13:48:30.487458 | css |
| 117 | `ui/app/layout.tsx` | 380 | 2026-04-09T13:48:36.959014 | tsx |
| 118 | `ui/app/login/page.tsx` | 281 | 2026-04-09T13:49:44.190237 | tsx |
| 119 | `ui/app/page.tsx` | 106 | 2026-04-09T13:49:38.236288 | tsx |
| 120 | `ui/components/app-shell.tsx` | 2046 | 2026-04-09T13:54:26.801610 | tsx |
| 121 | `ui/components/auth-guard.tsx` | 783 | 2026-04-09T14:35:27.031468 | tsx |
| 122 | `ui/components/dashboard-screen.tsx` | 3581 | 2026-04-09T14:19:36.144978 | tsx |
| 123 | `ui/components/lancamentos-screen.tsx` | 3704 | 2026-04-09T14:19:24.867401 | tsx |
| 124 | `ui/components/login-form.tsx` | 1827 | 2026-04-09T14:35:20.809262 | tsx |
| 125 | `ui/components/tipos-screen.tsx` | 2978 | 2026-04-09T14:19:31.885491 | tsx |
| 126 | `ui/lib/backend.ts` | 2741 | 2026-04-09T14:50:41.635110 | ts |
| 127 | `ui/lib/env.ts` | 213 | 2026-04-09T14:18:38.463545 | ts |
| 128 | `ui/lib/http.ts` | 1512 | 2026-04-09T14:50:33.575136 | ts |
| 129 | `ui/lib/mock-auth.ts` | 1474 | 2026-04-09T14:19:04.597059 | ts |
| 130 | `ui/lib/mock-backend.ts` | 4429 | 2026-04-09T14:04:29.258365 | ts |
| 131 | `ui/lib/server-proxy.ts` | 1080 | 2026-04-09T14:50:55.638776 | ts |
| 132 | `ui/next-env.d.ts` | 269 | 2026-04-09T16:46:37.599760 | ts |
| 133 | `ui/next-runtime/app-build-manifest.json` | 17 | 2026-04-09T16:46:44.207663 | json |
| 134 | `ui/next-runtime/build-manifest.json` | 321 | 2026-04-09T16:46:44.206663 | json |
| 135 | `ui/next-runtime/cache/.rscinfo` | 102 | 2026-04-09T16:46:42.421594 | text |
| 136 | `ui/next-runtime/cache/next-devtools-config.json` | 2 | 2026-04-09T16:46:34.577061 | json |
| 137 | `ui/next-runtime/react-loadable-manifest.json` | 2 | 2026-04-09T16:46:44.201668 | json |
| 138 | `ui/next-runtime/server/app-paths-manifest.json` | 2 | 2026-04-09T16:46:44.728233 | json |
| 139 | `ui/next-runtime/server/interception-route-rewrite-manifest.js` | 47 | 2026-04-09T16:46:44.973588 | js |
| 140 | `ui/next-runtime/server/middleware-build-manifest.js` | 446 | 2026-04-09T16:46:44.208169 | js |
| 141 | `ui/next-runtime/server/middleware-manifest.json` | 83 | 2026-04-09T16:46:44.973588 | json |
| 142 | `ui/next-runtime/server/middleware-react-loadable-manifest.js` | 35 | 2026-04-09T16:46:44.208169 | js |
| 143 | `ui/next-runtime/server/next-font-manifest.js` | 113 | 2026-04-09T16:46:44.208169 | js |
| 144 | `ui/next-runtime/server/next-font-manifest.json` | 77 | 2026-04-09T16:46:44.208169 | json |
| 145 | `ui/next-runtime/server/pages-manifest.json` | 2 | 2026-04-09T16:46:44.728233 | json |
| 146 | `ui/next-runtime/server/server-reference-manifest.js` | 140 | 2026-04-09T16:46:44.735772 | js |
| 147 | `ui/next-runtime/server/server-reference-manifest.json` | 97 | 2026-04-09T16:46:44.735772 | json |
| 148 | `ui/next-runtime/static/chunks/polyfills.js` | 112594 | 2026-04-09T16:46:44.277281 | js |
| 149 | `ui/next-runtime/static/development/_buildManifest.js` | 238 | 2026-04-09T16:46:44.304422 | js |
| 150 | `ui/next-runtime/static/development/_ssgManifest.js` | 76 | 2026-04-09T16:46:44.277281 | js |
| 151 | `ui/next-runtime/types/cache-life.d.ts` | 5863 | 2026-04-09T16:46:44.743296 | ts |
| 152 | `ui/next-runtime/types/routes.d.ts` | 1378 | 2026-04-09T16:46:45.115424 | ts |
| 153 | `ui/next.config.ts` | 213 | 2026-04-09T16:46:26.325109 | ts |
| 154 | `ui/package-lock.json` | 109305 | 2026-04-09T13:52:35.775064 | json |
| 155 | `ui/tests/app-shell.test.tsx` | 1414 | 2026-04-09T13:53:51.417265 | tsx |
| 156 | `ui/tests/auth-guard.test.tsx` | 1343 | 2026-04-09T14:38:23.469046 | tsx |
| 157 | `ui/tests/dashboard-screen.test.tsx` | 3363 | 2026-04-09T14:20:42.607400 | tsx |
| 158 | `ui/tests/lancamentos-screen.test.tsx` | 3624 | 2026-04-09T14:20:15.632720 | tsx |
| 159 | `ui/tests/login-form.test.tsx` | 2072 | 2026-04-09T14:35:42.244205 | tsx |
| 160 | `ui/tests/tipos-screen.test.tsx` | 2224 | 2026-04-09T14:20:29.061112 | tsx |
| 161 | `ui/tsconfig.json` | 737 | 2026-04-09T16:46:37.570292 | json |
| 162 | `ui/vitest.config.ts` | 265 | 2026-04-09T13:50:15.783752 | ts |
| 163 | `ui/vitest.setup.ts` | 165 | 2026-04-09T13:56:27.673518 | ts |
---

# Files

## [1] README.md

````markdown
# FILE: README.md
# FULL: c:\Projetos\teste-banco-c4\README.md
# SIZE: 5653 bytes
# MTIME: 2026-04-09T17:41:20.240458
# NOTE: Concatenated snapshot for review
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

## Regra de ouro para a banca

Não vender o projeto como “plataforma enterprise multi-cloud completa”.

Vender como:

> “Solução simples, desacoplada e evolutiva para fluxo de caixa multi-filial, com lançamento resiliente, consolidado assíncrono, rastreabilidade e espaço claro para transição e endurecimento arquitetural.”

````

## [2] docs/ARQUITETURA-ALVO-MVP.md

````markdown
# FILE: docs/ARQUITETURA-ALVO-MVP.md
# FULL: c:\Projetos\teste-banco-c4\docs\ARQUITETURA-ALVO-MVP.md
# SIZE: 4067 bytes
# MTIME: 2026-04-09T17:41:16.473753
# NOTE: Concatenated snapshot for review
# ARQUITETURA ALVO — MVP

## Visão geral

A arquitetura alvo do MVP possui dois serviços centrais:

- **svc-lancamentos** — sistema transacional responsável por registrar fatos de caixa;
- **svc-consolidado** — sistema analítico responsável por projetar saldo diário.

A comunicação entre eles é **assíncrona**, de forma que a indisponibilidade do consolidado não bloqueie os lançamentos.

## Componentes

### Frontend
- interface web simples para cadastro e consulta;
- autenticação básica por usuário;
- área de consulta do consolidado.

### svc-lancamentos
Responsabilidades:
- autenticar usuário;
- validar RBAC;
- validar tipo de lançamento;
- persistir lançamento;
- registrar auditoria básica;
- publicar evento `LancamentoRegistrado`.

### Broker / fila
Responsabilidades:
- desacoplar disponibilidade;
- absorver picos;
- permitir processamento assíncrono pelo consolidado.

### svc-consolidado
Responsabilidades:
- consumir eventos do broker;
- atualizar projeção de consolidado diário;
- expor consulta por data e por filial;
- usar cache para leitura.

### Persistência
- banco transacional do serviço de lançamentos;
- banco / schema de leitura do consolidado;
- cache simples para consultas mais frequentes.

## Justificativa do estilo arquitetural

### Separação em dois serviços
A exigência central do teste é que o serviço de lançamentos continue disponível mesmo se o consolidado cair. A separação em dois serviços atende esse requisito por desenho.

### Comunicação assíncrona
Evita acoplamento de disponibilidade entre serviços e ajuda a lidar com carga de leitura/processamento do consolidado.

### Hexagonal leve
O domínio fica isolado de detalhes de infraestrutura, facilitando testes e futura troca de adapters locais por implementações reais.

## Observabilidade mínima do MVP

- logs estruturados com `correlation_id`;
- health checks por serviço;
- métricas básicas: total de lançamentos, falhas de processamento, backlog do consumidor, latência de consulta;
- endpoint `/health` e `/ready`.

## Segurança mínima do MVP

- JWT simples para autenticação;
- RBAC por perfil;
- TLS em ambiente real;
- auditoria append-only do lançamento;
- mascaramento de dados sensíveis nos logs.

## Tecnologias defensáveis para demo local

### Backend
- Python + FastAPI
- Pydantic
- pytest

### Mensageria
- RabbitMQ ou broker leve equivalente em docker compose
- adapter in-memory para testes unitários

### Persistência
- PostgreSQL local em docker compose
- SQLite/in-memory apenas em testes

### E2E
- Playwright + Chromium

## Diagrama textual

```text
[Web UI]
   |
   v
[svc-lancamentos] ---> [DB Lançamentos]
      |
      +--> [Auditoria append-only]
      |
      +--> [Broker/Fila] ---> [svc-consolidado] ---> [DB Consolidado]
                                                                                               +--> [Cache de leitura]
```

## Diagramas rastreaveis do fluxo real

Os diagramas abaixo sao derivados do codigo atual do repositorio e mantem rastreabilidade por componente e arquivo. As fontes editaveis estao em `docs/diagrams/*.mmd`, a leitura guiada complementar esta em `docs/DIAGRAMAS-RASTREAVEIS.md` e o visualizador HTML local esta em `docs/diagrams/index.html`.

### Mapa estrutural de componentes e arquivos

Fonte Mermaid: `docs/diagrams/mapa-componentes-e-arquivos.mmd`

![Mapa estrutural de componentes e arquivos](diagrams/rendered/mapa-componentes-e-arquivos.svg)

### Fluxo de registro de lancamento

Fonte Mermaid: `docs/diagrams/fluxo-registro-lancamento.mmd`

![Fluxo de registro de lancamento](diagrams/rendered/fluxo-registro-lancamento.svg)

### Fluxo de sincronizacao com consolidado

Fonte Mermaid: `docs/diagrams/fluxo-sincronizacao-consolidado.mmd`

![Fluxo de sincronizacao com consolidado](diagrams/rendered/fluxo-sincronizacao-consolidado.svg)

### Fluxo de consulta do dashboard

Fonte Mermaid: `docs/diagrams/fluxo-consulta-dashboard.mmd`

![Fluxo de consulta do dashboard](diagrams/rendered/fluxo-consulta-dashboard.svg)

````

## [3] docs/ARQUITETURA-DE-TRANSICAO.md

```markdown
# FILE: docs/ARQUITETURA-DE-TRANSICAO.md
# FULL: c:\Projetos\teste-banco-c4\docs\ARQUITETURA-DE-TRANSICAO.md
# SIZE: 1220 bytes
# MTIME: 2026-04-09T11:47:49.855318
# NOTE: Concatenated snapshot for review
# ARQUITETURA DE TRANSIÇÃO

A arquitetura de transição registra o que faz sentido na evolução imediata do sistema, mas não precisa ser implementado no MVP.

## Itens de transição

### 1. PWA para contingência operacional
- transformar a interface web em PWA;
- permitir lançamento local temporário em indisponibilidade de rede;
- sincronizar quando a conectividade retornar.

### 2. Sync assíncrono de contingência
- fila específica de sincronização;
- política de reenvio;
- reconciliação por `idempotency_key` e `correlation_id`.

### 3. Arquitetura de migração
Se o cenário exigir legado:
- captura gradual de novos lançamentos pelo novo serviço;
- relatório consolidado convivendo com sistema anterior até migração completa.

### 4. Hardening de observabilidade
- tracing distribuído;
- dashboards por fluxo;
- alertas operacionais.

### 5. Endurecimento de segurança
- JWKS;
- rotação de chave;
- trilha de auditoria enriquecida;
- políticas de rate limit mais elaboradas.

## Justificativa

Esses itens aumentam robustez operacional, mas trazem custo cognitivo e de implementação. No contexto do teste, devem ser apresentados como próximos passos e não como requisito do MVP.

```

## [4] docs/CONTEXTO.md

```markdown
# FILE: docs/CONTEXTO.md
# FULL: c:\Projetos\teste-banco-c4\docs\CONTEXTO.md
# SIZE: 2332 bytes
# MTIME: 2026-04-09T11:47:49.840119
# NOTE: Concatenated snapshot for review
# CONTEXTO — leitura arquitetural readequada do desafio

## Problema de negócio

Um comerciante precisa controlar o fluxo de caixa diário com lançamentos de débito e crédito e visualizar um relatório de saldo diário consolidado.

## Requisitos explícitos do enunciado

- serviço que faça o controle de lançamentos;
- serviço do consolidado diário;
- mapeamento de domínios funcionais e capacidades de negócio;
- refinamento de requisitos funcionais e não funcionais;
- desenho completo da arquitetura alvo;
- justificativa de ferramentas, tecnologias e estilo arquitetural;
- testes;
- README com instruções claras;
- repositório público com documentação de projeto.

## Requisitos não funcionais explícitos

- o serviço de controle de lançamentos **não deve ficar indisponível** se o sistema de consolidado diário cair;
- em dias de pico, o serviço de consolidado diário recebe **50 requisições por segundo**, com **no máximo 5% de perda**.

## Hipóteses arquiteturais assumidas

Estas hipóteses vieram da modelagem assistida por IA e devem ser registradas como hipóteses de projeto, não como fatos do enunciado:

- operação multi-filial;
- cerca de 10 filiais;
- 100+ funcionários realizando lançamentos;
- segregação por perfil: operador, supervisor e dono;
- necessidade de rastreabilidade por usuário, filial, data/hora e origem da operação;
- necessidade de cadastro de tipos de lançamento;
- visão do consolidado geral com drilldown por filial.

## Posição arquitetural adotada

O projeto será apresentado em três camadas de maturidade:

### 1. MVP
Entrega o que prova o desafio de forma clara e executável.

### 2. Arquitetura de Transição
Mostra decisões relevantes que fariam sentido no crescimento do sistema, mas que não precisam ser implementadas agora.

### 3. Evolução Futura
Registra endurecimento de produção, expansão operacional e itens avançados.

## O que não será tratado como centro do MVP

- multi-cloud como objetivo principal;
- offline-first totalmente operacional;
- auth service separado;
- service mesh, mTLS interno, zero trust completo;
- CDC / outbox em produção;
- custos detalhados por provedor.

Esses itens continuam válidos como visão de transição ou evolução, mas não devem competir com o problema central do teste.

```

## [5] docs/DIAGRAMAS-RASTREAVEIS.md

````markdown
# FILE: docs/DIAGRAMAS-RASTREAVEIS.md
# FULL: c:\Projetos\teste-banco-c4\docs\DIAGRAMAS-RASTREAVEIS.md
# SIZE: 5634 bytes
# MTIME: 2026-04-09T17:41:11.702763
# NOTE: Concatenated snapshot for review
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

````

## [6] docs/MODELAGEM-READEQUADA.md

```markdown
# FILE: docs/MODELAGEM-READEQUADA.md
# FULL: c:\Projetos\teste-banco-c4\docs\MODELAGEM-READEQUADA.md
# SIZE: 2993 bytes
# MTIME: 2026-04-09T11:47:49.847350
# NOTE: Concatenated snapshot for review
# MODELAGEM READEQUADA

## Domínios funcionais

### 1. Gestão de Lançamentos
Responsável por registrar, validar e persistir débitos e créditos.

### 2. Consolidado Diário
Responsável por projetar os lançamentos em uma visão analítica diária para consulta.

### 3. Catálogo de Tipos
Responsável por cadastrar e gerenciar tipos de débito e crédito.

### 4. Identidade e Acesso
Responsável por autenticação e autorização por perfil.

### 5. Auditoria
Responsável por registrar fatos operacionais relevantes do lançamento.

## Capacidades de negócio

### Gestão de Lançamentos
- registrar lançamento;
- validar tipo de lançamento;
- vincular lançamento a usuário e filial;
- persistir lançamento;
- emitir evento de lançamento confirmado.

### Consolidado Diário
- consolidar saldo diário geral;
- consolidar por filial;
- responder consulta com cache de leitura;
- recalcular projeções quando receber novos eventos.

### Catálogo de Tipos
- cadastrar tipo de crédito;
- cadastrar tipo de débito;
- ativar e inativar tipo;
- listar tipos válidos.

### Identidade e Acesso
- autenticar usuário;
- autorizar por papel;
- filtrar visualização conforme escopo do perfil.

### Auditoria
- registrar quem lançou;
- registrar filial;
- registrar timestamp;
- registrar correlação da operação.

## Agregados e modelos

### Entidade central — Lancamento
- `id`
- `business_date`
- `tipo_lancamento_id`
- `natureza` (`DEBITO` | `CREDITO`)
- `valor`
- `descricao`
- `filial_id`
- `usuario_id`
- `status` (`REGISTRADO` | `PROCESSADO` | `FALHA_PROCESSAMENTO`)
- `idempotency_key`
- `correlation_id`
- `created_at`

### Entidade de suporte — TipoLancamento
- `id`
- `nome`
- `natureza`
- `ativo`
- `created_at`

### Entidade de suporte — Filial
- `id`
- `nome`
- `codigo`
- `ativo`

### Entidade de suporte — Usuario
- `id`
- `nome`
- `email`
- `perfil` (`OPERADOR` | `SUPERVISOR` | `DONO`)
- `filial_id`
- `ativo`

### Evento de auditoria — AuditoriaLancamento
- `id`
- `lancamento_id`
- `acao`
- `usuario_id`
- `filial_id`
- `timestamp`
- `correlation_id`
- `ip_origem` (opcional no MVP)

### Read model — ConsolidadoDiario
> Tratar como projeção materializada, não como agregado transacional.

- `business_date`
- `filial_id` (nulo para visão geral)
- `total_creditos`
- `total_debitos`
- `saldo`
- `quantidade_lancamentos`
- `updated_at`

## RBAC simplificado e defensável

| Capacidade | Operador | Supervisor | Dono |
|---|---:|---:|---:|
| Registrar lançamento | ✅ | ✅ | ✅ |
| Ver próprios lançamentos | ✅ | ✅ | ✅ |
| Ver lançamentos da filial | ❌ | ✅ | ✅ |
| Ver consolidado por filial | ❌ | ✅ | ✅ |
| Ver consolidado geral | ❌ | ❌ | ✅ |
| Gerenciar tipos de lançamento | ❌ | ❌ | ✅ |

## Deliberação importante

O modo offline, sync local, política de reconciliação e autenticação offline **não fazem parte do núcleo do MVP**. Esses itens ficam registrados em arquitetura de transição.

```

## [7] docs/PROMPT-CONTEXTO-VIBECODING-INDUSTRIAL.md

```markdown
# FILE: docs/PROMPT-CONTEXTO-VIBECODING-INDUSTRIAL.md
# FULL: c:\Projetos\teste-banco-c4\docs\PROMPT-CONTEXTO-VIBECODING-INDUSTRIAL.md
# SIZE: 2823 bytes
# MTIME: 2026-04-09T11:47:49.871225
# NOTE: Concatenated snapshot for review
# PROMPT DE CONTEXTUALIZAÇÃO — VIBECODING INDUSTRIAL

Use este contexto como mensagem-base para qualquer LLM que vá ajudar na implementação do repositório `teste-banco-c4`.

---

Você está trabalhando no repositório `teste-banco-c4`, um teste técnico de arquitetura para a FCamara com contexto de alocação no Banco Carrefour.

Objetivo: entregar uma solução simples, defensável e evolutiva para controle de fluxo de caixa diário com dois serviços principais:

1. `svc-lancamentos`
   - registra débitos e créditos;
   - valida tipo de lançamento;
   - associa lançamento a usuário e filial;
   - registra auditoria básica;
   - publica evento assíncrono.

2. `svc-consolidado`
   - consome eventos de lançamento;
   - mantém projeção de consolidado diário;
   - expõe consulta geral e por filial.

Restrições importantes:
- o serviço de lançamentos não pode depender da disponibilidade do consolidado;
- o consolidado deve suportar picos de 50 req/s com até 5% de perda aceitável;
- o projeto precisa de README, documentação arquitetural, testes e instruções de execução local.

Decisões arquiteturais já tomadas:
- dois serviços core: lançamentos e consolidado;
- comunicação assíncrona entre serviços;
- hexagonal leve com adapters locais e domínio desacoplado;
- autenticação simples via JWT no MVP;
- RBAC por perfil;
- auditoria append-only básica;
- observabilidade mínima: logs estruturados, correlation_id, health checks e métricas básicas.

O que é MVP:
- entrega executável e simples;
- foco em provar o desacoplamento entre serviços;
- testes unitários e preparação para integração/E2E;
- docker compose para execução local.

O que é arquitetura de transição:
- PWA/offline-first;
- sincronização local;
- arquitetura de migração de legado;
- endurecimento de segurança;
- observabilidade mais robusta.

O que NÃO deve ser centro da implementação agora:
- multi-cloud como objetivo principal;
- auth service separado;
- OAuth2 completo entre serviços;
- mTLS interno;
- outbox/CDC em produção;
- service mesh;
- qualquer sofisticação que roube foco do problema central.

Método obrigatório de trabalho:
- seguir Vibecoding Industrial;
- cada mudança relevante deve vir em CRP separado;
- cada CRP precisa declarar branch específica, escopo, zona proibida e DoD verificável;
- toda entrega deve incluir testes unitários e preparação explícita para testes integrados/E2E;
- usar nome de branch por CRP no formato `crp-XXXX-descricao-curta`;
- manter documentação e ADRs alinhadas ao código.

Regra editorial:
- preferir decisões simples, justificadas e demonstráveis;
- evitar overengineering;
- tudo o que for sofisticado demais para o teste deve ir para arquitetura de transição ou roadmap de evolução.

---

```

## [8] docs/REPO-GOVERNANCA-CRP.md

```markdown
# FILE: docs/REPO-GOVERNANCA-CRP.md
# FULL: c:\Projetos\teste-banco-c4\docs\REPO-GOVERNANCA-CRP.md
# SIZE: 1446 bytes
# MTIME: 2026-04-09T11:47:49.871225
# NOTE: Concatenated snapshot for review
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

```

## [9] docs/ROADMAP-EVOLUCAO.md

```markdown
# FILE: docs/ROADMAP-EVOLUCAO.md
# FULL: c:\Projetos\teste-banco-c4\docs\ROADMAP-EVOLUCAO.md
# SIZE: 801 bytes
# MTIME: 2026-04-09T11:47:49.867470
# NOTE: Concatenated snapshot for review
# ROADMAP DE EVOLUÇÃO

## Evolução 1 — robustez de integração
- outbox pattern;
- retry com DLQ;
- reprocessamento seguro;
- contratos versionados entre serviços.

## Evolução 2 — segurança e identidade
- auth service separado;
- OAuth2/OIDC;
- client credentials entre serviços;
- revogação e rotação formais.

## Evolução 3 — resiliência avançada
- sincronização offline madura;
- regras de reconciliação operacional;
- telemetria de conectividade por filial.

## Evolução 4 — portabilidade de infraestrutura
- adapters reais por ambiente alvo;
- IaC;
- custos estimados por cenário de deploy;
- SLOs por serviço.

## Evolução 5 — governança e operação
- pipeline de contratos;
- gates de arquitetura;
- DoD automatizado por stage;
- dashboards executivos.

```

## [10] docs/UI-MVP.md

```markdown
# FILE: docs/UI-MVP.md
# FULL: c:\Projetos\teste-banco-c4\docs\UI-MVP.md
# SIZE: 1556 bytes
# MTIME: 2026-04-09T11:59:48.281136
# NOTE: Concatenated snapshot for review
# UI MVP

## Objetivo
Demonstrar valor de negócio com o menor volume possível de interface, sem competir com a arquitetura.

## Perfis cobertos

### Operação
- Funcionário: registra lançamentos e consulta os próprios lançamentos.
- Supervisor: consulta lançamentos da própria filial.

### Dono do negócio
- Consulta consolidado diário geral.
- Faz drilldown por filial.
- Visualiza totais de crédito, débito e saldo.

## Telas do MVP

### 1. Login
Campos:
- email ou usuário;
- senha.

Estados:
- carregando;
- autenticado;
- erro de credenciais.

### 2. Lançamentos
Campos:
- data de negócio;
- tipo de lançamento;
- valor;
- descrição;
- filial (somente quando papel permitir).

Elementos:
- botão salvar;
- feedback de sucesso/erro;
- grid com últimos lançamentos visíveis ao usuário.

### 3. Catálogo de tipos
Campos:
- nome;
- natureza: DÉBITO | CRÉDITO;
- ativo/inativo.

Elementos:
- cadastro;
- edição simples;
- inativação.

### 4. Dashboard do dono
Elementos:
- card de créditos do dia;
- card de débitos do dia;
- card de saldo do dia;
- tabela por filial;
- drilldown simples da filial selecionada;
- botão de refresh.

## Não entra no MVP
- design system sofisticado;
- filtros avançados multi-dimensão;
- gráficos complexos;
- tema por perfil;
- offline-first na UI;
- notificações em tempo real.

## Diretrizes técnicas
- UI web única em Next.js ou equivalente dominado pelo candidato;
- consumo via APIs estáveis;
- estados de erro explícitos;
- data-testids obrigatórios para automação E2E.

```

## [11] docs/UI-TRANSICAO-E-EVOLUCAO.md

```markdown
# FILE: docs/UI-TRANSICAO-E-EVOLUCAO.md
# FULL: c:\Projetos\teste-banco-c4\docs\UI-TRANSICAO-E-EVOLUCAO.md
# SIZE: 622 bytes
# MTIME: 2026-04-09T11:59:48.294641
# NOTE: Concatenated snapshot for review
# UI — transição e evolução

## Transição
Itens plausíveis logo após o MVP:
- PWA para contingência operacional;
- indicadores de backlog de processamento do consolidado;
- filtros por período, filial e tipo de lançamento;
- histórico de auditoria por lançamento;
- paginação e busca.

## Evolução
Itens que fazem sentido apenas depois do MVP estabilizado:
- dashboards em tempo real;
- gráficos comparativos por período;
- alertas operacionais;
- modo offline com sincronização;
- trilha de aprovação/revisão;
- exportação de relatórios;
- feature flags visuais e personalização por papel.

```

## [12] docs/adr/ADR-001-separacao-servicos-core.md

```markdown
# FILE: docs/adr/ADR-001-separacao-servicos-core.md
# FULL: c:\Projetos\teste-banco-c4\docs\adr\ADR-001-separacao-servicos-core.md
# SIZE: 723 bytes
# MTIME: 2026-04-09T11:47:49.887134
# NOTE: Concatenated snapshot for review
# ADR-001 — separação dos serviços core

## Status
Aceita

## Contexto
O teste exige dois serviços principais e explicita que o serviço de lançamentos não pode ficar indisponível se o consolidado cair.

## Decisão
Adotar dois serviços core:
- `svc-lancamentos`
- `svc-consolidado`

Catálogo de tipos, autenticação simples e auditoria básica permanecem internos ao `svc-lancamentos` na v1.

## Consequências
### Positivas
- atende o requisito principal de disponibilidade por desenho;
- facilita demonstrar bounded contexts e responsabilidades claras;
- permite evolução incremental.

### Negativas
- há comunicação distribuída entre serviços;
- exige contrato de integração e testes específicos.

```

## [13] docs/adr/ADR-002-comunicacao-assincrona.md

```markdown
# FILE: docs/adr/ADR-002-comunicacao-assincrona.md
# FULL: c:\Projetos\teste-banco-c4\docs\adr\ADR-002-comunicacao-assincrona.md
# SIZE: 672 bytes
# MTIME: 2026-04-09T11:47:49.893610
# NOTE: Concatenated snapshot for review
# ADR-002 — comunicação assíncrona entre lançamentos e consolidado

## Status
Aceita

## Contexto
O consolidado depende dos lançamentos, mas não pode bloquear a operação transacional.

## Decisão
Usar comunicação assíncrona via broker/fila entre `svc-lancamentos` e `svc-consolidado`.

## Consequências
### Positivas
- desacoplamento de disponibilidade;
- absorção melhor de picos;
- evolução futura para retry, DLQ e outbox.

### Negativas
- consistência eventual no consolidado;
- necessidade de consumidor idempotente.

## Fora do MVP
- outbox pattern;
- CDC;
- sync offline.

Esses itens ficam registrados em arquitetura de transição/evolução.

```

## [14] docs/adr/ADR-003-hexagonal-leve.md

```markdown
# FILE: docs/adr/ADR-003-hexagonal-leve.md
# FULL: c:\Projetos\teste-banco-c4\docs\adr\ADR-003-hexagonal-leve.md
# SIZE: 809 bytes
# MTIME: 2026-04-09T11:47:49.901671
# NOTE: Concatenated snapshot for review
# ADR-003 — arquitetura hexagonal leve com adapters locais

## Status
Aceita

## Contexto
O projeto precisa ser fácil de testar, rodar localmente e evoluir sem acoplamento prematuro a infraestrutura específica.

## Decisão
Adotar arquitetura hexagonal leve:
- domínio isolado;
- portas explícitas para persistência, mensageria e cache;
- adapters locais/in-memory para testes;
- adapters docker/local para execução do MVP.

## Consequências
### Positivas
- melhora testabilidade;
- simplifica troca de infraestrutura;
- reduz dependência acidental de framework e SDK.

### Negativas
- adiciona disciplina de design;
- exige manter contratos de portas coerentes.

## Deliberação importante
A noção de multi-cloud fica apenas como possibilidade futura, não como objetivo principal deste teste.

```

## [15] docs/adr/ADR-004-seguranca-minima-defensavel.md

```markdown
# FILE: docs/adr/ADR-004-seguranca-minima-defensavel.md
# FULL: c:\Projetos\teste-banco-c4\docs\adr\ADR-004-seguranca-minima-defensavel.md
# SIZE: 889 bytes
# MTIME: 2026-04-09T11:47:49.905186
# NOTE: Concatenated snapshot for review
# ADR-004 — segurança mínima defensável para o MVP

## Status
Aceita

## Contexto
O teste cita segurança e critérios de consumo de serviços, mas o problema de negócio continua sendo um fluxo de caixa diário com dois serviços centrais.

## Decisão
Adotar no MVP:
- autenticação via JWT simples;
- RBAC por perfil;
- trilha de auditoria append-only básica;
- TLS em ambiente real;
- mascaramento de dados sensíveis em logs.

## Consequências
### Positivas
- atende o essencial sem inflar a arquitetura;
- sustenta rastreabilidade e segregação por papel;
- mantém a solução fácil de demonstrar.

### Negativas
- não cobre cenários avançados de identidade;
- não implementa federação, JWKS nem auth service dedicado.

## Fora do MVP
- auth service separado;
- OAuth2/OIDC completo;
- client credentials entre serviços;
- mTLS interno;
- autenticação offline.

```

## [16] docs/adr/ADR-005-container-first-vs-serverless.md

```markdown
# FILE: docs/adr/ADR-005-container-first-vs-serverless.md
# FULL: c:\Projetos\teste-banco-c4\docs\adr\ADR-005-container-first-vs-serverless.md
# SIZE: 2277 bytes
# MTIME: 2026-04-09T11:59:48.316374
# NOTE: Concatenated snapshot for review
# ADR-005 — container-first no MVP, serverless como evolução

## Status
Aceita

## Contexto
O desafio pede uma solução com dois serviços centrais, testes, README com instruções claras para rodar localmente e documentação arquitetural completa. Também pede justificativa explícita do tipo de arquitetura e das tecnologias escolhidas.

Ao mesmo tempo, a solução já prevê UI web simples, broker/fila, serviço transacional e serviço analítico. A banca precisa conseguir entender e executar o projeto com atrito mínimo.

## Opções avaliadas

### Opção A — serverless-first
**Prós**
- escala automática;
- bom ajuste para workloads assíncronos e elásticos;
- custo potencialmente menor em uso intermitente.

**Contras**
- aumenta o custo cognitivo da entrega;
- complica a execução local e a demonstração para a banca;
- tende a espalhar responsabilidades operacionais entre serviços gerenciados;
- desloca a conversa para plataforma, não para solução.

### Opção B — container-first
**Prós**
- execução local previsível com `docker compose`;
- facilita subir UI, APIs, broker e persistência como sistema único demonstrável;
- reduz ruído operacional na avaliação;
- continua compatível com evolução posterior para plataforma gerenciada.

**Contras**
- exige composição explícita de containers locais;
- não explora elasticidade automática de nuvem no MVP.

## Decisão
Adotar **container-first** no MVP.

A arquitetura será empacotada e demonstrada com containers, priorizando reprodutibilidade, simplicidade operacional e clareza para avaliação. O uso de serverless fica explicitamente documentado como evolução possível para consumidores assíncronos, consultas de consolidado e jobs auxiliares.

## Consequências

### Positivas
- entrega mais fácil de rodar e revisar;
- melhor aderência ao pedido de README local e testes;
- menor risco de overengineering;
- boa base para E2E em pipeline com Playwright.

### Negativas
- menor sofisticação de runtime na primeira versão;
- parte da elasticidade fica demonstrada mais por desenho do que por infraestrutura final.

## Nota de arquitetura
A escolha **não** invalida serverless. Apenas o reposiciona para o lugar certo: evolução, não espetáculo no MVP.

```

## [17] docs/crp/CRP-000-contexto-e-modelagem.md

```markdown
# FILE: docs/crp/CRP-000-contexto-e-modelagem.md
# FULL: c:\Projetos\teste-banco-c4\docs\crp\CRP-000-contexto-e-modelagem.md
# SIZE: 1572 bytes
# MTIME: 2026-04-09T11:47:49.918963
# NOTE: Concatenated snapshot for review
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

```

## [18] docs/crp/CRP-001-fundacao-servico-lancamentos.md

```markdown
# FILE: docs/crp/CRP-001-fundacao-servico-lancamentos.md
# FULL: c:\Projetos\teste-banco-c4\docs\crp\CRP-001-fundacao-servico-lancamentos.md
# SIZE: 2692 bytes
# MTIME: 2026-04-09T12:12:24.381301
# NOTE: Concatenated snapshot for review
# CRP-001 — fundação do serviço de lançamentos

## Branch
`crp-001-fundacao-servico-lancamentos`

## Objetivo
Criar a base do `svc-lancamentos` com domínio, portas, adapters locais e API mínima.

## Escopo
- estruturar `services/lancamentos`;
- criar modelos de domínio: `Lancamento`, `TipoLancamento`, `Usuario`, `Filial`, `AuditoriaLancamento`;
- criar portas para repositório, mensageria e auditoria;
- criar adapters in-memory;
- criar endpoint de health;
- criar endpoint de registro de lançamento.

## Zona proibida
- não acoplar serviço diretamente ao consolidado;
- não implementar offline-first;
- não criar adapter real multi-cloud.

## Testes unitários obrigatórios
- validação de lançamento válido;
- rejeição de tipo inexistente/inativo;
- geração de `idempotency_key` e `correlation_id`;
- persistência e auditoria básica;
- publicação best-effort de evento.

## Preparação para integração/E2E
- expor contrato do evento `LancamentoRegistrado`;
- criar fixture previsível para autenticação em ambiente local;
- garantir endpoint estável para automação futura.

## DoD
- API local sobe;
- testes unitários do serviço passam;
- evento de lançamento está documentado;
- README do serviço explica como rodar e testar.

## Prompt sugerido
Implemente o CRP-001 no repositório `teste-banco-c4` na branch `crp-001-fundacao-servico-lancamentos`. Construa a fundação do `svc-lancamentos` com arquitetura hexagonal leve, adapters in-memory, endpoint de health e endpoint de registro de lançamento. Escreva testes unitários obrigatórios e prepare o contrato do evento para futura integração e smoke E2E. Não introduza integração síncrona com o consolidado.

## Execucao atual

### Resumo objetivo
- objetivo: fundar o `svc-lancamentos` com API minima, dominio desacoplado e contrato de evento inicial;
- escopo: endpoint de health, endpoint de registro, validacao de tipo, auditoria basica, publicacao best-effort e fixture local previsivel;
- zona proibida: sem acoplamento sincrono ao consolidado, sem broker real, sem offline-first, sem adapters multi-cloud;
- testes obrigatorios: validacao de lancamento, rejeicao de tipo invalido/inativo, geracao de `idempotency_key` e `correlation_id`, persistencia, auditoria e publicacao best-effort;
- DoD: API local sobe, testes unitarios passam, evento documentado e README do servico explica execucao.

### Evidencias esperadas neste CRP
- codigo do servico em `services/lancamentos`;
- contrato `LancamentoRegistrado` em `services/lancamentos/src/app/contracts/lancamento_registrado.json`;
- pasta `e2e/` reservada para os proximos CRPs;
- documentacao de execucao e testes atualizada.

```

## [19] docs/crp/CRP-002-catalogo-auth-auditoria.md

```markdown
# FILE: docs/crp/CRP-002-catalogo-auth-auditoria.md
# FULL: c:\Projetos\teste-banco-c4\docs\crp\CRP-002-catalogo-auth-auditoria.md
# SIZE: 2447 bytes
# MTIME: 2026-04-09T13:30:37.539537
# NOTE: Concatenated snapshot for review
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

```

## [20] docs/crp/CRP-003-servico-consolidado.md

```markdown
# FILE: docs/crp/CRP-003-servico-consolidado.md
# FULL: c:\Projetos\teste-banco-c4\docs\crp\CRP-003-servico-consolidado.md
# SIZE: 2422 bytes
# MTIME: 2026-04-09T13:34:26.753867
# NOTE: Concatenated snapshot for review
# CRP-003 — serviço de consolidado diário

## Branch
`crp-003-servico-consolidado`

## Objetivo
Criar o `svc-consolidado` como consumidor assíncrono de eventos de lançamento e expositor de consultas diárias.

## Escopo
- estruturar `services/consolidado`;
- criar consumidor do evento `LancamentoRegistrado`;
- implementar projeção `ConsolidadoDiario`;
- expor consulta geral por data;
- expor consulta por filial;
- adicionar cache de leitura.

## Zona proibida
- não chamar `svc-lancamentos` de forma síncrona para consolidar;
- não implementar dashboards complexos;
- não introduzir outbox nesta etapa.

## Testes unitários obrigatórios
- processamento de evento de crédito;
- processamento de evento de débito;
- idempotência do consumidor;
- projeção geral e por filial;
- invalidação/refresh de cache.

## Preparação para integração/E2E
- documentar tópico/fila e payload esperado;
- garantir endpoint de consulta estável;
- expor health e métricas básicas.

## DoD
- serviço processa eventos localmente;
- endpoints de consulta respondem corretamente;
- cache básico funcionando;
- testes unitários passam.

## Prompt sugerido
Implemente o CRP-003 na branch `crp-003-servico-consolidado`. Crie o `svc-consolidado` para consumir `LancamentoRegistrado`, manter a projeção `ConsolidadoDiario`, responder consultas por data e por filial e usar cache leve de leitura. Escreva testes unitários cobrindo idempotência, crédito, débito e atualização da projeção. Prepare o serviço para integração local sem acoplamento síncrono.

## Execucao atual

### Resumo objetivo
- objetivo: criar o `svc-consolidado` como consumidor assincrono do evento `LancamentoRegistrado`;
- escopo: projecao `ConsolidadoDiario`, consulta geral por data, consulta por filial, listagem por filial, cache leve e metricas basicas;
- zona proibida: sem chamada sincrona ao `svc-lancamentos`, sem dashboards complexos, sem outbox;
- testes obrigatorios: credito, debito, idempotencia, projecao geral/filial e refresh de cache;
- DoD: processamento local de eventos, endpoints corretos de consulta, cache funcionando e testes unitarios passando.

### Evidencias esperadas neste CRP
- servico criado em `services/consolidado`;
- adapter local de consumo em `/api/internal/eventos/lancamentos`;
- endpoints estaveis de consulta e metricas;
- fila/topico previsto documentado como `lancamentos.registrados`.

```

## [21] docs/crp/CRP-004-integracao-local-observabilidade.md

```markdown
# FILE: docs/crp/CRP-004-integracao-local-observabilidade.md
# FULL: c:\Projetos\teste-banco-c4\docs\crp\CRP-004-integracao-local-observabilidade.md
# SIZE: 2798 bytes
# MTIME: 2026-04-09T13:42:14.683103
# NOTE: Concatenated snapshot for review
# CRP-004 — integração local, docker compose e observabilidade mínima

## Branch
`crp-004-integracao-local-observabilidade`

## Objetivo
Subir a solução completa localmente com os dois serviços, broker, persistência e observabilidade mínima.

## Escopo
- criar `docker-compose.yml` na raiz;
- integrar `svc-lancamentos` e `svc-consolidado`;
- configurar broker local;
- configurar bancos locais;
- padronizar variáveis de ambiente;
- adicionar logs estruturados, `correlation_id`, health/readiness e métricas básicas.

## Zona proibida
- não implantar tracing distribuído completo;
- não introduzir infraestrutura específica de cloud;
- não adicionar stack de observabilidade exagerada.

## Testes obrigatórios
- smoke local de subida dos serviços;
- validação de health checks;
- fluxo básico: registrar lançamento e consultar consolidado depois do processamento.

## Preparação para integração/E2E
- expor endpoints e portas estáveis no compose;
- criar script de bootstrap para dados seed;
- preparar ambiente para Playwright via URL única do frontend.

## DoD
- `docker compose up` sobe ambiente funcional;
- fluxo mínimo end-to-end local está demonstrável;
- logs e métricas básicas disponíveis;
- instruções de execução documentadas.

## Prompt sugerido
Implemente o CRP-004 na branch `crp-004-integracao-local-observabilidade`. Monte o ambiente local completo com docker compose, broker, persistência e os dois serviços integrados. Inclua logs estruturados, correlation_id, health/readiness e métricas mínimas. Adicione smoke tests simples e deixe o ambiente pronto para testes integrados e E2E.

## Execucao atual

### Resumo objetivo
- objetivo: subir localmente os dois servicos com broker, persistencia e observabilidade minima;
- escopo: `docker-compose.yml`, Dockerfiles, `Postgres + RabbitMQ`, `health`, `ready`, logs com `correlation_id`, metricas basicas e scripts de bootstrap/smoke;
- zona proibida: sem tracing distribuido completo, sem stack de observabilidade exagerada, sem cloud-specific;
- testes obrigatorios: smoke de subida, health checks e fluxo de registrar lancamento seguido de consulta do consolidado;
- DoD: compose funcional, fluxo local demonstravel, logs/metricas disponiveis e instrucoes documentadas.

### Evidencias implementadas
- compose e containers adicionados na raiz e nos dois servicos;
- adapters reais opcionais de `Postgres` e `RabbitMQ` adicionados sem quebrar os testes unitarios;
- endpoints `/ready` e `/metrics` adicionados nos servicos;
- scripts `scripts/bootstrap_local.py` e `scripts/smoke_local.py` preparados.

### Observacao de validacao
- a execucao de `docker compose up --build` ficou bloqueada no ambiente atual porque o daemon Docker local nao estava acessivel no momento da verificacao.

```

## [22] docs/crp/CRP-005-testes-integrados-contratos.md

```markdown
# FILE: docs/crp/CRP-005-testes-integrados-contratos.md
# FULL: c:\Projetos\teste-banco-c4\docs\crp\CRP-005-testes-integrados-contratos.md
# SIZE: 2641 bytes
# MTIME: 2026-04-09T13:44:20.765916
# NOTE: Concatenated snapshot for review
# CRP-005 — testes integrados e contratos entre serviços

## Branch
`crp-005-testes-integrados-contratos`

## Objetivo
Garantir que os contratos e a integração entre serviços estejam verificáveis de forma automatizada.

## Escopo
- criar suíte de testes integrados;
- validar contrato HTTP do `svc-lancamentos`;
- validar contrato de evento `LancamentoRegistrado`;
- validar consumo pelo `svc-consolidado`;
- testar cenários de falha previsíveis.

## Zona proibida
- não substituir testes unitários por integrados;
- não criar cenários de caos exagerados;
- não introduzir ferramentas pesadas de contract testing sem necessidade.

## Testes integrados obrigatórios
- lançamento válido gera evento consumível;
- queda do consolidado não impede registro do lançamento;
- retomada do consolidado permite atualizar projeção;
- evento duplicado não duplica consolidado;
- consulta por filial reflete apenas escopo correto.

## Preparação para integração/E2E
- publicar payloads de exemplo;
- fixar massa de dados controlada;
- gerar script de reset do ambiente de teste.

## DoD
- suíte integrada executa localmente;
- requisito principal de desacoplamento está demonstrado por teste;
- contratos documentados e verificáveis.

## Prompt sugerido
Implemente o CRP-005 na branch `crp-005-testes-integrados-contratos`. Crie uma suíte de testes integrados que valide o contrato HTTP do `svc-lancamentos`, o evento `LancamentoRegistrado`, o consumo pelo `svc-consolidado` e, principalmente, o desacoplamento de disponibilidade entre os dois serviços. Use massa de dados controlada e mantenha a solução simples.

## Execucao atual

### Resumo objetivo
- objetivo: validar contratos e integracao entre `svc-lancamentos` e `svc-consolidado` de forma automatizada;
- escopo: contrato HTTP do `svc-lancamentos`, payload consumivel pelo `svc-consolidado`, retomada do consolidado e idempotencia;
- zona proibida: sem substituir unitarios por integrados, sem chaos engineering exagerado, sem ferramenta pesada de contract testing;
- testes obrigatorios: lancamento gera payload consumivel, queda do consolidado nao bloqueia lancamento, retomada permite atualizar projecao, evento duplicado nao duplica consolidado e consulta por filial reflete o escopo;
- DoD: suite integrada roda localmente e demonstra o desacoplamento principal.

### Evidencias implementadas
- suite integrada em `tests/integration/test_services.py`;
- testes entre processos locais dos dois servicos usando `uvicorn` em subprocessos;
- massa de dados controlada e derivacao do payload `LancamentoRegistrado` a partir da resposta do `svc-lancamentos`.

```

## [23] docs/crp/CRP-006-e2e-playwright.md

```markdown
# FILE: docs/crp/CRP-006-e2e-playwright.md
# FULL: c:\Projetos\teste-banco-c4\docs\crp\CRP-006-e2e-playwright.md
# SIZE: 1462 bytes
# MTIME: 2026-04-09T11:47:49.956932
# NOTE: Concatenated snapshot for review
# CRP-006 — smoke E2E com Playwright/Chromium

## Branch
`crp-006-e2e-playwright-smoke`

## Objetivo
Preparar e automatizar um fluxo E2E mínimo para demonstrar a aplicação funcionando de ponta a ponta.

## Escopo
- criar estrutura `e2e/`;
- configurar Playwright com Chromium;
- criar fluxo de login;
- criar fluxo de cadastro de tipo de lançamento;
- criar fluxo de registro de lançamento;
- criar fluxo de consulta do consolidado.

## Zona proibida
- não transformar E2E em suíte gigante;
- não cobrir cenários marginais nesta etapa;
- não depender de infraestrutura externa.

## Testes E2E obrigatórios
- login com usuário seed;
- cadastro de tipo;
- registro de um crédito;
- consulta do consolidado refletindo o processamento assíncrono;
- validação visual mínima de mensagens de sucesso/erro.

## Preparação para integração contínua
- permitir execução headless;
- documentar comando único de execução;
- desacoplar dados de ambiente via `.env.test`.

## DoD
- fluxo smoke E2E executa em Chromium local;
- cenários principais do MVP ficam demonstráveis;
- documentação orienta como rodar em pipeline futuro.

## Prompt sugerido
Implemente o CRP-006 na branch `crp-006-e2e-playwright-smoke`. Configure Playwright com Chromium para executar um smoke E2E mínimo: login, cadastro de tipo, registro de lançamento e consulta do consolidado. Mantenha a suíte pequena, confiável e apta a rodar localmente e depois em pipeline.

```

## [24] docs/crp/CRP-007-ui-foundation-shell.md

```markdown
# FILE: docs/crp/CRP-007-ui-foundation-shell.md
# FULL: c:\Projetos\teste-banco-c4\docs\crp\CRP-007-ui-foundation-shell.md
# SIZE: 2459 bytes
# MTIME: 2026-04-09T14:01:42.168677
# NOTE: Concatenated snapshot for review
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

```

## [25] docs/crp/CRP-008-ui-lancamentos-e-catalogo.md

```markdown
# FILE: docs/crp/CRP-008-ui-lancamentos-e-catalogo.md
# FULL: c:\Projetos\teste-banco-c4\docs\crp\CRP-008-ui-lancamentos-e-catalogo.md
# SIZE: 2549 bytes
# MTIME: 2026-04-09T14:04:00.266095
# NOTE: Concatenated snapshot for review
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

```

## [26] docs/crp/CRP-009-ui-dashboard-dono.md

```markdown
# FILE: docs/crp/CRP-009-ui-dashboard-dono.md
# FULL: c:\Projetos\teste-banco-c4\docs\crp\CRP-009-ui-dashboard-dono.md
# SIZE: 2157 bytes
# MTIME: 2026-04-09T14:05:55.589590
# NOTE: Concatenated snapshot for review
# CRP-009 — dashboard do dono do negócio

## Branch
`crp-009-ui-dashboard-dono`

## Objetivo
Implementar a interface mínima que demonstra o valor do serviço de consolidado para o dono do negócio.

## Escopo
- criar página de dashboard;
- exibir cards de créditos, débitos e saldo do dia;
- exibir tabela por filial;
- permitir drilldown simples da filial selecionada;
- incluir refresh manual.

## Zona proibida
- não criar BI completo;
- não introduzir gráficos complexos;
- não implementar tempo real nesta etapa;
- não misturar dados operacionais detalhados demais na mesma tela.

## Testes unitários obrigatórios
- render dos cards de totais;
- render da tabela por filial;
- troca de filial no drilldown;
- estado de erro/sem dados;
- ação de refresh.

## Preparação para integração/E2E
- alinhar payloads com `svc-consolidado`;
- garantir estabilidade de seletores para Playwright;
- suportar ambiente com dados seed.

## DoD
- dashboard do dono demonstra saldo diário consolidado;
- drilldown por filial funciona;
- estados vazios e de erro ficam claros;
- testes unitários passam.

## Prompt sugerido
Implemente o CRP-009 na branch `crp-009-ui-dashboard-dono`. Crie a página do dashboard do dono do negócio com cards de totais do dia, tabela por filial, drilldown simples e refresh manual. Consuma o `svc-consolidado` por contratos estáveis e escreva testes unitários focados em renderização, drilldown e estados de erro. Não crie BI avançado nem real-time nesta etapa.

## Execucao atual

### Resumo objetivo
- objetivo: implementar a interface minima de valor para o dono do negocio;
- escopo: cards de totais, tabela por filial, drilldown simples e refresh manual;
- zona proibida: sem BI completo, sem graficos complexos e sem tempo real;
- testes obrigatorios: cards, tabela, drilldown, estados vazios/erro e refresh;
- DoD: dashboard demonstra saldo consolidado, drilldown funciona e testes passam.

### Evidencias implementadas
- tela em `ui/components/dashboard-screen.tsx`;
- agregacao mock reutilizando a massa do MVP em `ui/lib/mock-backend.ts`;
- testes unitarios em `ui/tests/dashboard-screen.test.tsx`.

```

## [27] docs/crp/CRP-010-ui-integracao-e-e2e.md

```markdown
# FILE: docs/crp/CRP-010-ui-integracao-e-e2e.md
# FULL: c:\Projetos\teste-banco-c4\docs\crp\CRP-010-ui-integracao-e-e2e.md
# SIZE: 3124 bytes
# MTIME: 2026-04-09T14:53:41.930021
# NOTE: Concatenated snapshot for review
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

```

## [28] docs/diagrams/fluxo-consulta-dashboard.mmd

```
// FILE: docs/diagrams/fluxo-consulta-dashboard.mmd
// FULL: c:\Projetos\teste-banco-c4\docs\diagrams\fluxo-consulta-dashboard.mmd
// SIZE: 2548 bytes
// MTIME: 2026-04-09T17:28:47.647273
// NOTE: Concatenated snapshot for review
sequenceDiagram
    autonumber
    actor Usuario as "DashboardScreen.refresh()<br/>[Componente: ui]<br/>[Arquivo: ui/components/dashboard-screen.tsx]"
    participant Client as "getDashboardResumo()<br/>[Componente: ui]<br/>[Arquivo: ui/lib/backend.ts]"
    participant ProxyGeral as "Proxy Next /api/consolidado<br/>[Componente: ui]<br/>[Arquivo: ui/app/api/consolidado/route.ts + ui/lib/server-proxy.ts]"
    participant ProxyFilial as "Proxy Next /api/consolidado/filiais<br/>[Componente: ui]<br/>[Arquivo: ui/app/api/consolidado/filiais/route.ts + ui/lib/server-proxy.ts]"
    participant Route as "GET /api/consolidado + /api/consolidado/filiais<br/>[Componente: svc-consolidado]<br/>[Arquivo: services/consolidado/src/app/api/routes/consolidado.py]"
    participant Deps as "ServiceContainer<br/>[Componente: svc-consolidado]<br/>[Arquivo: services/consolidado/src/app/api/dependencies.py]"
    participant UC as "ConsultarConsolidadoUseCase + ListarConsolidadoPorFilialUseCase<br/>[Componente: svc-consolidado]<br/>[Arquivo: services/consolidado/src/app/application/use_cases.py]"
    participant PG as "PostgresConsolidadoRepository<br/>[Componente: postgres-consolidado]<br/>[Arquivo: services/consolidado/src/app/adapters/postgres.py]"
    participant Cache as "Cache in-memory + metricas<br/>[Componente: svc-consolidado]<br/>[Arquivo: services/consolidado/src/app/application/use_cases.py]"

    Usuario->>Client: refresh()
    Client->>ProxyGeral: GET /api/consolidado?business_date=...
    ProxyGeral->>Route: Encaminha consulta geral
    Route->>Deps: get_container()
    Deps-->>Route: ServiceContainer
    Route->>UC: consultar_consolidado.execute(ConsultaConsolidado)
    UC->>Cache: get(chave data:geral)
    alt Cache hit
        Cache-->>UC: ConsolidadoDiario em memoria
    else Cache miss
        UC->>PG: get(business_date, None)
        PG-->>UC: Consolidado geral ou consolidado_vazio()
        UC->>Cache: set(chave, consolidado)
    end
    UC-->>Route: ConsolidadoResponse geral
    Route-->>ProxyGeral: HTTP 200
    ProxyGeral-->>Client: Totais gerais

    Client->>ProxyFilial: GET /api/consolidado/filiais?business_date=...
    ProxyFilial->>Route: Encaminha consulta por filial
    Route->>UC: listar_por_filial.execute(business_date)
    UC->>PG: list_by_date(business_date)
    PG-->>UC: Lista de consolidado por filial
    UC-->>Route: list[ConsolidadoResponse]
    Route-->>ProxyFilial: HTTP 200
    ProxyFilial-->>Client: Linhas e drilldown por filial
    Client-->>Usuario: Atualiza cards, tabela e drilldown

```

## [29] docs/diagrams/fluxo-registro-lancamento.mmd

```
// FILE: docs/diagrams/fluxo-registro-lancamento.mmd
// FULL: c:\Projetos\teste-banco-c4\docs\diagrams\fluxo-registro-lancamento.mmd
// SIZE: 1956 bytes
// MTIME: 2026-04-09T17:31:26.990205
// NOTE: Concatenated snapshot for review
sequenceDiagram
    autonumber
    actor Cliente as "UI / Cliente HTTP<br/>[Componente: ui]<br/>[Arquivo: ui/components/lancamentos-screen.tsx + ui/lib/backend.ts]"
    participant Proxy as "Proxy Next /api/lancamentos<br/>[Componente: ui]<br/>[Arquivo: ui/app/api/lancamentos/route.ts + ui/lib/server-proxy.ts]"
    participant Route as "POST /api/lancamentos<br/>[Componente: svc-lancamentos]<br/>[Arquivo: services/lancamentos/src/app/api/routes/lancamentos.py]"
    participant Deps as "Container + auth JWT<br/>[Componente: svc-lancamentos]<br/>[Arquivo: services/lancamentos/src/app/api/dependencies.py]"
    participant UC as "RegistrarLancamentoUseCase.execute()<br/>[Componente: svc-lancamentos]<br/>[Arquivo: services/lancamentos/src/app/application/use_cases.py]"
    participant PG as "Adapters Postgres<br/>[Componente: postgres-lancamentos]<br/>[Arquivo: services/lancamentos/src/app/adapters/postgres.py]"
    participant MQ as "RabbitMqEventPublisher.publish()<br/>[Componente: rabbitmq]<br/>[Arquivo: services/lancamentos/src/app/adapters/rabbitmq.py]"

    Cliente->>Proxy: POST /api/lancamentos
    Proxy->>Route: Encaminha requisicao autenticada
    Route->>Deps: get_actor_context() + get_container()
    Deps-->>Route: ActorContext + ServiceContainer
    Route->>UC: execute(RegistrarLancamentoCommand, actor)
    UC->>PG: PostgresTipoLancamentoRepository.get_by_id()
    PG-->>UC: Tipo validado / ativo
    UC->>PG: PostgresLancamentoRepository.add()
    UC->>PG: PostgresAuditoriaRepository.add()
    UC->>MQ: publish("LancamentoRegistrado", event)
    alt Publicacao no broker ok
        MQ-->>UC: Evento aceito na fila lancamentos.registrados
    else Falha de publicacao
        MQ-->>UC: Exception capturada e flag event_published false
    end
    UC-->>Route: RegistrarLancamentoResult(lancamento, event_name, event_published)
    Route-->>Proxy: HTTP 201 com payload do lancamento
    Proxy-->>Cliente: Resposta HTTP para UI

```

## [30] docs/diagrams/fluxo-sincronizacao-consolidado.mmd

```
// FILE: docs/diagrams/fluxo-sincronizacao-consolidado.mmd
// FULL: c:\Projetos\teste-banco-c4\docs\diagrams\fluxo-sincronizacao-consolidado.mmd
// SIZE: 2283 bytes
// MTIME: 2026-04-09T17:28:30.060147
// NOTE: Concatenated snapshot for review
sequenceDiagram
    autonumber
    participant Pub as "Publicacao LancamentoRegistrado<br/>[Componente: svc-lancamentos]<br/>[Arquivo: services/lancamentos/src/app/application/use_cases.py + services/lancamentos/src/app/adapters/rabbitmq.py]"
    participant MQ as "Fila lancamentos.registrados<br/>[Componente: rabbitmq]<br/>[Arquivo: docker-compose.yml + services/lancamentos/src/app/adapters/rabbitmq.py]"
    participant Boot as "start_broker_consumer()<br/>[Componente: svc-consolidado]<br/>[Arquivo: services/consolidado/src/app/main.py + services/consolidado/src/app/api/dependencies.py]"
    participant Consumer as "RabbitMqConsumer._consume()<br/>[Componente: svc-consolidado]<br/>[Arquivo: services/consolidado/src/app/adapters/rabbitmq.py]"
    participant UC as "ProcessarLancamentoRegistradoUseCase.execute()<br/>[Componente: svc-consolidado]<br/>[Arquivo: services/consolidado/src/app/application/use_cases.py]"
    participant PG as "Repositorios Postgres<br/>[Componente: postgres-consolidado]<br/>[Arquivo: services/consolidado/src/app/adapters/postgres.py]"
    participant Cache as "Cache in-memory + metricas<br/>[Componente: svc-consolidado]<br/>[Arquivo: services/consolidado/src/app/application/use_cases.py]"

    Pub->>MQ: basic_publish(evento LancamentoRegistrado)
    Boot->>Consumer: Thread daemon inicia consumo
    MQ-->>Consumer: Entrega mensagem da fila
    Consumer->>UC: callback -> execute(LancamentoRegistrado)
    UC->>PG: PostgresProcessedEventRepository.has(event.id)
    alt Evento duplicado
        PG-->>UC: event_id ja processado
        UC->>Cache: increment_duplicate()
        UC-->>Consumer: processed = false
    else Evento novo
        PG-->>UC: event_id ausente
        UC->>PG: PostgresConsolidadoRepository.get(business_date, None)
        UC->>PG: PostgresConsolidadoRepository.get(business_date, filial_id)
        UC->>UC: aplicar_lancamento() em consolidado geral e por filial
        UC->>PG: PostgresConsolidadoRepository.upsert(geral)
        UC->>PG: PostgresConsolidadoRepository.upsert(filial)
        UC->>PG: PostgresProcessedEventRepository.add(event.id)
        UC->>Cache: invalidate_prefix(data) + increment_processed()
        UC-->>Consumer: processed = true
    end
    Consumer-->>MQ: basic_ack(delivery_tag)

```

## [31] docs/diagrams/index.html

```html
// FILE: docs/diagrams/index.html
// FULL: c:\Projetos\teste-banco-c4\docs\diagrams\index.html
// SIZE: 2979 bytes
// MTIME: 2026-04-09T17:41:35.867033
// NOTE: Concatenated snapshot for review
<!doctype html>
<html lang="pt-BR">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Diagramas Mermaid Rastreaveis</title>
    <style>
      :root {
        color-scheme: light;
        font-family: Arial, Helvetica, sans-serif;
      }

      body {
        margin: 0;
        background: #f3f4f6;
        color: #111827;
      }

      main {
        max-width: 1280px;
        margin: 0 auto;
        padding: 32px 24px 64px;
      }

      h1 {
        margin-top: 0;
      }

      .intro {
        margin-bottom: 24px;
        line-height: 1.5;
      }

      .notice {
        padding: 12px 16px;
        background: #eff6ff;
        border: 1px solid #bfdbfe;
        border-radius: 10px;
        margin-bottom: 24px;
      }

      .grid {
        display: grid;
        gap: 24px;
      }

      .diagram-card {
        background: #ffffff;
        border: 1px solid #d1d5db;
        border-radius: 14px;
        padding: 20px;
        box-shadow: 0 1px 2px rgb(0 0 0 / 0.05);
      }

      .diagram-card h2 {
        margin-top: 0;
        margin-bottom: 8px;
      }

      .diagram-meta {
        font-size: 14px;
        color: #4b5563;
        margin-bottom: 16px;
      }

      .diagram-links {
        display: flex;
        gap: 12px;
        flex-wrap: wrap;
        margin-bottom: 16px;
      }

      .diagram-links a {
        color: #1d4ed8;
        text-decoration: none;
      }

      .diagram-links a:hover {
        text-decoration: underline;
      }

      .diagram-host {
        overflow-x: auto;
        padding: 12px;
        border-radius: 10px;
        background: #ffffff;
      }

      .loading,
      .error {
        padding: 16px;
        border-radius: 10px;
      }

      .loading {
        background: #f9fafb;
        color: #374151;
      }

      .error {
        background: #fef2f2;
        border: 1px solid #fecaca;
        color: #991b1b;
        white-space: pre-wrap;
      }

      code {
        background: #f3f4f6;
        padding: 2px 6px;
        border-radius: 6px;
      }
    </style>
  </head>
  <body>
    <main>
      <h1>Diagramas Mermaid Rastreaveis</h1>
      <p class="intro">
        Visualizador local dos diagramas Mermaid do repositorio. Os arquivos
        <code>.mmd</code> continuam como fonte de verdade em
        <code>docs/diagrams/</code> e sao renderizados aqui no browser com a
        biblioteca oficial do Mermaid.
      </p>
      <div class="notice">
        Abra este arquivo por um servidor HTTP local, por exemplo:
        <code>python -m http.server 8080</code>, e então acesse
        <code>/docs/diagrams/index.html</code>. Abrir via <code>file://</code>
        pode bloquear o <code>fetch</code> dos arquivos <code>.mmd</code>.
      </div>
      <section id="diagram-grid" class="grid" aria-live="polite"></section>
    </main>
    <script type="module" src="./viewer.js"></script>
  </body>
</html>

```

## [32] docs/diagrams/mapa-componentes-e-arquivos.mmd

```
// FILE: docs/diagrams/mapa-componentes-e-arquivos.mmd
// FULL: c:\Projetos\teste-banco-c4\docs\diagrams\mapa-componentes-e-arquivos.mmd
// SIZE: 2953 bytes
// MTIME: 2026-04-09T17:29:12.614532
// NOTE: Concatenated snapshot for review
flowchart LR
    UI["UI / rotas protegidas<br/>[Componente: ui]<br/>[Arquivos: ui/components/login-form.tsx<br/>ui/components/lancamentos-screen.tsx<br/>ui/components/dashboard-screen.tsx<br/>ui/lib/backend.ts]"]
    Proxy["Proxy server-side Next<br/>[Componente: ui]<br/>[Arquivos: ui/lib/server-proxy.ts<br/>ui/app/api/auth/login/route.ts<br/>ui/app/api/lancamentos/route.ts<br/>ui/app/api/consolidado/route.ts<br/>ui/app/api/consolidado/filiais/route.ts]"]

    subgraph L["svc-lancamentos"]
        LMain["Bootstrap + middleware + routers<br/>[Componente: svc-lancamentos]<br/>[Arquivo: services/lancamentos/src/app/main.py]"]
        LDeps["Resolucao de dependencias + auth + readiness<br/>[Componente: svc-lancamentos]<br/>[Arquivo: services/lancamentos/src/app/api/dependencies.py]"]
        LRoute["Entradas HTTP de lancamentos<br/>[Componente: svc-lancamentos]<br/>[Arquivo: services/lancamentos/src/app/api/routes/lancamentos.py]"]
        LUC["Casos de uso transacionais<br/>[Componente: svc-lancamentos]<br/>[Arquivo: services/lancamentos/src/app/application/use_cases.py]"]
        LPG["Adapters de persistencia<br/>[Componente: postgres-lancamentos]<br/>[Arquivo: services/lancamentos/src/app/adapters/postgres.py]"]
        LMQ["Adapter de mensageria<br/>[Componente: rabbitmq]<br/>[Arquivo: services/lancamentos/src/app/adapters/rabbitmq.py]"]
    end

    MQ["Broker / fila lancamentos.registrados<br/>[Componente: rabbitmq]<br/>[Arquivo: docker-compose.yml]"]

    subgraph C["svc-consolidado"]
        CMain["Bootstrap + consumer + router<br/>[Componente: svc-consolidado]<br/>[Arquivo: services/consolidado/src/app/main.py]"]
        CDeps["Container + start_broker_consumer()<br/>[Componente: svc-consolidado]<br/>[Arquivo: services/consolidado/src/app/api/dependencies.py]"]
        CRoute["Entradas HTTP e endpoint interno de eventos<br/>[Componente: svc-consolidado]<br/>[Arquivo: services/consolidado/src/app/api/routes/consolidado.py]"]
        CUC["Processamento idempotente + consulta + cache<br/>[Componente: svc-consolidado]<br/>[Arquivo: services/consolidado/src/app/application/use_cases.py]"]
        CPG["Adapters de leitura/persistencia<br/>[Componente: postgres-consolidado]<br/>[Arquivo: services/consolidado/src/app/adapters/postgres.py]"]
        CMQ["Consumer RabbitMQ<br/>[Componente: rabbitmq]<br/>[Arquivo: services/consolidado/src/app/adapters/rabbitmq.py]"]
    end

    DCL["postgres-lancamentos<br/>[Componente: postgres-lancamentos]<br/>[Arquivo de referencia: docker-compose.yml]"]
    DCC["postgres-consolidado<br/>[Componente: postgres-consolidado]<br/>[Arquivo de referencia: docker-compose.yml]"]

    UI --> Proxy
    Proxy --> LRoute
    LMain --> LDeps
    LDeps --> LRoute
    LRoute --> LUC
    LUC --> LPG
    LUC --> LMQ
    LPG --> DCL
    LMQ --> MQ
    MQ --> CMQ
    CMain --> CDeps
    CDeps --> CMQ
    CRoute --> CUC
    CMQ --> CUC
    CUC --> CPG
    CPG --> DCC
    Proxy --> CRoute

```

## [33] docs/diagrams/rendered-industrial/debug/fluxo_consulta_dashboard.mmd

```
// FILE: docs/diagrams/rendered-industrial/debug/fluxo_consulta_dashboard.mmd
// FULL: c:\Projetos\teste-banco-c4\docs\diagrams\rendered-industrial\debug\fluxo_consulta_dashboard.mmd
// SIZE: 2548 bytes
// MTIME: 2026-04-09T19:28:37.524560
// NOTE: Concatenated snapshot for review
sequenceDiagram
    autonumber
    actor Usuario as "DashboardScreen.refresh()<br/>[Componente: ui]<br/>[Arquivo: ui/components/dashboard-screen.tsx]"
    participant Client as "getDashboardResumo()<br/>[Componente: ui]<br/>[Arquivo: ui/lib/backend.ts]"
    participant ProxyGeral as "Proxy Next /api/consolidado<br/>[Componente: ui]<br/>[Arquivo: ui/app/api/consolidado/route.ts + ui/lib/server-proxy.ts]"
    participant ProxyFilial as "Proxy Next /api/consolidado/filiais<br/>[Componente: ui]<br/>[Arquivo: ui/app/api/consolidado/filiais/route.ts + ui/lib/server-proxy.ts]"
    participant Route as "GET /api/consolidado + /api/consolidado/filiais<br/>[Componente: svc-consolidado]<br/>[Arquivo: services/consolidado/src/app/api/routes/consolidado.py]"
    participant Deps as "ServiceContainer<br/>[Componente: svc-consolidado]<br/>[Arquivo: services/consolidado/src/app/api/dependencies.py]"
    participant UC as "ConsultarConsolidadoUseCase + ListarConsolidadoPorFilialUseCase<br/>[Componente: svc-consolidado]<br/>[Arquivo: services/consolidado/src/app/application/use_cases.py]"
    participant PG as "PostgresConsolidadoRepository<br/>[Componente: postgres-consolidado]<br/>[Arquivo: services/consolidado/src/app/adapters/postgres.py]"
    participant Cache as "Cache in-memory + metricas<br/>[Componente: svc-consolidado]<br/>[Arquivo: services/consolidado/src/app/application/use_cases.py]"

    Usuario->>Client: refresh()
    Client->>ProxyGeral: GET /api/consolidado?business_date=...
    ProxyGeral->>Route: Encaminha consulta geral
    Route->>Deps: get_container()
    Deps-->>Route: ServiceContainer
    Route->>UC: consultar_consolidado.execute(ConsultaConsolidado)
    UC->>Cache: get(chave data:geral)
    alt Cache hit
        Cache-->>UC: ConsolidadoDiario em memoria
    else Cache miss
        UC->>PG: get(business_date, None)
        PG-->>UC: Consolidado geral ou consolidado_vazio()
        UC->>Cache: set(chave, consolidado)
    end
    UC-->>Route: ConsolidadoResponse geral
    Route-->>ProxyGeral: HTTP 200
    ProxyGeral-->>Client: Totais gerais

    Client->>ProxyFilial: GET /api/consolidado/filiais?business_date=...
    ProxyFilial->>Route: Encaminha consulta por filial
    Route->>UC: listar_por_filial.execute(business_date)
    UC->>PG: list_by_date(business_date)
    PG-->>UC: Lista de consolidado por filial
    UC-->>Route: list[ConsolidadoResponse]
    Route-->>ProxyFilial: HTTP 200
    ProxyFilial-->>Client: Linhas e drilldown por filial
    Client-->>Usuario: Atualiza cards, tabela e drilldown

```

## [34] docs/diagrams/rendered-industrial/debug/fluxo_registro_lancamento.mmd

```
// FILE: docs/diagrams/rendered-industrial/debug/fluxo_registro_lancamento.mmd
// FULL: c:\Projetos\teste-banco-c4\docs\diagrams\rendered-industrial\debug\fluxo_registro_lancamento.mmd
// SIZE: 1956 bytes
// MTIME: 2026-04-09T19:28:44.843889
// NOTE: Concatenated snapshot for review
sequenceDiagram
    autonumber
    actor Cliente as "UI / Cliente HTTP<br/>[Componente: ui]<br/>[Arquivo: ui/components/lancamentos-screen.tsx + ui/lib/backend.ts]"
    participant Proxy as "Proxy Next /api/lancamentos<br/>[Componente: ui]<br/>[Arquivo: ui/app/api/lancamentos/route.ts + ui/lib/server-proxy.ts]"
    participant Route as "POST /api/lancamentos<br/>[Componente: svc-lancamentos]<br/>[Arquivo: services/lancamentos/src/app/api/routes/lancamentos.py]"
    participant Deps as "Container + auth JWT<br/>[Componente: svc-lancamentos]<br/>[Arquivo: services/lancamentos/src/app/api/dependencies.py]"
    participant UC as "RegistrarLancamentoUseCase.execute()<br/>[Componente: svc-lancamentos]<br/>[Arquivo: services/lancamentos/src/app/application/use_cases.py]"
    participant PG as "Adapters Postgres<br/>[Componente: postgres-lancamentos]<br/>[Arquivo: services/lancamentos/src/app/adapters/postgres.py]"
    participant MQ as "RabbitMqEventPublisher.publish()<br/>[Componente: rabbitmq]<br/>[Arquivo: services/lancamentos/src/app/adapters/rabbitmq.py]"

    Cliente->>Proxy: POST /api/lancamentos
    Proxy->>Route: Encaminha requisicao autenticada
    Route->>Deps: get_actor_context() + get_container()
    Deps-->>Route: ActorContext + ServiceContainer
    Route->>UC: execute(RegistrarLancamentoCommand, actor)
    UC->>PG: PostgresTipoLancamentoRepository.get_by_id()
    PG-->>UC: Tipo validado / ativo
    UC->>PG: PostgresLancamentoRepository.add()
    UC->>PG: PostgresAuditoriaRepository.add()
    UC->>MQ: publish("LancamentoRegistrado", event)
    alt Publicacao no broker ok
        MQ-->>UC: Evento aceito na fila lancamentos.registrados
    else Falha de publicacao
        MQ-->>UC: Exception capturada e flag event_published false
    end
    UC-->>Route: RegistrarLancamentoResult(lancamento, event_name, event_published)
    Route-->>Proxy: HTTP 201 com payload do lancamento
    Proxy-->>Cliente: Resposta HTTP para UI

```

## [35] docs/diagrams/rendered-industrial/debug/fluxo_sincronizacao_consolidado.mmd

```
// FILE: docs/diagrams/rendered-industrial/debug/fluxo_sincronizacao_consolidado.mmd
// FULL: c:\Projetos\teste-banco-c4\docs\diagrams\rendered-industrial\debug\fluxo_sincronizacao_consolidado.mmd
// SIZE: 2283 bytes
// MTIME: 2026-04-09T19:28:50.976463
// NOTE: Concatenated snapshot for review
sequenceDiagram
    autonumber
    participant Pub as "Publicacao LancamentoRegistrado<br/>[Componente: svc-lancamentos]<br/>[Arquivo: services/lancamentos/src/app/application/use_cases.py + services/lancamentos/src/app/adapters/rabbitmq.py]"
    participant MQ as "Fila lancamentos.registrados<br/>[Componente: rabbitmq]<br/>[Arquivo: docker-compose.yml + services/lancamentos/src/app/adapters/rabbitmq.py]"
    participant Boot as "start_broker_consumer()<br/>[Componente: svc-consolidado]<br/>[Arquivo: services/consolidado/src/app/main.py + services/consolidado/src/app/api/dependencies.py]"
    participant Consumer as "RabbitMqConsumer._consume()<br/>[Componente: svc-consolidado]<br/>[Arquivo: services/consolidado/src/app/adapters/rabbitmq.py]"
    participant UC as "ProcessarLancamentoRegistradoUseCase.execute()<br/>[Componente: svc-consolidado]<br/>[Arquivo: services/consolidado/src/app/application/use_cases.py]"
    participant PG as "Repositorios Postgres<br/>[Componente: postgres-consolidado]<br/>[Arquivo: services/consolidado/src/app/adapters/postgres.py]"
    participant Cache as "Cache in-memory + metricas<br/>[Componente: svc-consolidado]<br/>[Arquivo: services/consolidado/src/app/application/use_cases.py]"

    Pub->>MQ: basic_publish(evento LancamentoRegistrado)
    Boot->>Consumer: Thread daemon inicia consumo
    MQ-->>Consumer: Entrega mensagem da fila
    Consumer->>UC: callback -> execute(LancamentoRegistrado)
    UC->>PG: PostgresProcessedEventRepository.has(event.id)
    alt Evento duplicado
        PG-->>UC: event_id ja processado
        UC->>Cache: increment_duplicate()
        UC-->>Consumer: processed = false
    else Evento novo
        PG-->>UC: event_id ausente
        UC->>PG: PostgresConsolidadoRepository.get(business_date, None)
        UC->>PG: PostgresConsolidadoRepository.get(business_date, filial_id)
        UC->>UC: aplicar_lancamento() em consolidado geral e por filial
        UC->>PG: PostgresConsolidadoRepository.upsert(geral)
        UC->>PG: PostgresConsolidadoRepository.upsert(filial)
        UC->>PG: PostgresProcessedEventRepository.add(event.id)
        UC->>Cache: invalidate_prefix(data) + increment_processed()
        UC-->>Consumer: processed = true
    end
    Consumer-->>MQ: basic_ack(delivery_tag)

```

## [36] docs/diagrams/rendered-industrial/debug/mapa_componentes_e_arquivos.mmd

```
// FILE: docs/diagrams/rendered-industrial/debug/mapa_componentes_e_arquivos.mmd
// FULL: c:\Projetos\teste-banco-c4\docs\diagrams\rendered-industrial\debug\mapa_componentes_e_arquivos.mmd
// SIZE: 3025 bytes
// MTIME: 2026-04-09T19:28:57.413657
// NOTE: Concatenated snapshot for review
flowchart LR
    UI["UI / rotas protegidas<br/>[Componente: ui]<br/>[Arquivos: ui/components<br/>login-form.tsx<br/>ui/components<br/>lancamentos-screen.tsx<br/>ui/components/dashboard-screen.tsx<br/>ui/lib/backend.ts]"]
    Proxy["Proxy server-side Next<br/>[Componente: ui]<br/>[Arquivos: ui/lib/server-proxy.ts<br/>ui/app/api/auth/login/route.ts<br/>ui/app/api/lancamentos/route.ts<br/>ui/app/api/consolidado/route.ts<br/>ui/app/api/consolidado/filiais<br/>route.ts]"]

    subgraph L["svc-lancamentos"]
        LMain["Bootstrap + middleware + routers<br/>[Componente: svc-lancamentos]<br/>[Arquivo: services/lancamentos/src<br/>app/main.py]"]
        LDeps["Resolucao de dependencias + auth + readiness<br/>[Componente: svc-lancamentos]<br/>[Arquivo: services/lancamentos/src<br/>app/api/dependencies.py]"]
        LRoute["Entradas HTTP de lancamentos<br/>[Componente: svc-lancamentos]<br/>[Arquivo: services/lancamentos/src<br/>app/api/routes/lancamentos.py]"]
        LUC["Casos de uso transacionais<br/>[Componente: svc-lancamentos]<br/>[Arquivo: services/lancamentos/src<br/>app/application/use_cases.py]"]
        LPG["Adapters de persistencia<br/>[Componente: postgres-lancamentos]<br/>[Arquivo: services/lancamentos/src<br/>app/adapters/postgres.py]"]
        LMQ["Adapter de mensageria<br/>[Componente: rabbitmq]<br/>[Arquivo: services/lancamentos/src<br/>app/adapters/rabbitmq.py]"]
    end

    MQ["Broker <br/> fila lancamentos.registrados<br/>[Componente: rabbitmq]<br/>[Arquivo: docker-compose.yml]"]

    subgraph C["svc-consolidado"]
        CMain["Bootstrap + consumer + router<br/>[Componente: svc-consolidado]<br/>[Arquivo: services/consolidado/src<br/>app/main.py]"]
        CDeps["Container + start_broker_consumer()<br/>[Componente: svc-consolidado]<br/>[Arquivo: services/consolidado/src<br/>app/api/dependencies.py]"]
        CRoute["Entradas HTTP e endpoint interno de eventos<br/>[Componente: svc-consolidado]<br/>[Arquivo: services/consolidado/src<br/>app/api/routes/consolidado.py]"]
        CUC["Processamento idempotente + consulta + cache<br/>[Componente: svc-consolidado]<br/>[Arquivo: services/consolidado/src<br/>app/application/use_cases.py]"]
        CPG["Adapters de leitura/persistencia<br/>[Componente: postgres-consolidado]<br/>[Arquivo: services/consolidado/src<br/>app/adapters/postgres.py]"]
        CMQ["Consumer RabbitMQ<br/>[Componente: rabbitmq]<br/>[Arquivo: services/consolidado/src<br/>app/adapters/rabbitmq.py]"]
    end

    DCL["postgres-lancamentos<br/>[Componente: postgres-lancamentos]<br/>[Arquivo de referencia:<br/>docker-compose.yml]"]
    DCC["postgres-consolidado<br/>[Componente: postgres-consolidado]<br/>[Arquivo de referencia:<br/>docker-compose.yml]"]

    UI --> Proxy
    Proxy --> LRoute
    LMain --> LDeps
    LDeps --> LRoute
    LRoute --> LUC
    LUC --> LPG
    LUC --> LMQ
    LPG --> DCL
    LMQ --> MQ
    MQ --> CMQ
    CMain --> CDeps
    CDeps --> CMQ
    CRoute --> CUC
    CMQ --> CUC
    CUC --> CPG
    CPG --> DCC
    Proxy --> CRoute

```

## [37] docs/diagrams/rendered-industrial/index.md

```markdown
# FILE: docs/diagrams/rendered-industrial/index.md
# FULL: c:\Projetos\teste-banco-c4\docs\diagrams\rendered-industrial\index.md
# SIZE: 1088 bytes
# MTIME: 2026-04-09T19:29:03.498477
# NOTE: Concatenated snapshot for review
# Galeria de Mermaid — Vibecoding Industrial

Fonte: `c:\Projetos\teste-banco-c4\docs\diagrams\fluxo-consulta-dashboard.mmd | c:\Projetos\teste-banco-c4\docs\diagrams\fluxo-registro-lancamento.mmd | c:\Projetos\teste-banco-c4\docs\diagrams\fluxo-sincronizacao-consolidado.mmd | c:\Projetos\teste-banco-c4\docs\diagrams\mapa-componentes-e-arquivos.mmd`

Total: **4**

| ID | Tipo | Capítulo | Status | Preview |
|---|---|---|---|---|
| `fluxo_consulta_dashboard` | `sequenceDiagram` |  | **ok** | <img src="png/fluxo_consulta_dashboard.png" width="520" /> |
| `fluxo_registro_lancamento` | `sequenceDiagram` |  | **ok** | <img src="png/fluxo_registro_lancamento.png" width="520" /> |
| `fluxo_sincronizacao_consolidado` | `sequenceDiagram` |  | **ok** | <img src="png/fluxo_sincronizacao_consolidado.png" width="520" /> |
| `mapa_componentes_e_arquivos` | `flowchart` |  | **ok** | <img src="png/mapa_componentes_e_arquivos.png" width="520" /> |

## Notas
- Para atualizar o visual, ajuste `src/render/brandTheme.css` (tema base) e `src/postprocess/postprocessSvg.ts` (frame/textura).


```

## [38] docs/diagrams/rendered-industrial/manifest.json

```json
// FILE: docs/diagrams/rendered-industrial/manifest.json
// FULL: c:\Projetos\teste-banco-c4\docs\diagrams\rendered-industrial\manifest.json
// SIZE: 2406 bytes
// MTIME: 2026-04-09T19:29:03.496956
// NOTE: Concatenated snapshot for review
{
  "generatedAt": "2026-04-09T22:29:03.493Z",
  "inputFile": "c:\\Projetos\\teste-banco-c4\\docs\\diagrams\\fluxo-consulta-dashboard.mmd | c:\\Projetos\\teste-banco-c4\\docs\\diagrams\\fluxo-registro-lancamento.mmd | c:\\Projetos\\teste-banco-c4\\docs\\diagrams\\fluxo-sincronizacao-consolidado.mmd | c:\\Projetos\\teste-banco-c4\\docs\\diagrams\\mapa-componentes-e-arquivos.mmd",
  "outDir": "c:\\Projetos\\teste-banco-c4\\docs\\diagrams\\rendered-industrial",
  "totals": {
    "diagrams": 4,
    "ok": 4,
    "error": 0
  },
  "results": [
    {
      "id": "fluxo_consulta_dashboard",
      "ordinal": 1,
      "type": "sequenceDiagram",
      "sourceHash": "f62dabcfb7d86c31472dcd286caa21860c6695997b9b6a2fdaf60f470950b8da",
      "status": "ok",
      "warnings": [],
      "outputSvg": "svg\\fluxo_consulta_dashboard.svg",
      "outputPng": "png\\fluxo_consulta_dashboard.png",
      "renderMs": 3369,
      "dimensions": {
        "width": 2200,
        "scale": 2
      }
    },
    {
      "id": "fluxo_registro_lancamento",
      "ordinal": 2,
      "type": "sequenceDiagram",
      "sourceHash": "56968864b091a502678dca975a65eb8516cd8261f8d4312d1c9493f1dbd2a733",
      "status": "ok",
      "warnings": [],
      "outputSvg": "svg\\fluxo_registro_lancamento.svg",
      "outputPng": "png\\fluxo_registro_lancamento.png",
      "renderMs": 3674,
      "dimensions": {
        "width": 2200,
        "scale": 2
      }
    },
    {
      "id": "fluxo_sincronizacao_consolidado",
      "ordinal": 3,
      "type": "sequenceDiagram",
      "sourceHash": "419c0765e887d0128fa0cf83415f0258217ab4c6dee22dccc6cbc46da852a261",
      "status": "ok",
      "warnings": [],
      "outputSvg": "svg\\fluxo_sincronizacao_consolidado.svg",
      "outputPng": "png\\fluxo_sincronizacao_consolidado.png",
      "renderMs": 3031,
      "dimensions": {
        "width": 2200,
        "scale": 2
      }
    },
    {
      "id": "mapa_componentes_e_arquivos",
      "ordinal": 4,
      "type": "flowchart",
      "sourceHash": "a178902cb73e1b145c4303753b870bf58f3edf4132a9944abc4e0c7afac8cc75",
      "status": "ok",
      "warnings": [
        "flowchart node label wrapped"
      ],
      "outputSvg": "svg\\mapa_componentes_e_arquivos.svg",
      "outputPng": "png\\mapa_componentes_e_arquivos.png",
      "renderMs": 2970,
      "dimensions": {
        "width": 1920,
        "scale": 2
      }
    }
  ]
}

```

## [39] docs/diagrams/viewer.js

```js
// FILE: docs/diagrams/viewer.js
// FULL: c:\Projetos\teste-banco-c4\docs\diagrams\viewer.js
// SIZE: 2926 bytes
// MTIME: 2026-04-09T17:40:54.686038
// NOTE: Concatenated snapshot for review
import mermaid from "https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs";

const diagrams = [
  {
    id: "fluxo-registro-lancamento",
    title: "Fluxo de registro de lancamento",
    description:
      "Registro transacional, auditoria e publicacao do evento LancamentoRegistrado.",
    mmd: "./fluxo-registro-lancamento.mmd",
    svg: "./rendered/fluxo-registro-lancamento.svg",
  },
  {
    id: "fluxo-sincronizacao-consolidado",
    title: "Fluxo de sincronizacao com consolidado",
    description:
      "Publicacao no broker, consumo, idempotencia, persistencia e invalidacao de cache.",
    mmd: "./fluxo-sincronizacao-consolidado.mmd",
    svg: "./rendered/fluxo-sincronizacao-consolidado.svg",
  },
  {
    id: "fluxo-consulta-dashboard",
    title: "Fluxo de consulta do dashboard",
    description:
      "Consulta do frontend via proxy Next ate o svc-consolidado e seu cache/repositorio.",
    mmd: "./fluxo-consulta-dashboard.mmd",
    svg: "./rendered/fluxo-consulta-dashboard.svg",
  },
  {
    id: "mapa-componentes-e-arquivos",
    title: "Mapa de componentes e arquivos",
    description:
      "Relacao estrutural entre UI, servicos, broker, bancos e arquivos principais.",
    mmd: "./mapa-componentes-e-arquivos.mmd",
    svg: "./rendered/mapa-componentes-e-arquivos.svg",
  },
];

mermaid.initialize({
  startOnLoad: false,
  securityLevel: "loose",
  theme: "default",
});

function createCard(diagram) {
  const section = document.createElement("section");
  section.className = "diagram-card";
  section.innerHTML = `
    <h2>${diagram.title}</h2>
    <p class="diagram-meta">${diagram.description}</p>
    <div class="diagram-links">
      <a href="${diagram.mmd}" target="_blank" rel="noreferrer">Abrir fonte .mmd</a>
      <a href="${diagram.svg}" target="_blank" rel="noreferrer">Abrir SVG renderizado</a>
    </div>
    <div class="diagram-host">
      <div class="loading">Renderizando diagrama...</div>
    </div>
  `;
  return section;
}

async function renderDiagram(diagram, host) {
  const response = await fetch(diagram.mmd, { cache: "no-store" });
  if (!response.ok) {
    throw new Error(`Falha ao carregar ${diagram.mmd}: HTTP ${response.status}`);
  }

  const definition = await response.text();
  const { svg } = await mermaid.render(`mermaid-${diagram.id}`, definition);
  host.innerHTML = svg;
}

async function main() {
  const grid = document.getElementById("diagram-grid");

  for (const diagram of diagrams) {
    const card = createCard(diagram);
    grid.appendChild(card);
    const host = card.querySelector(".diagram-host");

    try {
      await renderDiagram(diagram, host);
    } catch (error) {
      const message =
        error instanceof Error ? error.message : "Falha desconhecida ao renderizar o diagrama.";
      host.innerHTML = `<div class="error">Nao foi possivel renderizar ${diagram.title}.\n\n${message}</div>`;
    }
  }
}

void main();

```

## [40] docker-compose.yml

```yaml
# FILE: docker-compose.yml
# FULL: c:\Projetos\teste-banco-c4\docker-compose.yml
# SIZE: 2845 bytes
# MTIME: 2026-04-09T16:48:12.010381
# NOTE: Concatenated snapshot for review
# SECURITY: Content redacted due to secret patterns: SECRET, PASSWORD
services:
  postgres-lancamentos:
    image: postgres:16-alpine
    environment:
      POSTGRES_DB: lancamentos
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: REDACTED:PASSWORD
    ports:
      - "5432:5432"
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U postgres -d lancamentos"]
      interval: 5s
      timeout: 5s
      retries: 10

  postgres-consolidado:
    image: postgres:16-alpine
    environment:
      POSTGRES_DB: consolidado
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: REDACTED:PASSWORD
    ports:
      - "5433:5432"
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U postgres -d consolidado"]
      interval: 5s
      timeout: 5s
      retries: 10

  rabbitmq:
    image: rabbitmq:3.13-management
    ports:
      - "5672:5672"
      - "15672:15672"
    healthcheck:
      test: ["CMD", "rabbitmq-diagnostics", "-q", "ping"]
      interval: 5s
      timeout: 5s
      retries: 10

  svc-lancamentos:
    build:
      context: ./services/lancamentos
    environment:
      APP_STORAGE_MODE: postgres
      APP_BROKER_MODE: rabbitmq
      APP_DB_DSN: postgresql://postgres:postgres@postgres-lancamentos:5432/lancamentos
      APP_BROKER_URL: amqp://guest:guest@rabbitmq:5672/%2F
      APP_BROKER_QUEUE: lancamentos.registrados
      APP_JWT_SECRET: REDACTED:SECRET
    ports:
      - "8000:8000"
    depends_on:
      postgres-lancamentos:
        condition: service_healthy
      rabbitmq:
        condition: service_healthy
    healthcheck:
      test:
        [
          "CMD",
          "python",
          "-c",
          "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/ready')",
        ]
      interval: 10s
      timeout: 5s
      retries: 10

  svc-consolidado:
    build:
      context: ./services/consolidado
    environment:
      APP_STORAGE_MODE: postgres
      APP_BROKER_MODE: rabbitmq
      APP_DB_DSN: postgresql://postgres:postgres@postgres-consolidado:5432/consolidado
      APP_BROKER_URL: amqp://guest:guest@rabbitmq:5672/%2F
      APP_BROKER_QUEUE: lancamentos.registrados
    ports:
      - "8001:8001"
    depends_on:
      postgres-consolidado:
        condition: service_healthy
      rabbitmq:
        condition: service_healthy
    healthcheck:
      test:
        [
          "CMD",
          "python",
          "-c",
          "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8001/ready')",
        ]
      interval: 10s
      timeout: 5s
      retries: 10

  ui:
    build:
      context: ./ui
    environment:
      NEXT_PUBLIC_LANCAMENTOS_API_URL: http://svc-lancamentos:8000
      NEXT_PUBLIC_CONSOLIDADO_API_URL: http://svc-consolidado:8001
    ports:
      - "3102:3000"
    depends_on:
      svc-lancamentos:
        condition: service_healthy
      svc-consolidado:
        condition: service_healthy

```

## [41] e2e/package.json

```json
// FILE: e2e/package.json
// FULL: c:\Projetos\teste-banco-c4\e2e\package.json
// SIZE: 363 bytes
// MTIME: 2026-04-09T14:22:20.933869
// NOTE: Concatenated snapshot for review
{
  "name": "teste-banco-c4-e2e",
  "private": true,
  "version": "0.1.0",
  "scripts": {
    "test": "playwright test",
    "test:headed": "playwright test --headed",
    "test:smoke": "playwright test tests/smoke-backend.spec.ts",
    "test:ui-smoke": "playwright test tests/smoke-ui.spec.ts"
  },
  "devDependencies": {
    "@playwright/test": "^1.54.1"
  }
}

```

## [42] services/consolidado/pyproject.toml

```toml
# FILE: services/consolidado/pyproject.toml
# FULL: c:\Projetos\teste-banco-c4\services\consolidado\pyproject.toml
# SIZE: 631 bytes
# MTIME: 2026-04-09T13:35:46.505180
# NOTE: Concatenated snapshot for review
[build-system]
requires = ["setuptools>=68", "wheel"]
build-backend = "setuptools.build_meta"

[project]
name = "svc-consolidado"
version = "0.1.0"
description = "Servico de consolidado do MVP teste-banco-c4"
readme = "README.md"
requires-python = ">=3.11"
dependencies = [
  "fastapi>=0.115.0",
  "uvicorn>=0.30.0",
  "pydantic>=2.8.0",
  "pika>=1.3.2",
  "psycopg[binary]>=3.2.0",
]

[project.optional-dependencies]
dev = [
  "httpx>=0.27.0",
  "pytest>=8.3.0",
]

[tool.setuptools]
package-dir = {"" = "src"}

[tool.setuptools.packages.find]
where = ["src"]

[tool.pytest.ini_options]
pythonpath = ["src"]
testpaths = ["tests"]

```

## [43] services/lancamentos/pyproject.toml

```toml
# FILE: services/lancamentos/pyproject.toml
# FULL: c:\Projetos\teste-banco-c4\services\lancamentos\pyproject.toml
# SIZE: 650 bytes
# MTIME: 2026-04-09T13:35:39.485223
# NOTE: Concatenated snapshot for review
[build-system]
requires = ["setuptools>=68", "wheel"]
build-backend = "setuptools.build_meta"

[project]
name = "svc-lancamentos"
version = "0.1.0"
description = "Servico de lancamentos do MVP teste-banco-c4"
readme = "README.md"
requires-python = ">=3.11"
dependencies = [
  "fastapi>=0.115.0",
  "uvicorn>=0.30.0",
  "pydantic>=2.8.0",
  "PyJWT>=2.10.0",
  "pika>=1.3.2",
  "psycopg[binary]>=3.2.0",
]

[project.optional-dependencies]
dev = [
  "httpx>=0.27.0",
  "pytest>=8.3.0",
]

[tool.setuptools]
package-dir = {"" = "src"}

[tool.setuptools.packages.find]
where = ["src"]

[tool.pytest.ini_options]
pythonpath = ["src"]
testpaths = ["tests"]

```

## [44] ui/next-runtime/package.json

```json
// FILE: ui/next-runtime/package.json
// FULL: c:\Projetos\teste-banco-c4\ui\next-runtime\package.json
// SIZE: 20 bytes
// MTIME: 2026-04-09T16:46:42.821832
// NOTE: Concatenated snapshot for review
{"type": "commonjs"}
```

## [45] ui/next-runtime/types/package.json

```json
// FILE: ui/next-runtime/types/package.json
// FULL: c:\Projetos\teste-banco-c4\ui\next-runtime\types\package.json
// SIZE: 18 bytes
// MTIME: 2026-04-09T16:46:44.735772
// NOTE: Concatenated snapshot for review
{"type": "module"}
```

## [46] ui/package.json

```json
// FILE: ui/package.json
// FULL: c:\Projetos\teste-banco-c4\ui\package.json
// SIZE: 605 bytes
// MTIME: 2026-04-09T13:47:55.530119
// NOTE: Concatenated snapshot for review
{
  "name": "teste-banco-c4-ui",
  "private": true,
  "version": "0.1.0",
  "scripts": {
    "dev": "next dev --port 3000",
    "build": "next build",
    "start": "next start --port 3000",
    "test": "vitest run"
  },
  "dependencies": {
    "next": "^15.3.2",
    "react": "^19.1.0",
    "react-dom": "^19.1.0"
  },
  "devDependencies": {
    "@testing-library/jest-dom": "^6.6.3",
    "@testing-library/react": "^16.3.0",
    "@types/node": "^22.15.29",
    "@types/react": "^19.1.6",
    "@types/react-dom": "^19.1.5",
    "jsdom": "^26.1.0",
    "typescript": "^5.8.3",
    "vitest": "^3.1.4"
  }
}

```

## [47] services/consolidado/src/app/api/__init__.py

```python
# FILE: services/consolidado/src/app/api/__init__.py
# FULL: c:\Projetos\teste-banco-c4\services\consolidado\src\app\api\__init__.py
# SIZE: 1 bytes
# MTIME: 2026-04-09T13:32:29.209219
# NOTE: Concatenated snapshot for review


```

## [48] services/consolidado/src/app/api/dependencies.py

```python
# FILE: services/consolidado/src/app/api/dependencies.py
# FULL: c:\Projetos\teste-banco-c4\services\consolidado\src\app\api\dependencies.py
# SIZE: 3021 bytes
# MTIME: 2026-04-09T13:38:00.623696
# NOTE: Concatenated snapshot for review
from __future__ import annotations

from dataclasses import dataclass
import os
from typing import Any

from app.adapters.in_memory import (
    InMemoryCache,
    InMemoryConsolidadoRepository,
    InMemoryMetrics,
    InMemoryProcessedEventRepository,
)
from app.adapters.postgres import (
    PostgresConsolidadoRepository,
    PostgresProcessedEventRepository,
    init_db,
    ping_db,
)
from app.adapters.rabbitmq import RabbitMqConsumer, ping_broker
from app.application.use_cases import (
    ConsultarConsolidadoUseCase,
    ListarConsolidadoPorFilialUseCase,
    ProcessarLancamentoRegistradoUseCase,
)


@dataclass
class ServiceContainer:
    consolidado_repository: Any
    processed_event_repository: Any
    cache: InMemoryCache
    metrics: InMemoryMetrics
    broker_mode: str
    storage_mode: str

    @property
    def processar_evento(self) -> ProcessarLancamentoRegistradoUseCase:
        return ProcessarLancamentoRegistradoUseCase(
            consolidado_repository=self.consolidado_repository,
            processed_event_repository=self.processed_event_repository,
            cache=self.cache,
            metrics=self.metrics,
        )

    @property
    def consultar_consolidado(self) -> ConsultarConsolidadoUseCase:
        return ConsultarConsolidadoUseCase(
            consolidado_repository=self.consolidado_repository,
            cache=self.cache,
            metrics=self.metrics,
        )

    @property
    def listar_por_filial(self) -> ListarConsolidadoPorFilialUseCase:
        return ListarConsolidadoPorFilialUseCase(
            consolidado_repository=self.consolidado_repository,
        )


def build_container() -> ServiceContainer:
    storage_mode = os.getenv("APP_STORAGE_MODE", "memory")
    if storage_mode == "postgres":
        consolidado_repository = PostgresConsolidadoRepository()
        processed_event_repository = PostgresProcessedEventRepository()
    else:
        consolidado_repository = InMemoryConsolidadoRepository()
        processed_event_repository = InMemoryProcessedEventRepository()

    return ServiceContainer(
        consolidado_repository=consolidado_repository,
        processed_event_repository=processed_event_repository,
        cache=InMemoryCache(),
        metrics=InMemoryMetrics(),
        broker_mode=os.getenv("APP_BROKER_MODE", "memory"),
        storage_mode=storage_mode,
    )


def bootstrap_infra(container: ServiceContainer) -> None:
    if container.storage_mode == "postgres":
        init_db()


def start_broker_consumer(container: ServiceContainer) -> None:
    if container.broker_mode != "rabbitmq":
        return
    consumer = RabbitMqConsumer(container.processar_evento.execute)
    consumer.start()


def readiness_snapshot(container: ServiceContainer) -> dict[str, bool]:
    db_ok = True
    broker_ok = True
    if container.storage_mode == "postgres":
        db_ok = ping_db()
    if container.broker_mode == "rabbitmq":
        broker_ok = ping_broker()
    return {"db": db_ok, "broker": broker_ok}

```

## [49] services/consolidado/src/app/api/routes/__init__.py

```python
# FILE: services/consolidado/src/app/api/routes/__init__.py
# FULL: c:\Projetos\teste-banco-c4\services\consolidado\src\app\api\routes\__init__.py
# SIZE: 1 bytes
# MTIME: 2026-04-09T13:32:31.633051
# NOTE: Concatenated snapshot for review


```

## [50] services/consolidado/src/app/api/routes/consolidado.py

```python
# FILE: services/consolidado/src/app/api/routes/consolidado.py
# FULL: c:\Projetos\teste-banco-c4\services\consolidado\src\app\api\routes\consolidado.py
# SIZE: 3722 bytes
# MTIME: 2026-04-09T13:32:20.283273
# NOTE: Concatenated snapshot for review
from __future__ import annotations

from datetime import date, datetime
from decimal import Decimal

from fastapi import APIRouter, Depends, Request, status
from pydantic import BaseModel, Field

from app.api.dependencies import ServiceContainer
from app.domain.models import LancamentoRegistrado, Natureza
from app.domain.ports import ConsultaConsolidado

router = APIRouter(tags=["consolidado"])


class LancamentoRegistradoRequest(BaseModel):
    id: str
    business_date: date
    tipo_lancamento_id: str
    natureza: Natureza
    valor: Decimal = Field(gt=0)
    descricao: str
    filial_id: str
    usuario_id: str
    status: str
    idempotency_key: str
    correlation_id: str
    created_at: datetime


class ConsolidadoResponse(BaseModel):
    business_date: date
    filial_id: str | None
    total_creditos: Decimal
    total_debitos: Decimal
    saldo: Decimal
    quantidade_lancamentos: int
    updated_at: datetime


class EventoProcessadoResponse(BaseModel):
    processed: bool
    correlation_id: str


def get_container(request: Request) -> ServiceContainer:
    return request.app.state.container


@router.post("/internal/eventos/lancamentos", response_model=EventoProcessadoResponse, status_code=status.HTTP_202_ACCEPTED)
def processar_evento_lancamento(
    payload: LancamentoRegistradoRequest,
    container: ServiceContainer = Depends(get_container),
) -> EventoProcessadoResponse:
    result = container.processar_evento.execute(
        LancamentoRegistrado(
            id=payload.id,
            business_date=payload.business_date,
            tipo_lancamento_id=payload.tipo_lancamento_id,
            natureza=payload.natureza,
            valor=payload.valor,
            descricao=payload.descricao,
            filial_id=payload.filial_id,
            usuario_id=payload.usuario_id,
            status=payload.status,
            idempotency_key=payload.idempotency_key,
            correlation_id=payload.correlation_id,
            created_at=payload.created_at,
        )
    )
    return EventoProcessadoResponse(
        processed=result.processed,
        correlation_id=payload.correlation_id,
    )


@router.get("/consolidado", response_model=ConsolidadoResponse)
def consultar_consolidado_geral(
    business_date: date,
    container: ServiceContainer = Depends(get_container),
) -> ConsolidadoResponse:
    item = container.consultar_consolidado.execute(
        ConsultaConsolidado(business_date=business_date)
    )
    return ConsolidadoResponse(**item.__dict__)


@router.get("/consolidado/filiais/{filial_id}", response_model=ConsolidadoResponse)
def consultar_consolidado_por_filial(
    filial_id: str,
    business_date: date,
    container: ServiceContainer = Depends(get_container),
) -> ConsolidadoResponse:
    item = container.consultar_consolidado.execute(
        ConsultaConsolidado(business_date=business_date, filial_id=filial_id)
    )
    return ConsolidadoResponse(**item.__dict__)


@router.get("/consolidado/filiais", response_model=list[ConsolidadoResponse])
def listar_consolidado_por_filial(
    business_date: date,
    container: ServiceContainer = Depends(get_container),
) -> list[ConsolidadoResponse]:
    items = container.listar_por_filial.execute(business_date=business_date)
    return [ConsolidadoResponse(**item.__dict__) for item in items]


@router.get("/metrics")
def metrics(
    container: ServiceContainer = Depends(get_container),
) -> dict[str, int]:
    snapshot = container.metrics.snapshot()
    return {
        "eventos_processados": snapshot.eventos_processados,
        "eventos_duplicados": snapshot.eventos_duplicados,
        "cache_hits": snapshot.cache_hits,
        "cache_misses": snapshot.cache_misses,
    }

```

## [51] services/consolidado/src/app/api/routes/health.py

```python
# FILE: services/consolidado/src/app/api/routes/health.py
# FULL: c:\Projetos\teste-banco-c4\services\consolidado\src\app\api\routes\health.py
# SIZE: 612 bytes
# MTIME: 2026-04-09T13:38:13.037069
# NOTE: Concatenated snapshot for review
from fastapi import APIRouter, Request, status
from fastapi.responses import JSONResponse

router = APIRouter(tags=["health"])


@router.get("/health")
def healthcheck() -> dict[str, str]:
    return {"status": "ok", "service": "svc-consolidado"}


@router.get("/ready")
def readiness(request: Request) -> JSONResponse:
    snapshot = request.app.state.readiness()
    is_ready = all(snapshot.values())
    return JSONResponse(
        status_code=status.HTTP_200_OK if is_ready else status.HTTP_503_SERVICE_UNAVAILABLE,
        content={"status": "ready" if is_ready else "degraded", "checks": snapshot},
    )

```

## [52] services/consolidado/src/app/main.py

```python
# FILE: services/consolidado/src/app/main.py
# FULL: c:\Projetos\teste-banco-c4\services\consolidado\src\app\main.py
# SIZE: 2059 bytes
# MTIME: 2026-04-09T14:43:17.010260
# NOTE: Concatenated snapshot for review
import json
import logging
from uuid import uuid4

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from starlette.middleware.base import BaseHTTPMiddleware

from app.api.dependencies import (
    bootstrap_infra,
    build_container,
    readiness_snapshot,
    start_broker_consumer,
)
from app.api.routes.consolidado import router as consolidado_router
from app.api.routes.health import router as health_router

logger = logging.getLogger("svc-consolidado")
logging.basicConfig(level=logging.INFO)


class CorrelationIdMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        correlation_id = request.headers.get("x-correlation-id", str(uuid4()))
        request.state.correlation_id = correlation_id
        response = await call_next(request)
        response.headers["X-Correlation-Id"] = correlation_id
        logger.info(
            json.dumps(
                {
                    "service": "svc-consolidado",
                    "path": request.url.path,
                    "method": request.method,
                    "correlation_id": correlation_id,
                    "status_code": response.status_code,
                }
            )
        )
        return response


def create_app() -> FastAPI:
    app = FastAPI(title="svc-consolidado", version="0.1.0")
    app.state.container = build_container()
    bootstrap_infra(app.state.container)
    start_broker_consumer(app.state.container)
    app.state.readiness = lambda: readiness_snapshot(app.state.container)
    app.add_middleware(CorrelationIdMiddleware)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=[
            "http://localhost:3000",
            "http://127.0.0.1:3000",
            "http://localhost:3300",
            "http://127.0.0.1:3300",
        ],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    app.include_router(health_router)
    app.include_router(consolidado_router, prefix="/api")
    return app


app = create_app()

```

## [53] services/lancamentos/src/app/api/__init__.py

```python
# FILE: services/lancamentos/src/app/api/__init__.py
# FULL: c:\Projetos\teste-banco-c4\services\lancamentos\src\app\api\__init__.py
# SIZE: 1 bytes
# MTIME: 2026-04-09T12:11:18.468122
# NOTE: Concatenated snapshot for review


```

## [54] services/lancamentos/src/app/api/dependencies.py

```python
# FILE: services/lancamentos/src/app/api/dependencies.py
# FULL: c:\Projetos\teste-banco-c4\services\lancamentos\src\app\api\dependencies.py
# SIZE: 5741 bytes
# MTIME: 2026-04-09T13:36:44.150491
# NOTE: Concatenated snapshot for review
from __future__ import annotations

from dataclasses import dataclass
import os
from typing import Any

import jwt
from fastapi import Depends, HTTPException, Request, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from app.adapters.in_memory import (
    InMemoryAuditoriaRepository,
    InMemoryEventPublisher,
    InMemoryLancamentoRepository,
    InMemoryTipoLancamentoRepository,
    InMemoryUsuarioRepository,
)
from app.adapters.jwt_auth import JwtTokenService
from app.adapters.postgres import (
    PostgresAuditoriaRepository,
    PostgresLancamentoRepository,
    PostgresTipoLancamentoRepository,
    init_db,
    ping_db,
)
from app.adapters.rabbitmq import RabbitMqEventPublisher, ping_broker
from app.application.use_cases import (
    AutenticarUsuarioUseCase,
    CriarTipoLancamentoUseCase,
    ListarLancamentosUseCase,
    ListarTiposLancamentoUseCase,
    RegistrarLancamentoUseCase,
    AtualizarTipoLancamentoUseCase,
)
from app.domain.models import Perfil, Usuario
from app.domain.ports import ActorContext


@dataclass
class ServiceContainer:
    tipo_repository: Any
    lancamento_repository: Any
    auditoria_repository: Any
    publisher: Any
    usuario_repository: InMemoryUsuarioRepository
    token_service: JwtTokenService
    storage_mode: str
    broker_mode: str

    @property
    def registrar_lancamento(self) -> RegistrarLancamentoUseCase:
        return RegistrarLancamentoUseCase(
            tipo_repository=self.tipo_repository,
            lancamento_repository=self.lancamento_repository,
            auditoria_repository=self.auditoria_repository,
            publisher=self.publisher,
        )

    @property
    def autenticar_usuario(self) -> AutenticarUsuarioUseCase:
        return AutenticarUsuarioUseCase(
            usuario_repository=self.usuario_repository,
            token_service=self.token_service,
        )

    @property
    def listar_tipos(self) -> ListarTiposLancamentoUseCase:
        return ListarTiposLancamentoUseCase(tipo_repository=self.tipo_repository)

    @property
    def criar_tipo(self) -> CriarTipoLancamentoUseCase:
        return CriarTipoLancamentoUseCase(
            tipo_repository=self.tipo_repository,
            auditoria_repository=self.auditoria_repository,
        )

    @property
    def atualizar_tipo(self) -> AtualizarTipoLancamentoUseCase:
        return AtualizarTipoLancamentoUseCase(
            tipo_repository=self.tipo_repository,
            auditoria_repository=self.auditoria_repository,
        )

    @property
    def listar_lancamentos(self) -> ListarLancamentosUseCase:
        return ListarLancamentosUseCase(lancamento_repository=self.lancamento_repository)


def build_container() -> ServiceContainer:
    storage_mode = os.getenv("APP_STORAGE_MODE", "memory")
    broker_mode = os.getenv("APP_BROKER_MODE", "memory")
    if storage_mode == "postgres":
        tipo_repository = PostgresTipoLancamentoRepository()
        lancamento_repository = PostgresLancamentoRepository()
        auditoria_repository = PostgresAuditoriaRepository()
    else:
        tipo_repository = InMemoryTipoLancamentoRepository()
        lancamento_repository = InMemoryLancamentoRepository()
        auditoria_repository = InMemoryAuditoriaRepository()

    if broker_mode == "rabbitmq":
        publisher = RabbitMqEventPublisher()
    else:
        publisher = InMemoryEventPublisher()

    return ServiceContainer(
        tipo_repository=tipo_repository,
        lancamento_repository=lancamento_repository,
        auditoria_repository=auditoria_repository,
        publisher=publisher,
        usuario_repository=InMemoryUsuarioRepository(),
        token_service=JwtTokenService(),
        storage_mode=storage_mode,
        broker_mode=broker_mode,
    )


def bootstrap_infra(container: ServiceContainer) -> None:
    if container.storage_mode == "postgres":
        init_db()


def readiness_snapshot(container: ServiceContainer) -> dict[str, bool]:
    db_ok = True
    broker_ok = True
    if container.storage_mode == "postgres":
        db_ok = ping_db()
    if container.broker_mode == "rabbitmq":
        broker_ok = ping_broker()
    return {"db": db_ok, "broker": broker_ok}


bearer_scheme = HTTPBearer(auto_error=False)


def get_container(request: Request) -> ServiceContainer:
    return request.app.state.container


def _usuario_para_actor(usuario: Usuario) -> ActorContext:
    return ActorContext(
        user_id=usuario.id,
        filial_id=usuario.filial_id,
        perfil=usuario.perfil,
    )


def get_actor_context(
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer_scheme),
    container: ServiceContainer = Depends(get_container),
) -> ActorContext:
    if credentials is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token ausente.")
    try:
        claims = container.token_service.verify(credentials.credentials)
    except jwt.PyJWTError as exc:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token invalido.") from exc

    usuario = container.usuario_repository.get_by_id(claims.user_id)
    if usuario is None or not usuario.ativo:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Usuario inativo ou inexistente.")
    return _usuario_para_actor(usuario)


def require_roles(*allowed_roles: Perfil):
    def dependency(actor: ActorContext = Depends(get_actor_context)) -> ActorContext:
        if actor.perfil not in allowed_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Perfil sem permissao para esta operacao.",
            )
        return actor

    return dependency

```

## [55] services/lancamentos/src/app/api/routes/__init__.py

```python
# FILE: services/lancamentos/src/app/api/routes/__init__.py
# FULL: c:\Projetos\teste-banco-c4\services\lancamentos\src\app\api\routes\__init__.py
# SIZE: 1 bytes
# MTIME: 2026-04-09T12:11:21.015929
# NOTE: Concatenated snapshot for review


```

## [56] services/lancamentos/src/app/api/routes/auth.py

```python
# FILE: services/lancamentos/src/app/api/routes/auth.py
# FULL: c:\Projetos\teste-banco-c4\services\lancamentos\src\app\api\routes\auth.py
# SIZE: 1582 bytes
# MTIME: 2026-04-09T13:26:48.542052
# NOTE: Concatenated snapshot for review
# SECURITY: Content redacted due to secret patterns: TOKEN
from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, Field

from app.api.dependencies import ServiceContainer, get_container
from app.application.use_cases import AutenticacaoInvalidaError
from app.domain.ports import AutenticarUsuarioCommand

router = APIRouter(prefix="/auth", tags=["auth"])


class LoginRequest(BaseModel):
    email: str = Field(min_length=3)
    senha: str = Field(min_length=3)


class LoginUserResponse(BaseModel):
    id: str
    nome: str
    email: str
    perfil: str
    filial_id: str


class LoginResponse(BaseModel):
    access_token: str
    token_type: str
    expires_in: int
    user: LoginUserResponse


@router.post("/login", response_model=LoginResponse)
def login(
    payload: LoginRequest,
    container: ServiceContainer = Depends(get_container),
) -> LoginResponse:
    try:
        session = container.autenticar_usuario.execute(
            AutenticarUsuarioCommand(email=payload.email, senha=payload.senha)
        )
    except AutenticacaoInvalidaError as exc:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=str(exc)) from exc

    return LoginResponse(
        access_token=REDACTED:TOKEN
        token_type="bearer",
        expires_in=session.expires_in,
        user=LoginUserResponse(
            id=session.usuario.id,
            nome=session.usuario.nome,
            email=session.usuario.email,
            perfil=session.usuario.perfil.value,
            filial_id=session.usuario.filial_id,
        ),
    )

```

## [57] services/lancamentos/src/app/api/routes/health.py

```python
# FILE: services/lancamentos/src/app/api/routes/health.py
# FULL: c:\Projetos\teste-banco-c4\services\lancamentos\src\app\api\routes\health.py
# SIZE: 926 bytes
# MTIME: 2026-04-09T13:37:11.936660
# NOTE: Concatenated snapshot for review
from fastapi import APIRouter, Request, status
from fastapi.responses import JSONResponse

router = APIRouter(tags=["health"])


@router.get("/health")
def healthcheck() -> dict[str, str]:
    return {"status": "ok", "service": "svc-lancamentos"}


@router.get("/ready")
def readiness(request: Request) -> JSONResponse:
    snapshot = request.app.state.readiness()
    is_ready = all(snapshot.values())
    payload = {"status": "ready" if is_ready else "degraded", "checks": snapshot}
    return JSONResponse(
        status_code=status.HTTP_200_OK if is_ready else status.HTTP_503_SERVICE_UNAVAILABLE,
        content=payload,
    )


@router.get("/metrics")
def metrics(request: Request) -> dict[str, int]:
    container = request.app.state.container
    return {
        "total_lancamentos": len(container.lancamento_repository.list_all()),
        "total_auditorias": len(container.auditoria_repository.list_all()),
    }

```

## [58] services/lancamentos/src/app/api/routes/lancamentos.py

```python
# FILE: services/lancamentos/src/app/api/routes/lancamentos.py
# FULL: c:\Projetos\teste-banco-c4\services\lancamentos\src\app\api\routes\lancamentos.py
# SIZE: 4726 bytes
# MTIME: 2026-04-09T13:27:34.997168
# NOTE: Concatenated snapshot for review
from __future__ import annotations

from datetime import date, datetime
from decimal import Decimal

from fastapi import APIRouter, Depends, HTTPException, Query, status
from pydantic import BaseModel, Field

from app.api.dependencies import ServiceContainer, get_actor_context, get_container
from app.application.use_cases import (
    EscopoFilialInvalidoError,
    PermissaoNegadaError,
    TipoLancamentoInvalidoError,
)
from app.domain.ports import ActorContext, ListarLancamentosQuery, RegistrarLancamentoCommand

router = APIRouter(prefix="/lancamentos", tags=["lancamentos"])


class RegistrarLancamentoRequest(BaseModel):
    business_date: date
    tipo_lancamento_id: str = Field(min_length=1)
    valor: Decimal = Field(gt=0)
    descricao: str = Field(min_length=3, max_length=200)
    filial_id: str | None = None
    idempotency_key: str | None = None
    correlation_id: str | None = None


class RegistrarLancamentoResponse(BaseModel):
    id: str
    business_date: date
    tipo_lancamento_id: str
    natureza: str
    valor: Decimal
    descricao: str
    filial_id: str
    usuario_id: str
    status: str
    idempotency_key: str
    correlation_id: str
    created_at: datetime
    event_name: str
    event_published: bool


class LancamentoListadoResponse(BaseModel):
    id: str
    business_date: date
    tipo_lancamento_id: str
    natureza: str
    valor: Decimal
    descricao: str
    filial_id: str
    usuario_id: str
    status: str
    idempotency_key: str
    correlation_id: str
    created_at: datetime


@router.post("", response_model=RegistrarLancamentoResponse, status_code=status.HTTP_201_CREATED)
def registrar_lancamento(
    payload: RegistrarLancamentoRequest,
    actor: ActorContext = Depends(get_actor_context),
    container: ServiceContainer = Depends(get_container),
) -> RegistrarLancamentoResponse:
    use_case = container.registrar_lancamento
    command = RegistrarLancamentoCommand(
        business_date=payload.business_date,
        tipo_lancamento_id=payload.tipo_lancamento_id,
        valor=payload.valor,
        descricao=payload.descricao,
        filial_id=payload.filial_id,
        idempotency_key=payload.idempotency_key,
        correlation_id=payload.correlation_id,
    )
    try:
        result = use_case.execute(command=command, actor=actor)
    except TipoLancamentoInvalidoError as exc:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_CONTENT, detail=str(exc)) from exc
    except EscopoFilialInvalidoError as exc:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=str(exc)) from exc

    return RegistrarLancamentoResponse(
        id=result.lancamento.id,
        business_date=result.lancamento.business_date,
        tipo_lancamento_id=result.lancamento.tipo_lancamento_id,
        natureza=result.lancamento.natureza.value,
        valor=result.lancamento.valor,
        descricao=result.lancamento.descricao,
        filial_id=result.lancamento.filial_id,
        usuario_id=result.lancamento.usuario_id,
        status=result.lancamento.status.value,
        idempotency_key=result.lancamento.idempotency_key,
        correlation_id=result.lancamento.correlation_id,
        created_at=result.lancamento.created_at,
        event_name=result.event_name,
        event_published=result.event_published,
    )


@router.get("", response_model=list[LancamentoListadoResponse])
def listar_lancamentos(
    business_date: date | None = Query(default=None),
    filial_id: str | None = Query(default=None),
    usuario_id: str | None = Query(default=None),
    actor: ActorContext = Depends(get_actor_context),
    container: ServiceContainer = Depends(get_container),
) -> list[LancamentoListadoResponse]:
    try:
        items = container.listar_lancamentos.execute(
            actor=actor,
            query=ListarLancamentosQuery(
                business_date=business_date,
                filial_id=filial_id,
                usuario_id=usuario_id,
            ),
        )
    except PermissaoNegadaError as exc:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=str(exc)) from exc

    return [
        LancamentoListadoResponse(
            id=item.id,
            business_date=item.business_date,
            tipo_lancamento_id=item.tipo_lancamento_id,
            natureza=item.natureza.value,
            valor=item.valor,
            descricao=item.descricao,
            filial_id=item.filial_id,
            usuario_id=item.usuario_id,
            status=item.status.value,
            idempotency_key=item.idempotency_key,
            correlation_id=item.correlation_id,
            created_at=item.created_at,
        )
        for item in items
    ]

```

## [59] services/lancamentos/src/app/api/routes/tipos.py

```python
# FILE: services/lancamentos/src/app/api/routes/tipos.py
# FULL: c:\Projetos\teste-banco-c4\services\lancamentos\src\app\api\routes\tipos.py
# SIZE: 3842 bytes
# MTIME: 2026-04-09T13:30:02.582009
# NOTE: Concatenated snapshot for review
from __future__ import annotations

from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, Field

from app.api.dependencies import ServiceContainer, get_actor_context, get_container
from app.application.use_cases import PermissaoNegadaError, TipoLancamentoNaoEncontradoError
from app.domain.models import Natureza, TipoLancamentoPatch
from app.domain.ports import (
    ActorContext,
    AtualizarTipoLancamentoCommand,
    CriarTipoLancamentoCommand,
)

router = APIRouter(prefix="/tipos-lancamento", tags=["tipos-lancamento"])


class TipoLancamentoResponse(BaseModel):
    id: str
    nome: str
    natureza: str
    ativo: bool
    created_at: datetime


class CriarTipoLancamentoRequest(BaseModel):
    nome: str = Field(min_length=3, max_length=100)
    natureza: Natureza
    ativo: bool = True
    correlation_id: str | None = None


class AtualizarTipoLancamentoRequest(BaseModel):
    nome: str | None = Field(default=None, min_length=3, max_length=100)
    natureza: Natureza | None = None
    ativo: bool | None = None
    correlation_id: str | None = None


@router.get("", response_model=list[TipoLancamentoResponse])
def listar_tipos(
    _actor: ActorContext = Depends(get_actor_context),
    container: ServiceContainer = Depends(get_container),
) -> list[TipoLancamentoResponse]:
    items = container.listar_tipos.execute()
    return [
        TipoLancamentoResponse(
            id=item.id,
            nome=item.nome,
            natureza=item.natureza.value,
            ativo=item.ativo,
            created_at=item.created_at,
        )
        for item in items
    ]


@router.post("", response_model=TipoLancamentoResponse, status_code=status.HTTP_201_CREATED)
def criar_tipo(
    payload: CriarTipoLancamentoRequest,
    actor: ActorContext = Depends(get_actor_context),
    container: ServiceContainer = Depends(get_container),
) -> TipoLancamentoResponse:
    try:
        item = container.criar_tipo.execute(
            command=CriarTipoLancamentoCommand(
                nome=payload.nome,
                natureza=payload.natureza.value,
                ativo=payload.ativo,
                correlation_id=payload.correlation_id,
            ),
            actor=actor,
        )
    except PermissaoNegadaError as exc:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=str(exc)) from exc

    return TipoLancamentoResponse(
        id=item.id,
        nome=item.nome,
        natureza=item.natureza.value,
        ativo=item.ativo,
        created_at=item.created_at,
    )


@router.patch("/{tipo_lancamento_id}", response_model=TipoLancamentoResponse)
def atualizar_tipo(
    tipo_lancamento_id: str,
    payload: AtualizarTipoLancamentoRequest,
    actor: ActorContext = Depends(get_actor_context),
    container: ServiceContainer = Depends(get_container),
) -> TipoLancamentoResponse:
    try:
        item = container.atualizar_tipo.execute(
            command=AtualizarTipoLancamentoCommand(
                tipo_lancamento_id=tipo_lancamento_id,
                patch=TipoLancamentoPatch(
                    nome=payload.nome,
                    natureza=payload.natureza,
                    ativo=payload.ativo,
                ),
                correlation_id=payload.correlation_id,
            ),
            actor=actor,
        )
    except PermissaoNegadaError as exc:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=str(exc)) from exc
    except TipoLancamentoNaoEncontradoError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc

    return TipoLancamentoResponse(
        id=item.id,
        nome=item.nome,
        natureza=item.natureza.value,
        ativo=item.ativo,
        created_at=item.created_at,
    )

```

## [60] services/lancamentos/src/app/main.py

```python
# FILE: services/lancamentos/src/app/main.py
# FULL: c:\Projetos\teste-banco-c4\services\lancamentos\src\app\main.py
# SIZE: 2181 bytes
# MTIME: 2026-04-09T14:43:12.135375
# NOTE: Concatenated snapshot for review
import json
import logging
from uuid import uuid4

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from starlette.middleware.base import BaseHTTPMiddleware

from app.api.dependencies import bootstrap_infra, build_container, readiness_snapshot
from app.api.routes.auth import router as auth_router
from app.api.routes.health import router as health_router
from app.api.routes.lancamentos import router as lancamentos_router
from app.api.routes.tipos import router as tipos_router

logger = logging.getLogger("svc-lancamentos")
logging.basicConfig(level=logging.INFO)


class CorrelationIdMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        correlation_id = request.headers.get("x-correlation-id", str(uuid4()))
        request.state.correlation_id = correlation_id
        response = await call_next(request)
        response.headers["X-Correlation-Id"] = correlation_id
        logger.info(
            json.dumps(
                {
                    "service": "svc-lancamentos",
                    "path": request.url.path,
                    "method": request.method,
                    "correlation_id": correlation_id,
                    "status_code": response.status_code,
                }
            )
        )
        return response


def create_app() -> FastAPI:
    app = FastAPI(title="svc-lancamentos", version="0.1.0")
    app.state.container = build_container()
    bootstrap_infra(app.state.container)
    app.state.readiness = lambda: readiness_snapshot(app.state.container)
    app.add_middleware(CorrelationIdMiddleware)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=[
            "http://localhost:3000",
            "http://127.0.0.1:3000",
            "http://localhost:3300",
            "http://127.0.0.1:3300",
        ],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    app.include_router(health_router)
    app.include_router(auth_router, prefix="/api")
    app.include_router(lancamentos_router, prefix="/api")
    app.include_router(tipos_router, prefix="/api")
    return app


app = create_app()

```

## [61] ui/app/api/auth/login/route.ts

```ts
// FILE: ui/app/api/auth/login/route.ts
// FULL: c:\Projetos\teste-banco-c4\ui\app\api\auth\login\route.ts
// SIZE: 215 bytes
// MTIME: 2026-04-09T14:50:59.679447
// NOTE: Concatenated snapshot for review
import { NextRequest } from "next/server";

import { proxyRequest } from "@/lib/server-proxy";

export async function POST(request: NextRequest) {
  return proxyRequest(request, "lancamentos", "/api/auth/login");
}

```

## [62] ui/app/api/consolidado/filiais/route.ts

```ts
// FILE: ui/app/api/consolidado/filiais/route.ts
// FULL: c:\Projetos\teste-banco-c4\ui\app\api\consolidado\filiais\route.ts
// SIZE: 265 bytes
// MTIME: 2026-04-09T14:51:29.782827
// NOTE: Concatenated snapshot for review
import { NextRequest } from "next/server";

import { proxyRequest } from "@/lib/server-proxy";

export async function GET(request: NextRequest) {
  return proxyRequest(
    request,
    "consolidado",
    `/api/consolidado/filiais${request.nextUrl.search}`,
  );
}

```

## [63] ui/app/api/consolidado/route.ts

```ts
// FILE: ui/app/api/consolidado/route.ts
// FULL: c:\Projetos\teste-banco-c4\ui\app\api\consolidado\route.ts
// SIZE: 257 bytes
// MTIME: 2026-04-09T14:51:23.702191
// NOTE: Concatenated snapshot for review
import { NextRequest } from "next/server";

import { proxyRequest } from "@/lib/server-proxy";

export async function GET(request: NextRequest) {
  return proxyRequest(
    request,
    "consolidado",
    `/api/consolidado${request.nextUrl.search}`,
  );
}

```

## [64] ui/app/api/lancamentos/route.ts

```ts
// FILE: ui/app/api/lancamentos/route.ts
// FULL: c:\Projetos\teste-banco-c4\ui\app\api\lancamentos\route.ts
// SIZE: 336 bytes
// MTIME: 2026-04-09T14:51:15.445471
// NOTE: Concatenated snapshot for review
import { NextRequest } from "next/server";

import { proxyRequest } from "@/lib/server-proxy";

export async function GET(request: NextRequest) {
  return proxyRequest(request, "lancamentos", "/api/lancamentos");
}

export async function POST(request: NextRequest) {
  return proxyRequest(request, "lancamentos", "/api/lancamentos");
}

```

## [65] ui/app/api/tipos-lancamento/[tipoId]/route.ts

```ts
// FILE: ui/app/api/tipos-lancamento/[tipoId]/route.ts
// FULL: c:\Projetos\teste-banco-c4\ui\app\api\tipos-lancamento\[tipoId]\route.ts
// SIZE: 332 bytes
// MTIME: 2026-04-09T14:51:11.728429
// NOTE: Concatenated snapshot for review
import { NextRequest } from "next/server";

import { proxyRequest } from "@/lib/server-proxy";

export async function PATCH(
  request: NextRequest,
  context: { params: Promise<{ tipoId: string }> },
) {
  const { tipoId } = await context.params;
  return proxyRequest(request, "lancamentos", `/api/tipos-lancamento/${tipoId}`);
}

```

## [66] ui/app/api/tipos-lancamento/route.ts

```ts
// FILE: ui/app/api/tipos-lancamento/route.ts
// FULL: c:\Projetos\teste-banco-c4\ui\app\api\tipos-lancamento\route.ts
// SIZE: 346 bytes
// MTIME: 2026-04-09T14:51:03.985491
// NOTE: Concatenated snapshot for review
import { NextRequest } from "next/server";

import { proxyRequest } from "@/lib/server-proxy";

export async function GET(request: NextRequest) {
  return proxyRequest(request, "lancamentos", "/api/tipos-lancamento");
}

export async function POST(request: NextRequest) {
  return proxyRequest(request, "lancamentos", "/api/tipos-lancamento");
}

```

## [67] .gitignore

```
// FILE: .gitignore
// FULL: c:\Projetos\teste-banco-c4\.gitignore
// SIZE: 206 bytes
// MTIME: 2026-04-09T15:06:38.687561
// NOTE: Concatenated snapshot for review
.DS_Store
Thumbs.db

.env
.env.*

.venv/
venv/
__pycache__/
*.py[cod]
.pytest_cache/
.mypy_cache/
*.egg-info/
.eggs/

node_modules/
.next/
dist/
coverage/

playwright-report/
test-results/

.idea/
.vscode/

```

## [68] concat_repo_all_text.py

`````python
# FILE: concat_repo_all_text.py
# FULL: c:\Projetos\teste-banco-c4\concat_repo_all_text.py
# SIZE: 87876 bytes
# MTIME: 2026-01-06T10:20:54.445351
# NOTE: Concatenated snapshot for review
# SECURITY: Content redacted due to secret patterns: API_KEY, PASSWORD, TOKEN
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Concatena TODOS os arquivos de TEXTO de 1..N projetos em um .md por projeto,
respeitando .gitignore, evitando binários e arquivos muito grandes.
Evita auto-inclusão do próprio arquivo MD gerado e QUALQUER item relacionado a ".git".

Gera um MD rico em inteligência arquitetural com:
- Project Intelligence: tree, stack detectada, comandos úteis, entrypoints, env vars, API routes
- File Index: tabela com metadados de todos os arquivos
- Modos FULL e SMART para controle de tamanho
- Side-car JSON opcional com metadados estruturados

MELHORIAS:
- Exclui diretórios de dependências (.venv, node_modules, __pycache__, etc.)
- Detecta e exclui diretórios muito grandes (>100MB por padrão)
- Lista expandida de padrões de diretórios de bibliotecas e dependências
- Filtragem inteligente para evitar sobrecarregar o arquivo MD final
- Auto-detecção do ROOT do repositório: procura por .git subindo diretórios a partir do script
- Project Intelligence: análise automática de stack, comandos, entrypoints, env vars, rotas API
- Modo SMART: trunca arquivos grandes mantendo header, assinaturas e footer
- Side-car JSON: metadados estruturados para análise programática

CLI:
  # Modo single (auto-detecta ROOT do repo onde o script está):
  python concat_repo_all_text.py
  
  # Modo multi (processa múltiplos projetos):
  python concat_repo_all_text.py "C:\\Projetos\\projA" "C:\\Projetos\\projB"

AUTO-DETECÇÃO (quando executado sem argumentos e sem env vars):
- ROOT: começa no diretório do script e sobe procurando por .git. Se encontrar, usa esse diretório.
         Se não encontrar, usa o diretório do script como ROOT.
- OUT_PATH: se CONCAT_OUT_PATH não estiver definido, usa <ROOT>/repo_concat_all.md

ENV VARS (sobrescrevem defaults):
- CONCAT_ROOT: define ROOT explicitamente (sobrescreve auto-detecção)
- CONCAT_OUT_PATH: define caminho completo do arquivo de saída (sobrescreve default)
- CONCAT_OUT_BASENAME: nome do arquivo de saída (padrão: "repo_concat_all.md")
- CONCAT_ROOTS: lista de projetos separados por | ou ; (modo multi via env)
- MAX_FILE_BYTES: tamanho máximo por arquivo (padrão: 2000000 = 2MB)
- CONCAT_MODE: modo de concatenação - "full" ou "smart" (padrão: "smart")
- SMART_TRUNCATE_BYTES: tamanho em bytes para aplicar truncamento smart (padrão: 200000 = 200KB)
- MAX_TOTAL_BYTES: tamanho máximo total do MD (0 = sem limite, padrão: 0)
- CONCAT_SIDE_CAR_JSON: gerar JSON com metadados ("1", "true", "yes" para ativar, padrão: desativado)

PROJECT INTELLIGENCE:
O MD gerado inclui automaticamente:
- Repository Tree: estrutura de diretórios (até profundidade 4)
- Stack Detected: linguagens, frameworks e infra detectados
- How to Run: comandos extraídos de Makefile, package.json, docker-compose, etc.
- Entrypoints: arquivos principais prováveis (main.py, app.py, etc.)
- Environment Variables: nomes de variáveis (sem valores) e onde aparecem
- API Surface: rotas detectadas (FastAPI, Express, etc.)
- RAG/LLM & Observability: sinais de bibliotecas relacionadas
- Smells/Gaps: TODOs, presença de testes, .env real, maiores arquivos

MODO SMART:
No modo "smart" (padrão), arquivos maiores que SMART_TRUNCATE_BYTES são truncados mantendo:
- Primeiras 120 linhas (header)
- Assinaturas detectadas (def/class/import em Python, export/function em JS/TS, etc.)
- Últimas 80 linhas (footer)
- Aviso de truncamento

O modo "full" mantém o comportamento original (conteúdo completo, respeitando MAX_FILE_BYTES).
"""

from __future__ import annotations
import os
import sys  
import subprocess
import shutil
import re
import json
from datetime import datetime
from typing import Iterable, List, Set, Optional, Tuple, Dict, Any

# ----- Auto-detecção do ROOT do repositório -----
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

def find_repo_root(start_dir: str) -> str:
    """
    Procura por um diretório .git subindo a partir de start_dir até a raiz do filesystem.
    Retorna o primeiro diretório encontrado que contém .git, ou start_dir se não encontrar.
    """
    current = os.path.abspath(start_dir)
    root_path = os.path.abspath(os.sep)  # Raiz do filesystem (/, C:\, etc.)
    
    while True:
        git_dir = os.path.join(current, ".git")
        if os.path.isdir(git_dir):
            return current
        # Se chegou na raiz do filesystem, para
        if current == root_path or os.path.dirname(current) == current:
            break
        current = os.path.dirname(current)
    
    # Se não encontrou .git, retorna o diretório inicial
    return start_dir

# ----- Defaults / Env (com auto-detecção) -----
DEFAULT_ROOT = find_repo_root(SCRIPT_DIR)
ROOT = os.getenv("CONCAT_ROOT", DEFAULT_ROOT)
MAX_FILE_BYTES = int(os.getenv("MAX_FILE_BYTES", "2000000"))  # 2MB
CONCAT_ROOTS_ENV = os.getenv("CONCAT_ROOTS", "").strip()
CONCAT_OUT_BASENAME = (os.getenv("CONCAT_OUT_BASENAME", "repo_concat_all.md").strip() or "repo_concat_all.md")
# OUT_PATH: se CONCAT_OUT_PATH não estiver definido, usa <ROOT>/<CONCAT_OUT_BASENAME>
OUT_PATH = os.getenv("CONCAT_OUT_PATH", os.path.join(ROOT, CONCAT_OUT_BASENAME))
# Novos env vars para modos e limites
CONCAT_MODE = os.getenv("CONCAT_MODE", "smart").strip().lower()  # "full" ou "smart"
SMART_TRUNCATE_BYTES = int(os.getenv("SMART_TRUNCATE_BYTES", "200000"))  # 200KB
MAX_TOTAL_BYTES = int(os.getenv("MAX_TOTAL_BYTES", "0"))  # 0 = sem limite
CONCAT_SIDE_CAR_JSON = os.getenv("CONCAT_SIDE_CAR_JSON", "").strip().lower() in ("1", "true", "yes")

# Extensões de binários/arquivos indesejados
EXCLUDE_EXTS: Set[str] = {
    ".png", ".jpg", ".jpeg", ".gif", ".webp", ".bmp", ".ico", ".svg",
    ".mp3", ".wav", ".ogg", ".flac", ".mp4", ".mkv", ".webm", ".mov", ".avi",
    ".woff", ".woff2", ".ttf", ".otf", ".eot",
    ".zip", ".rar", ".7z", ".tar", ".gz", ".bz2", ".xz",
    ".apk", ".ipa", ".dmg", ".iso",
    ".exe", ".dll", ".so", ".dylib", ".o", ".a", ".obj", ".class", ".jar",
    ".sqlite", ".db", ".fdb", ".mdb", ".accdb", ".parquet", ".xls", ".xlsx",
    ".pdf", ".psd",
}

# Regex patterns para exclusão de arquivos sensíveis (case-insensitive)
# CRÍTICO: Estes padrões bloqueiam arquivos que NUNCA devem aparecer no MD
EXCLUDE_BASENAME_REGEX = [
    r'^\.env',  # .env, .env.local, .env.prod, .env.development, etc. (qualquer .env*)
    r'^\.envrc$',
    r'^\.npmrc$',
    r'^\.pypirc$',
    r'credentials.*\.json$',  # credentials.json, credentials-prod.json, etc.
    r'token.*\.json$',
    r'service[_-]?account.*\.json$',  # service-account.json, service_account.json
    r'.*[_-]sa\.json$',  # qualquer arquivo terminando em -sa.json ou _sa.json
    r'id[_-]?rsa',  # id_rsa, id-rsa, idrsa (com ou sem .pub)
    r'id[_-]?ed25519',  # id_ed25519, id-ed25519
    r'known_hosts$',
    r'authorized_keys$',  # chaves SSH autorizadas
    r'secrets.*\.(json|yaml|yml)$',
    r'private.*\.(json|yaml|yml)$',
    r'oauth.*\.(json|yaml|yml)$',
    r'apikey.*\.(json|yaml|yml)$',
    r'gcp.*\.json$',
    r'firebase.*\.json$',
]

EXCLUDE_PATH_REGEX = [
    r'[/\\]\.env',  # Qualquer .env em qualquer subpasta
    r'[/\\]secrets[/\\]',
    r'[/\\]secret[/\\]',
    r'[/\\]keys[/\\]',
    r'[/\\]certs[/\\]',
    r'[/\\]\.ssh[/\\]',
    r'[/\\]\.aws[/\\]',
    r'[/\\]private[/\\]',
    r'[/\\]credentials[/\\]',
]

# Extensões de arquivos sensíveis (chaves, certificados, bancos de dados locais)
# CRÍTICO: Arquivos com estas extensões são SEMPRE excluídos
SENSITIVE_EXTS: Set[str] = {
    ".pem", ".key", ".p12", ".pfx", ".crt", ".cer", ".jks", ".kdbx",  # Chaves e certificados
    ".sqlite", ".sqlite3", ".db", ".fdb", ".mdb", ".accdb",  # Bancos de dados locais
}

FALLBACK_PRUNE_DIRS: Set[str] = {
    # Git e controle de versão
    ".git", ".svn", ".hg", ".bzr",
    
    # Node.js / JavaScript
    "node_modules", "npm-debug.log*", "yarn-debug.log*", "yarn-error.log*",
    ".next", ".nuxt", ".vuepress", ".cache", ".turbo", "dist", "build", "out",
    "coverage", ".nyc_output", ".jest", ".eslintcache",
    
    # Python
    ".venv", "venv", "env", ".env", ".virtualenv", "__pycache__", ".pytest_cache",
    ".mypy_cache", ".coverage", ".tox", ".nox", "site-packages", ".Python",
    "pip-log.txt", "pip-delete-this-directory.txt", ".pytest_cache",
    
    # Java
    "target", ".gradle", ".mvn", "build", "out", ".idea", ".vscode",
    
    # C/C++
    "Debug", "Release", "x64", "x86", "obj", "bin", ".vs", "CMakeFiles",
    
    # Go
    "vendor", "go.sum", "go.mod",
    
    # Rust
    "target", "Cargo.lock",
    
    # Ruby
    "vendor", "bundle", ".bundle", "Gemfile.lock",
    
    # PHP
    "vendor", "composer.lock",
    
    # Outros
    ".DS_Store", "Thumbs.db", "*.log", "logs", "tmp", "temp", ".tmp",
    "coverage", "test-results", ".nyc_output", ".nyc_output",
    "bower_components", ".sass-cache", ".parcel-cache",
    "android", "ios", "platforms", "plugins", "www",
    ".expo", ".expo-shared", "expo-env.d.ts",
    ".docusaurus", "docs", "documentation",
    "backup", "backups", ".backup", ".backups",
    "archive", "archives", ".archive", ".archives",
    "old", "deprecated", "legacy",
    "test", "tests", "spec", "specs", "__tests__", "__spec__",
    "mocks", "fixtures", "stubs", "doubles",
    "examples", "samples", "demos", "playground",
    "docs", "documentation", "wiki", "guides",
    "assets", "static", "public", "media", "images", "img", "icons",
    "fonts", "css", "styles", "themes", "skins",
    "locales", "i18n", "translations", "lang",
    "config", "configs", "settings", "conf",
    "secrets", "credentials", "keys", "certs", "certificates",
    "migrations", "seeds", "fixtures", "factories",
    "deploy", "deployment", "deployments", "infra", "infrastructure",
    "docker", "containers", "k8s", "kubernetes", "helm",
    "terraform", "ansible", "chef", "puppet",
    "scripts", "tools", "utilities", "bin", "sbin",
    "data", "databases", "db", "dbs", "storage",
    "cache", "caches", ".cache", "cached",
    "temp", "temporary", ".temp", ".tmp",
    "runtime", "runtimes", "binaries", "executables",
    "packages", "pkg", "pkgs", "libraries",
    "modules", "components", "widgets", "plugins", "extensions",
    "addons", "add-ons", "extensions", "extras",
    "third-party", "third_party", "external", "externals",
    "dependencies", "deps", "dev-dependencies", "dev_dependencies",
    "peer-dependencies", "peer_dependencies", "optional-dependencies",
    "bundled-dependencies", "bundled_dependencies",
    "workspaces", "monorepo", "packages", "apps",
    "generated", "auto-generated", "auto_generated", "build-generated",
    "compiled", "transpiled", "minified", "uglified",
    "sourcemaps", "source-maps", "source_maps",
    "types", "typings", "definitions", "interfaces",
    "schemas", "models", "entities", "dto", "dtos",
    "enums", "constants", "configs", "settings",
    "utils", "utilities", "helpers", "helpers",
    "validators", "validations", "sanitizers", "formatters",
    "parsers", "serializers", "deserializers", "mappers",
    "repositories", "repos", "services", "controllers",
    "middleware", "middlewares", "guards", "interceptors",
    "decorators", "annotations", "attributes", "metadata",
    "events", "listeners", "handlers", "processors",
    "workers", "jobs", "tasks", "schedulers", "cron",
    "queues", "streams", "pipes", "filters", "transformers",
    "adapters", "facades", "proxies", "wrappers",
    "factories", "builders", "creators", "generators",
    "singletons", "managers", "providers", "injectors",
    "resolvers", "loaders", "initializers", "bootstrap",
    "startup", "shutdown", "cleanup", "teardown",
    "migrations", "seeds", "fixtures", "factories",
    "fakers", "mocks", "stubs", "doubles", "spies",
    "test-utils", "test_utils", "test-helpers", "test_helpers",
    "test-data", "test_data", "test-fixtures", "test_fixtures",
    "e2e", "integration", "unit", "spec", "specs",
    "stories", "storybook", "chromatic",
    "cypress", "playwright", "selenium", "webdriver",
    "jest", "mocha", "jasmine", "karma", "vitest",
    "eslint", "prettier", "husky", "lint-staged",
    "commitizen", "commitlint", "conventional-changelog",
    "semantic-release", "release", "releases",
    "changelog", "changelogs", "history", "histories",
    "version", "versions", "tags", "branches",
    "main", "master", "develop", "dev", "staging", "stage",
    "production", "prod", "preview", "demo", "sandbox",
    "experimental", "beta", "alpha", "rc", "release-candidate",
    "hotfix", "bugfix", "feature", "enhancement", "improvement",
    "refactor", "cleanup", "optimization", "performance",
    "security", "vulnerability", "patch", "fix", "bug",
    "issue", "issues", "ticket", "tickets", "task", "tasks",
    "todo", "todos", "note", "notes", "comment", "comments",
    "review", "reviews", "feedback", "suggestions",
    "proposal", "proposals", "rfc", "rfcs", "adr", "adrs",
    "decision", "decisions", "meeting", "meetings",
    "agenda", "agendas", "minutes", "summary", "summaries",
    "report", "reports", "analysis", "analyses",
    "research", "investigation", "exploration", "experiment",
    "experiments", "proof-of-concept", "poc", "prototype",
    "prototypes", "mockup", "mockups", "wireframe", "wireframes",
    "design", "designs", "ui", "ux", "frontend", "backend",
    "apis", "rest", "graphql", "grpc", "soap",
    "websocket", "websockets", "sse", "sse", "webhook", "webhooks",
    "microservice", "microservices", "service", "services",
    "gateway", "gateways", "proxy", "proxies", "load-balancer",
    "load-balancers", "reverse-proxy", "reverse-proxies",
    "cdn", "cdn", "edge", "edges", "cache", "caches",
    "database", "databases", "db", "dbs", "sql", "nosql",
    "mongodb", "mysql", "postgresql", "postgres", "sqlite",
    "redis", "memcached", "elasticsearch", "solr",
    "kafka", "rabbitmq", "activemq", "sqs", "sns",
    "s3", "gcs", "azure-blob", "azure-blob-storage",
    "cloud", "aws", "azure", "gcp", "google-cloud",
    "docker", "kubernetes", "k8s", "helm", "terraform",
    "ansible", "chef", "puppet", "salt", "vagrant",
    "jenkins", "gitlab-ci", "github-actions", "azure-devops",
    "circleci", "travis-ci", "appveyor", "bamboo",
    "teamcity", "buildkite", "drone", "concourse",
    "monitoring", "observability", "logging", "tracing",
    "metrics", "alerts", "dashboards", "grafana",
    "prometheus", "influxdb", "datadog", "newrelic",
    "sentry", "rollbar", "bugsnag", "honeybadger",
    "security", "vulnerability", "scanning", "auditing",
    "compliance", "governance", "policies", "standards",
    "documentation", "docs", "wiki", "guides", "tutorials",
    "examples", "samples", "demos", "playground",
    "sandbox", "experimental", "beta", "alpha",
    "deprecated", "legacy", "old", "archive", "backup"
}

LANG_BY_EXT = {
    ".ts": "ts", ".tsx": "tsx",
    ".js": "js", ".jsx": "jsx", ".mjs": "js", ".cjs": "js",
    ".py": "python", ".java": "java", ".kt": "kotlin", ".go": "go",
    ".rb": "ruby", ".php": "php", ".rs": "rust", ".cpp": "cpp", ".cc": "cpp", ".cxx": "cpp", ".c": "c", ".h": "c",
    ".cs": "csharp", ".swift": "swift", ".scala": "scala",
    ".sh": "bash", ".bat": "bat", ".ps1": "powershell",
    ".json": "json", ".yml": "yaml", ".yaml": "yaml", ".toml": "toml", ".ini": "ini", ".conf": "ini",
    ".sql": "sql", ".md": "markdown", ".txt": "text", ".env": "dotenv",
    ".html": "html", ".htm": "html", ".css": "css",
}

# ---------- Utilidades ----------
def is_git_repo(root: str) -> bool:
    return os.path.isdir(os.path.join(root, ".git"))

def have_cmd(cmd: str) -> bool:
    return shutil.which(cmd) is not None

def path_has_git(rel_path: str) -> bool:
    """
    Exclui SOMENTE diretórios/itens dentro de `.git*` (ex.: `.git/`, `.git/objects/`, etc).
    IMPORTANTE: NÃO exclui arquivos como `.gitignore`, `.gitattributes`, `.gitmodules`.
    """
    p = rel_path.replace("\\", "/").lower()
    # Segmentos .git* (mas permite arquivos "dot-git" comuns)
    allowed_dot_git_files = {".gitignore", ".gitattributes", ".gitmodules", ".gitkeep"}
    for seg in p.split("/"):
        if seg == ".git":
            return True
        if seg.startswith(".git") and seg not in allowed_dot_git_files:
            return True
    return False

def is_dependency_dir(dirname: str, dir_path: str = None) -> bool:
    """
    Detecta se um diretório é de dependências, bibliotecas ou arquivos gerados
    que devem ser excluídos para evitar sobrecarregar o arquivo MD final.
    """
    dirname_lower = dirname.lower()
    
    # Diretórios do projeto que NÃO devem ser excluídos
    project_dirs = {"src", "api", "libs", "lib", "modules", "components", "utils", "helpers", "backend", "frontend", "tests"}
    if dirname_lower in project_dirs:
        return False
    
    # Verifica se está na lista de diretórios conhecidos
    if dirname_lower in FALLBACK_PRUNE_DIRS:
        return True
    
    # Se o diretório for muito grande, considera como dependência
    if dir_path and is_large_directory(dir_path):
        return True
    
    # Padrões comuns de diretórios de dependências
    dependency_patterns = [
        # Python
        r"__pycache__", r"\.pyc$", r"\.pyo$", r"\.pyd$", r"\.egg-info$",
        r"\.dist-info$", r"site-packages", r"\.virtualenv", r"\.env",
        
        # Node.js
        r"node_modules", r"\.npm", r"\.yarn", r"\.pnpm", r"\.cache",
        r"\.next", r"\.nuxt", r"\.vuepress", r"\.turbo", r"dist",
        r"build", r"out", r"coverage", r"\.nyc_output", r"\.jest",
        
        # Java
        r"target", r"\.gradle", r"\.mvn", r"\.idea", r"\.vscode",
        r"\.classpath", r"\.project", r"\.settings",
        
        # C/C++
        r"Debug", r"Release", r"x64", r"x86", r"obj", r"bin",
        r"\.vs", r"CMakeFiles", r"\.cmake",
        
        # Go
        r"vendor", r"go\.sum", r"go\.mod",
        
        # Rust
        r"target", r"Cargo\.lock",
        
        # Ruby
        r"vendor", r"bundle", r"\.bundle", r"Gemfile\.lock",
        
        # PHP
        r"vendor", r"composer\.lock",
        
        # Padrões gerais
        r"\.DS_Store", r"Thumbs\.db", r"\.log$", r"logs", r"tmp",
        r"temp", r"\.tmp", r"\.cache", r"cached", r"runtime",
        r"runtimes", r"binaries", r"executables", r"packages",
        r"pkg", r"pkgs", r"libs", r"libraries", r"modules",
        r"components", r"widgets", r"plugins", r"extensions",
        r"addons", r"add-ons", r"extras", r"third-party",
        r"third_party", r"external", r"externals", r"dependencies",
        r"deps", r"dev-dependencies", r"dev_dependencies",
        r"peer-dependencies", r"peer_dependencies", r"optional-dependencies",
        r"bundled-dependencies", r"bundled_dependencies", r"workspaces",
        r"monorepo", r"apps", r"generated", r"auto-generated",
        r"auto_generated", r"build-generated", r"compiled",
        r"transpiled", r"minified", r"uglified", r"sourcemaps",
        r"source-maps", r"source_maps", r"types", r"typings",
        r"definitions", r"interfaces", r"schemas", r"models",
        r"entities", r"dto", r"dtos", r"enums", r"constants",
        r"configs", r"settings", r"utils", r"utilities", r"helpers",
        r"validators", r"validations", r"sanitizers", r"formatters",
        r"parsers", r"serializers", r"deserializers", r"mappers",
        r"repositories", r"repos", r"services", r"controllers",
        r"middleware", r"middlewares", r"guards", r"interceptors",
        r"decorators", r"annotations", r"attributes", r"metadata",
        r"events", r"listeners", r"handlers", r"processors",
        r"workers", r"jobs", r"tasks", r"schedulers", r"cron",
        r"queues", r"streams", r"pipes", r"filters", r"transformers",
        r"adapters", r"facades", r"proxies", r"wrappers",
        r"factories", r"builders", r"creators", r"generators",
        r"singletons", r"managers", r"providers", r"injectors",
        r"resolvers", r"loaders", r"initializers", r"bootstrap",
        r"startup", r"shutdown", r"cleanup", r"teardown",
        r"migrations", r"seeds", r"fixtures", r"factories",
        r"fakers", r"mocks", r"stubs", r"doubles", r"spies",
        r"test-utils", r"test_utils", r"test-helpers", r"test_helpers",
        r"test-data", r"test_data", r"test-fixtures", r"test_fixtures",
        r"e2e", r"integration", r"unit", r"spec", r"specs",
        r"stories", r"storybook", r"chromatic", r"cypress",
        r"playwright", r"selenium", r"webdriver", r"jest", r"mocha",
        r"jasmine", r"karma", r"vitest", r"eslint", r"prettier",
        r"husky", r"lint-staged", r"commitizen", r"commitlint",
        r"conventional-changelog", r"semantic-release", r"release",
        r"releases", r"changelog", r"changelogs", r"history",
        r"histories", r"version", r"versions", r"tags", r"branches",
        r"main", r"master", r"develop", r"dev", r"staging", r"stage",
        r"production", r"prod", r"preview", r"demo", r"sandbox",
        r"experimental", r"beta", r"alpha", r"rc", r"release-candidate",
        r"hotfix", r"bugfix", r"feature", r"enhancement", r"improvement",
        r"refactor", r"cleanup", r"optimization", r"performance",
        r"security", r"vulnerability", r"patch", r"fix", r"bug",
        r"issue", r"issues", r"ticket", r"tickets", r"task", r"tasks",
        r"todo", r"todos", r"note", r"notes", r"comment", r"comments",
        r"review", r"reviews", r"feedback", r"suggestions",
        r"proposal", r"proposals", r"rfc", r"rfcs", r"adr", r"adrs",
        r"decision", r"decisions", r"meeting", r"meetings",
        r"agenda", r"agendas", r"minutes", r"summary", r"summaries",
        r"report", r"reports", r"analysis", r"analyses",
        r"research", r"investigation", r"exploration", r"experiment",
        r"experiments", r"proof-of-concept", r"poc", r"prototype",
        r"prototypes", r"mockup", r"mockups", r"wireframe", r"wireframes",
        r"design", r"designs", r"ui", r"ux",
        r"api", r"apis", r"rest", r"graphql", r"grpc", r"soap",
        r"websocket", r"websockets", r"sse", r"webhook", r"webhooks",
        r"microservice", r"microservices", r"service", r"services",
        r"gateway", r"gateways", r"proxy", r"proxies", r"load-balancer",
        r"load-balancers", r"reverse-proxy", r"reverse-proxies",
        r"cdn", r"edge", r"edges", r"cache", r"caches",
        r"database", r"databases", r"db", r"dbs", r"sql", r"nosql",
        r"mongodb", r"mysql", r"postgresql", r"postgres", r"sqlite",
        r"redis", r"memcached", r"elasticsearch", r"solr",
        r"kafka", r"rabbitmq", r"activemq", r"sqs", r"sns",
        r"s3", r"gcs", r"azure-blob", r"azure-blob-storage",
        r"cloud", r"aws", r"azure", r"gcp", r"google-cloud",
        r"docker", r"kubernetes", r"k8s", r"helm", r"terraform",
        r"ansible", r"chef", r"puppet", r"salt", r"vagrant",
        r"jenkins", r"gitlab-ci", r"github-actions", r"azure-devops",
        r"circleci", r"travis-ci", r"appveyor", r"bamboo",
        r"teamcity", r"buildkite", r"drone", r"concourse",
        r"monitoring", r"observability", r"logging", r"tracing",
        r"metrics", r"alerts", r"dashboards", r"grafana",
        r"prometheus", r"influxdb", r"datadog", r"newrelic",
        r"sentry", r"rollbar", r"bugsnag", r"honeybadger",
        r"security", r"vulnerability", r"scanning", r"auditing",
        r"compliance", r"governance", r"policies", r"standards",
        r"documentation", r"docs", r"wiki", r"guides", r"tutorials",
        r"examples", r"samples", r"demos", r"playground",
        r"sandbox", r"experimental", r"beta", r"alpha",
        r"deprecated", r"legacy", r"old", r"archive", r"backup"
    ]
    
    import re
    for pattern in dependency_patterns:
        if re.search(pattern, dirname_lower):
            return True
    
    return False

def run_git_lsfiles(root: str) -> Optional[List[str]]:
    """
    Lista arquivos usando git ls-files.
    IMPORTANTE: Se os arquivos não estiverem rastreados pelo git, retorna None
    para que o fallback use o filesystem diretamente.
    """
    if not is_git_repo(root) or not have_cmd("git"):
        return None
    try:
        # Usar --cached (rastreados) e --others (não rastreados, mas não ignorados)
        # --exclude-standard respeita .gitignore
        out = subprocess.check_output(
            ["git", "-C", root, "ls-files", "--cached", "--others", "--exclude-standard"],
            stderr=subprocess.DEVNULL,
        )
        files = out.decode("utf-8", errors="replace").splitlines()
        files = [f.replace("\\", "/") for f in files if f and not f.endswith("/")]
        # Filtro extra: nunca incluir diretórios `.git*`
        files = [f for f in files if not path_has_git(f)]
        return files if files else None
    except Exception:
        return None

def try_pathspec_iter(root: str) -> Optional[Iterable[str]]:
    try:
        import pathspec  # type: ignore
    except Exception:
        return None
    gi_path = os.path.join(root, ".gitignore")
    if not os.path.exists(gi_path):
        return None
    with open(gi_path, "r", encoding="utf-8", errors="replace") as f:
        lines = f.readlines()
    spec = pathspec.PathSpec.from_lines("gitwildmatch", lines)

    def walker() -> Iterable[str]:
        for dirpath, dirnames, filenames in os.walk(root):
            rel_dir = os.path.relpath(dirpath, root)
            rel_dir = "" if rel_dir == "." else rel_dir
            # Poda SOMENTE .git* (o resto deve ser controlado pelo .gitignore)
            dirnames[:] = [d for d in dirnames if not d.lower().startswith(".git")]
            # arquivos
            for name in filenames:
                rel = os.path.join(rel_dir, name) if rel_dir else name
                rel = rel.replace("\\", "/")
                if path_has_git(rel):
                    continue
                if not spec.match_file(rel):
                    yield rel
    return walker()

def list_all_files_fallback(root: str) -> Iterable[str]:
    for dirpath, dirnames, filenames in os.walk(root):
        # Fallback sem .gitignore: podar SOMENTE `.git*`
        dirnames[:] = [d for d in dirnames if not d.lower().startswith(".git")]
        rel_dir = os.path.relpath(dirpath, root)
        rel_dir = "" if rel_dir == "." else rel_dir
        for name in filenames:
            rel = os.path.join(rel_dir, name) if rel_dir else name
            rel = rel.replace("\\", "/")
            if path_has_git(rel):
                continue
            yield rel

def choose_fence_for(content: str) -> str:
    if "```" not in content:
        return "```"
    if "````" not in content:
        return "````"
    return "`````"

def lang_for(path: str) -> str:
    _, ext = os.path.splitext(path.lower())
    return LANG_BY_EXT.get(ext, "")

def is_probably_binary(abs_path: str) -> bool:
    try:
        size = os.path.getsize(abs_path)
        if size > MAX_FILE_BYTES:
            return True
        with open(abs_path, "rb") as f:
            chunk = f.read(4096)
        if b"\x00" in chunk:
            return True
        textish = sum((c in (9, 10, 13)) or (32 <= c <= 126) or (160 <= c <= 255) for c in chunk)
        return (len(chunk) > 0 and (textish / len(chunk) < 0.85))
    except Exception:
        return True

def is_large_directory(dir_path: str, max_dir_size_mb: int = 100) -> bool:
    """
    Verifica se um diretório é muito grande (acima do limite especificado em MB).
    Útil para evitar processar diretórios de dependências muito grandes.
    """
    try:
        total_size = 0
        max_size_bytes = max_dir_size_mb * 1024 * 1024
        
        for dirpath, dirnames, filenames in os.walk(dir_path):
            # Para cada arquivo no diretório
            for filename in filenames:
                filepath = os.path.join(dirpath, filename)
                try:
                    total_size += os.path.getsize(filepath)
                    # Se já passou do limite, retorna True imediatamente
                    if total_size > max_size_bytes:
                        return True
                except (OSError, IOError):
                    continue
                    
        return total_size > max_size_bytes
    except Exception:
        return True  # Em caso de erro, considera como grande para ser seguro

def should_exclude(path: str, basename: str = None) -> bool:
    """
    Função centralizada para decidir se um arquivo deve ser excluído.
    CRÍTICO: Esta função é chamada ANTES de ler qualquer arquivo do disco.
    Normaliza path, aplica todos os padrões de exclusão.
    
    Retorna True se o arquivo deve ser excluído por segurança ou por ser pesado/inútil.
    """
    if basename is None:
        basename = os.path.basename(path)
    
    # Normalizar path (sempre usar /) - compatível Windows/Linux
    norm_path = path.replace("\\", "/")
    basename_lower = basename.lower()
    norm_path_lower = norm_path.lower()
    
    # 1. Verificar basename com regex (mais rápido, verifica primeiro)
    for pattern in EXCLUDE_BASENAME_REGEX:
        if re.search(pattern, basename, re.IGNORECASE):
            return True  # Excluído por nome (ex: .env, credentials.json)
    
    # 2. Verificar caminho com regex (ex: /secrets/, /.ssh/)
    for pattern in EXCLUDE_PATH_REGEX:
        if re.search(pattern, norm_path, re.IGNORECASE):
            return True  # Excluído por estar em diretório sensível
    
    # 3. Verificar extensão sensível (ex: .pem, .key, .sqlite)
    ext = os.path.splitext(path.lower())[1]
    if ext in SENSITIVE_EXTS:
        return True  # Excluído por extensão (chaves, certificados, DBs locais)
    
    # 4. Verificar diretórios sensíveis (qualquer segmento do path)
    # Nota: NÃO excluímos "dependências" por heurística aqui — isso deve ficar a cargo do .gitignore.
    path_segments = norm_path.lower().split("/")
    for segment in path_segments:
        # Diretórios sensíveis por padrão (secrets, keys, etc.)
        if any(sensitive_dir in segment for sensitive_dir in ["secrets", "secret", "keys", "certs", "private", "credentials", ".ssh", ".aws"]):
            return True
    
    return False  # Arquivo permitido (ainda pode ser filtrado por should_include)

def redact_secrets(content: str) -> Tuple[str, List[Dict[str, str]]]:
    """
    Detecta e redige segredos no conteúdo.
    Retorna (conteúdo redigido, lista de padrões detectados com tipos).
    """
    if not content:
        return content, []
    
    redactions = []
    redacted_content = content
    
    # Padrões de detecção e redaction (ordem importa - mais específicos primeiro)
    patterns = [
        # Chaves privadas PEM (deve vir primeiro para não ser confundido)
        (r'(-----BEGIN\s+.*PRIVATE\s+KEY-----[\s\S]*?-----END\s+.*PRIVATE\s+KEY-----)', "PRIVATE_KEY", False),
        # Service account JSON (private_key field)
        (r'("private_key"\s*:\s*")([^"]+)(")', "SERVICE_ACCOUNT_KEY", True),
        # OpenAI keys
        (r'(sk-[a-zA-Z0-9]{20,})', "OPENAI_KEY", False),
        # Google API keys
        (r'(AIza[0-9A-Za-z_-]{35})', "GOOGLE_API_KEY", False),
        # JWT tokens (eyJ...)
        (r'(eyJ[A-Za-z0-9_-]{20,}\.[A-Za-z0-9_-]{20,}\.[A-Za-z0-9_-]{20,})', "JWT_TOKEN", False),
        # AWS keys
        (r'(AKIA[0-9A-Z]{16})', "AWS_ACCESS_KEY", False),
        (r'(aws_secret_access_key\s*[:=]\s*["\']?)([a-zA-Z0-9/+=]{20,})', "AWS_SECRET_KEY", True),
        # Azure
        (r'(azure_client_secret\s*[:=]\s*["\']?)([a-zA-Z0-9_-]{20,})', "AZURE_CLIENT_SECRET", True),
        # Senhas e tokens (case-insensitive)
        (r'(password\s*[:=]\s*["\']?)([^\s"\'\n]{8,})', "PASSWORD", True),
        (r'(mysql_password\s*[:=]\s*["\']?)([^\s"\'\n]{8,})', "MYSQL_PASSWORD", True),
        (r'(secret\s*[:=]\s*["\']?)([^\s"\'\n]{8,})', "SECRET", True),
        (r'(token\s*[:=]\s*["\']?)([^\s"\'\n]{8,})', "TOKEN", True),
        (r'(api_key\s*[:=]\s*["\']?)([^\s"\'\n]{8,})', "API_KEY", True),
        # Bearer tokens
        (r'(Bearer\s+)([a-zA-Z0-9_-]{40,})', "BEARER_TOKEN", True),
    ]
    
    # Processar padrões em ordem reversa para manter índices corretos
    for pattern, pattern_type, has_groups in reversed(patterns):
        matches = list(re.finditer(pattern, redacted_content, re.IGNORECASE | re.MULTILINE | re.DOTALL))
        if matches:
            redactions.append({
                "pattern": pattern_type,
                "count": len(matches)
            })
            # Redigir cada match (processar de trás para frente para manter índices)
            for match in reversed(matches):
                start, end = match.span()
                if has_groups and len(match.groups()) >= 2:
                    # Padrão com grupos (ex: "password=" + valor)
                    # Manter o prefixo, redigir o valor
                    prefix = match.group(1)
                    redacted_value = f"REDACTED:{pattern_type}"
                    replacement = prefix + redacted_value
                    if len(match.groups()) >= 3:
                        # Tem sufixo também (ex: JSON com aspas)
                        suffix = match.group(3)
                        replacement = prefix + redacted_value + suffix
                else:
                    # Padrão simples, substituir tudo
                    replacement = f"REDACTED:{pattern_type}"
                
                redacted_content = (
                    redacted_content[:start] +
                    replacement +
                    redacted_content[end:]
                )
    
    return redacted_content, redactions

def should_include(path: str, root: str, exclude_basenames: Set[str]) -> bool:
    """
    Decide se um arquivo deve ser incluído no MD.
    CHAMAR should_exclude() PRIMEIRO antes de qualquer outra verificação.
    """
    # 1. PRIMEIRO: Verificar exclusão por segurança (decisão centralizada)
    if should_exclude(path):
        return False
    
    # 2. Nunca incluir .git (diretórios ou arquivos com ".git" no nome)
    if path_has_git(path):
        return False
    
    # 3. Não incluir o próprio arquivo de saída (ou variantes)
    if os.path.basename(path).lower() in exclude_basenames:
        return False
    
    # 4. Verificar extensões binárias
    ext = os.path.splitext(path.lower())[1]
    if ext in EXCLUDE_EXTS:
        return False
    
    # 5. Verificar se é binário (última verificação, mais custosa)
    abs_path = os.path.join(root, path)
    return not is_probably_binary(abs_path)

def read_text(abs_path: str) -> Optional[str]:
    try:
        with open(abs_path, "r", encoding="utf-8", errors="replace") as f:
            return f.read()
    except Exception:
        return None

def get_git_commit(root: str) -> Optional[str]:
    if not is_git_repo(root) or not have_cmd("git"):
        return None
    try:
        out = subprocess.check_output(
            ["git", "-C", root, "rev-parse", "--short", "HEAD"],
            stderr=subprocess.DEVNULL,
        )
        return out.decode().strip()
    except Exception:
        return None

def bytes_len(s: str) -> int:
    return len(s.encode("utf-8", errors="replace"))

# ---------- Project Intelligence Functions ----------
def render_tree(root: str, max_depth: int = 4, max_lines: int = 400) -> str:
    """Gera uma representação em árvore do diretório, limitada por profundidade e linhas."""
    lines = []
    root_abs = os.path.abspath(root)
    
    def walk_tree(current_dir: str, prefix: str = "", depth: int = 0, is_last: bool = True):
        if depth > max_depth or len(lines) >= max_lines:
            return
        
        try:
            items = []
            for item in sorted(os.listdir(current_dir)):
                item_path = os.path.join(current_dir, item)
                # Pular .git e dependências
                if item.startswith(".git") or is_dependency_dir(item, item_path):
                    continue
                if os.path.isdir(item_path) or os.path.isfile(item_path):
                    items.append((item, os.path.isdir(item_path)))
            
            for idx, (item, is_dir) in enumerate(items):
                if len(lines) >= max_lines:
                    lines.append(f"{prefix}... (truncated)")
                    return
                
                is_last_item = (idx == len(items) - 1)
                connector = "└── " if is_last_item else "├── "
                lines.append(f"{prefix}{connector}{item}{'/' if is_dir else ''}")
                
                if is_dir and depth < max_depth:
                    extension = "    " if is_last_item else "│   "
                    walk_tree(
                        os.path.join(current_dir, item),
                        prefix + extension,
                        depth + 1,
                        is_last_item
                    )
        except (OSError, PermissionError):
            pass
    
    walk_tree(root_abs)
    if len(lines) >= max_lines:
        lines.append("... (tree truncated at max_lines)")
    return "\n".join(lines) if lines else "(empty)"

def detect_stack(root: str, file_list: List[str]) -> Dict[str, Any]:
    """Detecta stack tecnológica baseado em arquivos presentes."""
    stack = {"languages": [], "frameworks": [], "infra": [], "signals": []}
    file_set = {f.lower() for f in file_list}
    basenames = {os.path.basename(f).lower() for f in file_list}
    
    # Python
    if any("pyproject.toml" in f or "requirements.txt" in f or "poetry.lock" in f or "setup.py" in f for f in file_list):
        stack["languages"].append("Python")
        if any("fastapi" in f or "fastapi" in str(file_set) for f in file_list):
            stack["frameworks"].append("FastAPI")
        if any("flask" in f or "flask" in str(file_set) for f in file_list):
            stack["frameworks"].append("Flask")
        if any("django" in f for f in file_list):
            stack["frameworks"].append("Django")
    
    # Node.js
    if "package.json" in basenames:
        stack["languages"].append("JavaScript/TypeScript")
        if any("vite.config" in f for f in file_list):
            stack["frameworks"].append("Vite")
        if any("next.config" in f for f in file_list):
            stack["frameworks"].append("Next.js")
        if any("express" in f for f in file_list):
            stack["frameworks"].append("Express")
    
    # Go
    if "go.mod" in basenames:
        stack["languages"].append("Go")
        if any("fiber" in f or "gin" in f for f in file_list):
            stack["frameworks"].append("Go Web Framework")
    
    # Infra
    if "dockerfile" in basenames or any("dockerfile" in f.lower() for f in file_list):
        stack["infra"].append("Docker")
    if "docker-compose.yml" in basenames or "docker-compose.yaml" in basenames:
        stack["infra"].append("Docker Compose")
    if any(".github/workflows" in f for f in file_list):
        stack["infra"].append("GitHub Actions")
    if any("azure-pipelines" in f or ".azure" in f for f in file_list):
        stack["infra"].append("Azure Pipelines")
    if any("terraform" in f for f in file_list):
        stack["infra"].append("Terraform")
    if any("helm" in f for f in file_list):
        stack["infra"].append("Helm")
    
    return stack

def extract_commands(root: str) -> Dict[str, List[str]]:
    """Extrai comandos úteis de Makefile, package.json, pyproject.toml, docker-compose."""
    commands = {"make": [], "npm": [], "poetry": [], "docker_compose": [], "workflows": []}
    
    # Makefile
    makefile_path = os.path.join(root, "Makefile")
    if os.path.exists(makefile_path):
        try:
            with open(makefile_path, "r", encoding="utf-8", errors="replace") as f:
                content = f.read()
                # Regex simples para targets
                targets = re.findall(r'^([a-zA-Z0-9_-]+):', content, re.MULTILINE)
                commands["make"] = [t for t in targets if not t.startswith(".")][:20]
        except Exception:
            pass
    
    # package.json
    pkg_path = os.path.join(root, "package.json")
    if os.path.exists(pkg_path):
        try:
            with open(pkg_path, "r", encoding="utf-8", errors="replace") as f:
                data = json.load(f)
                if "scripts" in data:
                    commands["npm"] = list(data["scripts"].keys())[:20]
        except Exception:
            pass
    
    # pyproject.toml (poetry/uv)
    pyproject_path = os.path.join(root, "pyproject.toml")
    if os.path.exists(pyproject_path):
        try:
            with open(pyproject_path, "r", encoding="utf-8", errors="replace") as f:
                content = f.read()
                if "[tool.poetry.scripts]" in content or "[tool.poetry]" in content:
                    commands["poetry"].append("poetry install")
                    commands["poetry"].append("poetry run pytest")
        except Exception:
            pass
    
    # docker-compose.yml
    compose_paths = [
        os.path.join(root, "docker-compose.yml"),
        os.path.join(root, "docker-compose.yaml"),
    ]
    for compose_path in compose_paths:
        if os.path.exists(compose_path):
            try:
                with open(compose_path, "r", encoding="utf-8", errors="replace") as f:
                    content = f.read()
                    # Regex simples para serviços
                    services = re.findall(r'^\s+([a-zA-Z0-9_-]+):\s*$', content, re.MULTILINE)
                    # Filtrar apenas os que estão dentro de "services:"
                    in_services = False
                    found_services = []
                    for line in content.splitlines():
                        if "services:" in line.lower():
                            in_services = True
                            continue
                        if in_services and line.strip() and not line.startswith(" ") and ":" in line:
                            break
                        if in_services and re.match(r'^\s+[a-zA-Z0-9_-]+:\s*$', line):
                            found_services.append(line.strip().rstrip(":"))
                    commands["docker_compose"] = found_services[:20]
            except Exception:
                pass
    
    # GitHub Actions workflows
    workflows_dir = os.path.join(root, ".github", "workflows")
    if os.path.isdir(workflows_dir):
        try:
            for fname in os.listdir(workflows_dir):
                if fname.endswith((".yml", ".yaml")):
                    commands["workflows"].append(fname)
        except Exception:
            pass
    
    return commands

def extract_entrypoints(file_list: List[str]) -> List[str]:
    """Detecta entrypoints prováveis do projeto."""
    entrypoints = []
    common_names = {
        "app.py", "main.py", "server.py", "index.py", "__main__.py",
        "main.go", "main.ts", "main.js", "index.ts", "index.js",
        "src/main.ts", "src/index.ts", "src/main.js", "src/index.js",
    }
    for f in file_list:
        basename = os.path.basename(f).lower()
        if basename in common_names or f.lower() in [n.lower() for n in common_names]:
            entrypoints.append(f)
    return sorted(entrypoints)[:10]

def extract_env_vars(root: str, selected_files: List[str]) -> Dict[str, Dict[str, Any]]:
    """
    Extrai nomes de variáveis de ambiente (SEM VALORES) do código.
    CRÍTICO: NUNCA inclui valores de env vars, apenas nomes e onde aparecem.
    """
    env_vars: Dict[str, Dict[str, Any]] = {}
    
    # Padrões de regex para diferentes linguagens (captura apenas o nome)
    patterns = [
        (r'os\.getenv\(["\']([^"\']+)["\']', "Python"),
        (r'os\.environ\[["\']([^"\']+)["\']', "Python"),
        (r'process\.env\.([A-Z_][A-Z0-9_]*)', "JavaScript"),
        (r'process\.env\[["\']([^"\']+)["\']', "JavaScript"),
        (r'\$\{([A-Z_][A-Z0-9_]*)\}', "YAML/Shell"),
        (r'\$([A-Z_][A-Z0-9_]*)', "Shell"),
    ]
    
    # Primeiro, tentar .env.example (apenas nomes, sem valores)
    env_example_paths = [
        os.path.join(root, ".env.example"),
        os.path.join(root, ".env.sample"),
        os.path.join(root, "env.example"),
    ]
    for env_path in env_example_paths:
        # Verificar se não foi excluído
        rel_env_path = os.path.relpath(env_path, root).replace("\\", "/")
        if should_exclude(rel_env_path):
            continue
        if os.path.exists(env_path):
            try:
                with open(env_path, "r", encoding="utf-8", errors="replace") as f:
                    for line in f:
                        line = line.strip()
                        if line and not line.startswith("#") and "=" in line:
                            # Extrair apenas o nome (antes do =), ignorar valor
                            var_name = line.split("=")[0].strip()
                            if var_name and var_name.replace("_", "").isalnum():
                                if var_name not in env_vars:
                                    env_vars[var_name] = {"count": 0, "samples": []}
                                env_vars[var_name]["count"] += 1
                                if len(env_vars[var_name]["samples"]) < 3:
                                    env_vars[var_name]["samples"].append(rel_env_path)
            except Exception:
                pass
    
    # Varredura em arquivos de código (apenas nomes, nunca valores)
    for rel_path in selected_files[:500]:  # Limitar para performance
        # Double-check: não processar arquivos excluídos
        if should_exclude(rel_path):
            continue
        abs_path = os.path.join(root, rel_path)
        if not os.path.isfile(abs_path):
            continue
        ext = os.path.splitext(rel_path)[1].lower()
        if ext not in {".py", ".js", ".ts", ".jsx", ".tsx", ".sh", ".yaml", ".yml"}:
            continue
        
        try:
            with open(abs_path, "r", encoding="utf-8", errors="replace") as f:
                content = f.read()
                for pattern, lang in patterns:
                    matches = re.finditer(pattern, content)
                    for match in matches:
                        var_name = match.group(1)  # Apenas o nome, nunca o valor
                        if var_name not in env_vars:
                            env_vars[var_name] = {"count": 0, "samples": []}
                        env_vars[var_name]["count"] += 1
                        if len(env_vars[var_name]["samples"]) < 3 and rel_path not in env_vars[var_name]["samples"]:
                            env_vars[var_name]["samples"].append(rel_path)
        except Exception:
            continue
    
    return env_vars

def extract_api_routes(selected_files: List[str], root: str) -> List[Dict[str, str]]:
    """Extrai rotas de API usando heurísticas para FastAPI, Express, etc."""
    routes = []
    
    # Padrões FastAPI
    fastapi_pattern = re.compile(r'@(app|router)\.(get|post|put|delete|patch|head|options)\s*\(\s*["\']([^"\']+)["\']')
    
    # Padrões Express
    express_pattern = re.compile(r'(app|router)\.(get|post|put|delete|patch|head|options)\s*\(\s*["\']([^"\']+)["\']')
    
    for rel_path in selected_files:
        if not rel_path.endswith((".py", ".js", ".ts")):
            continue
        abs_path = os.path.join(root, rel_path)
        try:
            with open(abs_path, "r", encoding="utf-8", errors="replace") as f:
                content = f.read()
                # FastAPI
                for match in fastapi_pattern.finditer(content):
                    method = match.group(2).upper()
                    path = match.group(3)
                    routes.append({"method": method, "path": path, "file": rel_path})
                # Express
                for match in express_pattern.finditer(content):
                    method = match.group(2).upper()
                    path = match.group(3)
                    routes.append({"method": method, "path": path, "file": rel_path})
        except Exception:
            continue
    
    return routes[:100]  # Limitar

def scan_signals(selected_files: List[str], root: str) -> Dict[str, List[str]]:
    """Escaneia sinais de RAG/LLM e observabilidade."""
    signals = {"rag_llm": [], "observability": []}
    
    rag_keywords = [
        "langchain", "llama_index", "openai", "anthropic", "qdrant", "chroma",
        "pinecone", "embeddings", "vector", "retriever", "llm", "rag"
    ]
    obs_keywords = [
        "opentelemetry", "prometheus", "sentry", "loguru", "structlog",
        "datadog", "newrelic", "grafana", "jaeger", "zipkin"
    ]
    
    for rel_path in selected_files:
        abs_path = os.path.join(root, rel_path)
        if not os.path.isfile(abs_path):
            continue
        try:
            with open(abs_path, "r", encoding="utf-8", errors="replace") as f:
                content = f.read().lower()
                for keyword in rag_keywords:
                    if keyword in content and rel_path not in signals["rag_llm"]:
                        signals["rag_llm"].append(rel_path)
                        break
                for keyword in obs_keywords:
                    if keyword in content and rel_path not in signals["observability"]:
                        signals["observability"].append(rel_path)
                        break
        except Exception:
            continue
    
    return signals

def find_env_files_in_filesystem(root: str) -> List[Dict[str, Any]]:
    """
    Procura arquivos .env* no filesystem real (não só na lista de arquivos).
    Retorna lista com path e se foi excluded.
    """
    env_files = []
    
    def walk_for_env(current_dir: str, depth: int = 0, max_depth: int = 10):
        if depth > max_depth:
            return
        try:
            for item in os.listdir(current_dir):
                item_path = os.path.join(current_dir, item)
                # Pular .git e dependências
                if item.startswith(".git") or is_dependency_dir(item, item_path):
                    continue
                
                if os.path.isfile(item_path):
                    basename_lower = item.lower()
                    if basename_lower.startswith(".env"):
                        rel_path = os.path.relpath(item_path, root)
                        rel_path_norm = rel_path.replace("\\", "/")
                        is_excluded = should_exclude(rel_path_norm, item)
                        env_files.append({
                            "path": rel_path_norm,
                            "excluded": is_excluded
                        })
                elif os.path.isdir(item_path):
                    walk_for_env(item_path, depth + 1, max_depth)
        except (OSError, PermissionError):
            pass
    
    walk_for_env(root)
    return env_files

def scan_smells(root: str, selected_files: List[str], all_files: List[str]) -> Dict[str, Any]:
    """Escaneia smells e gaps: TODOs, testes, .env real (filesystem + lista), maiores arquivos."""
    smells = {
        "todos": [],
        "tests_present": False,
        "tests_count": 0,
        "env_files": [],  # Lista de dicts com path e excluded
        "largest_files": []
    }
    
    todo_pattern = re.compile(r'\b(TODO|FIXME|HACK|XXX|NOTE|BUG)\b', re.IGNORECASE)
    todo_counts: Dict[str, int] = {}
    
    file_sizes: List[Tuple[str, int]] = []
    
    for rel_path in selected_files:
        abs_path = os.path.join(root, rel_path)
        if not os.path.isfile(abs_path):
            continue
        
        # Tamanho do arquivo
        try:
            size = os.path.getsize(abs_path)
            file_sizes.append((rel_path, size))
        except Exception:
            pass
        
        # TODOs
        try:
            with open(abs_path, "r", encoding="utf-8", errors="replace") as f:
                content = f.read()
                matches = len(todo_pattern.findall(content))
                if matches > 0:
                    todo_counts[rel_path] = matches
        except Exception:
            pass
        
        # Testes
        if "test" in rel_path.lower() or "spec" in rel_path.lower():
            smells["tests_present"] = True
            if rel_path.endswith((".py", ".js", ".ts", ".go")):
                smells["tests_count"] += 1
    
    # Top 10 TODOs
    smells["todos"] = sorted(todo_counts.items(), key=lambda x: x[1], reverse=True)[:10]
    
    # .env: verificar filesystem real E lista de arquivos
    env_from_filesystem = find_env_files_in_filesystem(root)
    # Também verificar na lista de arquivos (pode ter .env que não está no filesystem ainda)
    for rel_path in all_files:
        basename = os.path.basename(rel_path).lower()
        if basename.startswith(".env"):
            rel_path_norm = rel_path.replace("\\", "/")
            is_excluded = should_exclude(rel_path_norm, basename)
            # Evitar duplicatas
            if not any(e["path"] == rel_path_norm for e in env_from_filesystem):
                env_from_filesystem.append({
                    "path": rel_path_norm,
                    "excluded": is_excluded
                })
    
    smells["env_files"] = env_from_filesystem
    
    # Top 10 maiores arquivos
    smells["largest_files"] = sorted(file_sizes, key=lambda x: x[1], reverse=True)[:10]
    
    return smells

def smart_extract(rel_path: str, content: str, lang: str, smart_truncate_bytes: int) -> str:
    """Extrai conteúdo inteligente de arquivos grandes: header, assinaturas, footer."""
    content_bytes = len(content.encode("utf-8"))
    if content_bytes <= smart_truncate_bytes:
        return content
    
    lines = content.splitlines()
    header_lines = 120
    footer_lines = 80
    
    # Header
    header = "\n".join(lines[:header_lines])
    
    # Assinaturas (def/class/import em Python; export/function/class em TS/JS; func/type em Go)
    signatures = []
    signature_patterns = {
        "python": re.compile(r'^(def |class |import |from )', re.MULTILINE),
        "ts": re.compile(r'^(export |function |class |import )', re.MULTILINE),
        "js": re.compile(r'^(export |function |class |import |const |let )', re.MULTILINE),
        "go": re.compile(r'^(func |type |import )', re.MULTILINE),
    }
    
    pattern = signature_patterns.get(lang, None)
    if pattern:
        for match in pattern.finditer(content):
            line_num = content[:match.start()].count("\n")
            line = lines[line_num] if line_num < len(lines) else ""
            if line.strip() and line not in signatures:
                signatures.append(line)
                if len(signatures) >= 50:
                    break
    
    # Footer
    footer = "\n".join(lines[-footer_lines:]) if len(lines) > footer_lines else ""
    
    # Montar resultado
    parts = [header]
    if signatures:
        parts.append("\n// ... signatures ...\n")
        parts.append("\n".join(signatures[:50]))
    parts.append("\n\n[TRUNCATED: smart mode - showing header, signatures, and footer]\n\n")
    if footer:
        parts.append(footer)
    
    return "\n".join(parts)

# ---------- Core ----------
def build_file_list(root: str) -> List[str]:
    """
    Constrói lista de arquivos do repositório.
    Prioridade:
    1. git ls-files --cached --others --exclude-standard (respeita .gitignore)
    2. pathspec lendo .gitignore (se disponível)
    3. filesystem direto (fallback) — sem git/pathspec não dá para respeitar .gitignore 100%

    Objetivo: considerar "todos os arquivos" do projeto, exceto os ignorados pelo `.gitignore`,
    mantendo apenas uma camada mínima de segurança via should_exclude().
    """
    files = run_git_lsfiles(root)
    if files is not None and len(files) > 0:
        return sorted(files)

    # Tentar pathspec (respeita .gitignore)
    ps = try_pathspec_iter(root)
    if ps is not None:
        ps_list = list(ps)
        if len(ps_list) > 0:
            return sorted(ps_list)
    
    # Fallback: filesystem direto (inclui tudo, exceto `.git*`)
    return sorted(list(list_all_files_fallback(root)))

def prioritize_files_for_smart(files: List[str]) -> List[str]:
    """Prioriza arquivos para modo SMART: docs primeiro, depois código importante, depois resto."""
    priority_patterns = [
        # Prioridade 1: Documentação
        (lambda f: any(f.lower().startswith(p) for p in ["readme", "docs/", "domain.md", "cursor_rules.md"]), 1),
        # Prioridade 2: Configuração do projeto
        (lambda f: any(f.lower().endswith(p) for p in ["pyproject.toml", "requirements.txt", "package.json", "docker-compose.yml", "docker-compose.yaml", "makefile"]), 2),
        # Prioridade 3: Entrypoints e código principal
        (lambda f: any(f.lower().endswith(p) for p in ["main.py", "app.py", "server.py", "index.py", "main.go", "main.ts", "main.js", "index.ts", "index.js"]), 3),
        (lambda f: "/api/" in f.lower() or "/routes/" in f.lower() or "/routers/" in f.lower() or "/controllers/" in f.lower(), 3),
        # Prioridade 4: Models, schemas, entities
        (lambda f: "/models/" in f.lower() or "/entities/" in f.lower() or "/schemas/" in f.lower(), 4),
        (lambda f: "/migrations/" in f.lower(), 4),
        # Prioridade 5: Resto
        (lambda f: True, 5),
    ]
    
    prioritized = {1: [], 2: [], 3: [], 4: [], 5: []}
    seen = set()
    
    for f in files:
        if f in seen:
            continue
        for pattern_func, priority in priority_patterns:
            if pattern_func(f):
                prioritized[priority].append(f)
                seen.add(f)
                break
    
    result = []
    for priority in sorted(prioritized.keys()):
        result.extend(sorted(prioritized[priority]))
    
    return result

def safety_gate_scan(md_content: str) -> Tuple[str, List[Dict[str, Any]]]:
    """
    Safety Gate: escaneia o MD final gerado procurando por segredos.
    Se encontrar, redige e retorna (conteúdo sanitizado, lista de findings).
    
    CRÍTICO: Usa regex específicos para formatos reais de segredos, evitando falsos positivos
    em comentários de documentação.
    """
    findings = []
    safe_content = md_content
    lines = safe_content.splitlines()
    
    def is_comment_line(line_num: int) -> bool:
        """Verifica se a linha é um comentário (heurística simples)."""
        if line_num < 1 or line_num > len(lines):
            return False
        line = lines[line_num - 1].strip()
        # Ignorar linhas que são claramente comentários
        return line.startswith("#") or line.startswith("//") or line.startswith("--")
    
    def is_placeholder_value(value: str) -> bool:
        """Verifica se o valor é um placeholder/documentação, não um segredo real."""
        value_lower = value.lower()
        # Ignorar valores que são claramente placeholders
        placeholder_patterns = [
            "redacted:",
            "example",
            "placeholder",
            "xxx",
            "your_",
            "secret123",  # Exemplo comum em docs
            "senha123",   # Exemplo comum em docs
            "abc123",     # Exemplo comum
            "test",
            "demo",
        ]
        return any(ph in value_lower for ph in placeholder_patterns)
    
    # Padrões críticos que NUNCA devem aparecer no MD
    # ORDEM: mais específicos primeiro, genéricos por último
    critical_patterns = [
        # 1. Chaves privadas PEM (formato específico)
        (r'(-----BEGIN\s+.*PRIVATE\s+KEY-----[\s\S]*?-----END\s+.*PRIVATE\s+KEY-----)', "PRIVATE_KEY", False),
        # 2. OpenAI keys (formato específico: sk-...)
        (r'(sk-[a-zA-Z0-9]{20,})', "OPENAI_KEY", False),
        # 3. Google API keys (formato específico: AIza...)
        (r'(AIza[0-9A-Za-z_-]{35})', "GOOGLE_API_KEY", False),
        # 4. JWT tokens (formato específico: eyJ...)
        (r'(eyJ[A-Za-z0-9_-]{20,}\.[A-Za-z0-9_-]{20,}\.[A-Za-z0-9_-]{20,})', "JWT_TOKEN", False),
        # 5. AWS keys (formato específico: AKIA...)
        (r'(AKIA[0-9A-Z]{16})', "AWS_ACCESS_KEY", False),
        # 6. Service account JSON (formato específico)
        (r'("type"\s*:\s*"service_account"[\s\S]{0,500}?"private_key"\s*:\s*")([^"]+)(")', "SERVICE_ACCOUNT_KEY", True),
        # 7. Senhas e secrets genéricos (apenas se não for comentário)
        # PASSWORD: manter genérico mas verificar contexto
        (r'(password\s*[:=]\s*["\']?)([^\s"\'\n]{12,})', "PASSWORD", True),
        (r'(mysql_password\s*[:=]\s*["\']?)([^\s"\'\n]{12,})', "MYSQL_PASSWORD", True),
        (r'(secret\s*[:=]\s*["\']?)([^\s"\'\n]{12,})', "SECRET", True),
        # 8. TOKEN: apenas se for formato JWT ou Bearer (já coberto acima, mas manter genérico para outros casos)
        (r'(token\s*[:=]\s*["\']?)([a-zA-Z0-9_-]{40,})', "TOKEN", True),
        # 9. API_KEY: apenas se for formato específico (já coberto acima, mas manter para outros formatos)
        (r'(api_key\s*[:=]\s*["\']?)([a-zA-Z0-9_-]{32,})', "API_KEY", True),
    ]
    
    for pattern, pattern_type, check_comment in critical_patterns:
        matches = list(re.finditer(pattern, safe_content, re.IGNORECASE | re.MULTILINE | re.DOTALL))
        if matches:
            for match in matches:
                start, end = match.span()
                line_num = safe_content[:start].count("\n") + 1
                
                # Ignorar se for comentário (apenas para padrões genéricos)
                if check_comment and is_comment_line(line_num):
                    continue
                
                # Ignorar se o valor for um placeholder/documentação
                if check_comment and len(match.groups()) >= 2:
                    value = match.group(2) if len(match.groups()) >= 2 else ""
                    if is_placeholder_value(value):
                        continue
                
                # Redigir
                if len(match.groups()) >= 2:
                    prefix = match.group(1)
                    replacement = prefix + f"REDACTED:{pattern_type}"
                    if len(match.groups()) >= 3:
                        suffix = match.group(3)
                        replacement = prefix + f"REDACTED:{pattern_type}" + suffix
                else:
                    replacement = f"REDACTED:{pattern_type}"
                
                safe_content = safe_content[:start] + replacement + safe_content[end:]
                
                findings.append({
                    "pattern": pattern_type,
                    "line": line_num,
                    "action": "redacted"
                })
    
    return safe_content, findings

def concat_repo(root: str, out_path: str, exclude_basenames: Set[str]) -> Tuple[int, int, bool]:
    """
    Concatena arquivos do repositório em um MD.
    Retorna (included_count, considered_count, safety_gate_failed)
    """
    files = build_file_list(root)
    
    # PRIMEIRO: Filtrar usando should_exclude() antes de qualquer processamento
    selected = []
    excluded_by_security = []
    for p in files:
        if should_exclude(p):
            excluded_by_security.append(p)
        elif should_include(p, root, exclude_basenames):
            selected.append(p)
    
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    commit = get_git_commit(root)
    mode = CONCAT_MODE if CONCAT_MODE in ("full", "smart") else "smart"
    
    # Estatísticas de segurança
    security_stats = {
        "excluded_by_filename": len(excluded_by_security),
        "excluded_files": excluded_by_security[:20],  # Limitar para não poluir
        "redacted_files": [],
        "redaction_patterns": {}
    }
    
    # Priorizar arquivos no modo SMART
    if mode == "smart":
        selected = prioritize_files_for_smart(selected)
    else:
        selected.sort()
    
    # Coletar metadados dos arquivos (APENAS se não foi excluded)
    file_metadata: List[Dict[str, Any]] = []
    for rel in selected:
        # Garantir que não foi excluded (double-check)
        if should_exclude(rel):
            continue
        abs_path = os.path.join(root, rel)
        try:
            stat = os.stat(abs_path)
            file_metadata.append({
                "path": rel,
                "size": stat.st_size,
                "mtime": datetime.fromtimestamp(stat.st_mtime).isoformat(),
                "lang": lang_for(rel)
            })
        except Exception:
            file_metadata.append({
                "path": rel,
                "size": 0,
                "mtime": "",
                "lang": lang_for(rel)
            })
    
    # Project Intelligence
    print("[INFO] Analisando projeto...")
    stack = detect_stack(root, selected)
    commands = extract_commands(root)
    entrypoints = extract_entrypoints(selected)
    env_vars = extract_env_vars(root, selected)
    api_routes = extract_api_routes(selected, root)
    signals = scan_signals(selected, root)
    smells = scan_smells(root, selected, files)  # Passar all_files para detectar .env em qualquer lugar
    tree = render_tree(root, max_depth=4, max_lines=400)
    
    # Contar linguagens por extensão
    lang_counts: Dict[str, int] = {}
    for rel in selected:
        lang = lang_for(rel)
        if lang:
            lang_counts[lang] = lang_counts.get(lang, 0) + 1
    
    # Nome do repo (basename do ROOT)
    repo_name = os.path.basename(os.path.abspath(root))
    
    # Construir seção de Project Intelligence
    intel_lines = [
        "# Project Intelligence",
        "",
        f"## 📦 Repository: {repo_name}",
        f"- **Root**: `{os.path.abspath(root)}`",
        f"- **Git commit**: {commit if commit else '(n/a)'}",
        f"- **Generated at**: {now}",
        "",
        "## 📁 Repository Tree",
        "",
        "```",
        tree,
        "```",
        "",
        "## 🛠️ Stack Detected",
        "",
    ]
    
    if stack["languages"]:
        intel_lines.append(f"- **Languages**: {', '.join(stack['languages'])}")
    if stack["frameworks"]:
        intel_lines.append(f"- **Frameworks**: {', '.join(stack['frameworks'])}")
    if stack["infra"]:
        intel_lines.append(f"- **Infrastructure**: {', '.join(stack['infra'])}")
    if not stack["languages"] and not stack["frameworks"]:
        intel_lines.append("- *(n/a)*")
    
    # Linguagens por extensão
    if lang_counts:
        intel_lines.append("")
        intel_lines.append("### Languages by file count")
        sorted_langs = sorted(lang_counts.items(), key=lambda x: x[1], reverse=True)
        for lang, count in sorted_langs[:10]:
            intel_lines.append(f"- **{lang}**: {count} files")
    
    # Security Report (será atualizado após processar arquivos)
    security_report_placeholder = "<<SECURITY_REPORT_PLACEHOLDER>>"
    intel_lines.extend([
        "",
        "## 🔐 Security Report",
        "",
        security_report_placeholder,
        "",
        "## 🚀 How to Run",
        "",
    ])
    
    if commands["make"]:
        intel_lines.append("### Makefile Targets")
        for target in commands["make"]:
            intel_lines.append(f"- `make {target}`")
        intel_lines.append("")
    
    if commands["npm"]:
        intel_lines.append("### npm scripts")
        for script in commands["npm"]:
            intel_lines.append(f"- `npm run {script}`")
        intel_lines.append("")
    
    if commands["poetry"]:
        intel_lines.append("### Poetry commands")
        for cmd in commands["poetry"]:
            intel_lines.append(f"- `{cmd}`")
        intel_lines.append("")
    
    if commands["docker_compose"]:
        intel_lines.append("### Docker Compose services")
        for svc in commands["docker_compose"]:
            intel_lines.append(f"- `docker-compose up {svc}`")
        intel_lines.append("")
    
    if commands["workflows"]:
        intel_lines.append("### GitHub Actions workflows")
        for wf in commands["workflows"]:
            intel_lines.append(f"- `.github/workflows/{wf}`")
        intel_lines.append("")
    
    if not any(commands.values()):
        intel_lines.append("*(n/a)*")
        intel_lines.append("")
    
    intel_lines.extend([
        "## 🎯 Entrypoints",
        "",
    ])
    if entrypoints:
        for ep in entrypoints:
            intel_lines.append(f"- `{ep}`")
    else:
        intel_lines.append("*(n/a)*")
    intel_lines.append("")
    
    intel_lines.extend([
        "## 🔐 Environment Variables (names only)",
        "",
    ])
    if env_vars:
        sorted_vars = sorted(env_vars.items(), key=lambda x: x[1]["count"], reverse=True)
        for var_name, info in sorted_vars[:50]:
            samples_str = ", ".join(info["samples"][:3])
            intel_lines.append(f"- `{var_name}` (appears {info['count']}x) - {samples_str}")
    else:
        intel_lines.append("*(n/a)*")
    intel_lines.append("")
    
    intel_lines.extend([
        "## 🌐 API Surface",
        "",
    ])
    if api_routes:
        for route in api_routes[:50]:
            intel_lines.append(f"- `{route['method']} {route['path']}` → `{route['file']}`")
    else:
        intel_lines.append("*(n/a)*")
    intel_lines.append("")
    
    intel_lines.extend([
        "## 🤖 RAG/LLM & Observability Signals",
        "",
    ])
    if signals["rag_llm"]:
        intel_lines.append("### RAG/LLM")
        for f in signals["rag_llm"][:10]:
            intel_lines.append(f"- `{f}`")
        intel_lines.append("")
    if signals["observability"]:
        intel_lines.append("### Observability")
        for f in signals["observability"][:10]:
            intel_lines.append(f"- `{f}`")
        intel_lines.append("")
    if not signals["rag_llm"] and not signals["observability"]:
        intel_lines.append("*(n/a)*")
        intel_lines.append("")
    
    intel_lines.extend([
        "## ⚠️ Smells / Gaps",
        "",
    ])
    if smells["todos"]:
        intel_lines.append("### Top TODOs/FIXMEs")
        for path, count in smells["todos"]:
            intel_lines.append(f"- `{path}`: {count} occurrences")
        intel_lines.append("")
    
    intel_lines.append(f"- **Tests present**: {'Yes' if smells['tests_present'] else 'No'} ({smells['tests_count']} test files)")
    if smells['env_files']:
        total_env = len(smells['env_files'])
        excluded_env = sum(1 for e in smells['env_files'] if e.get('excluded', False))
        included_env = total_env - excluded_env
        intel_lines.append(f"- **.env files found**: {total_env} file(s) detected")
        if excluded_env > 0:
            intel_lines.append(f"  - {excluded_env} excluded (security), {included_env} included")
        else:
            intel_lines.append(f"  - All {total_env} included")
        for env_info in smells['env_files'][:5]:
            status = "EXCLUDED" if env_info.get('excluded', False) else "included"
            intel_lines.append(f"  - `{env_info['path']}` ({status})")
    else:
        intel_lines.append("- **.env files found**: No .env files detected")
    intel_lines.append("")
    
    if smells["largest_files"]:
        intel_lines.append("### Largest files")
        for path, size in smells["largest_files"]:
            size_kb = size / 1024
            intel_lines.append(f"- `{path}`: {size_kb:.1f} KB")
        intel_lines.append("")
    
    intelligence_section = "\n".join(intel_lines)
    
    # TOC
    toc_lines = [
        "# Table of Contents",
        "",
        "- [Project Intelligence](#project-intelligence)",
        "- [File Index](#file-index)",
        "- [Files](#files)",
        "",
        "---",
        "",
    ]
    toc = "\n".join(toc_lines)
    
    # File Index
    file_index_lines = [
        "## File Index",
        "",
        "| # | Path | Size (bytes) | Modified | Language |",
        "|---|------|--------------|----------|----------|",
    ]
    for idx, meta in enumerate(file_metadata, 1):
        file_index_lines.append(
            f"| {idx} | `{meta['path']}` | {meta['size']} | {meta['mtime']} | {meta['lang'] or 'text'} |"
        )
    file_index = "\n".join(file_index_lines)
    
    # Header
    header = [
        "# Repository Snapshot (All text files)",
        f"- Root: `{os.path.abspath(root)}`",
        f"- Generated at: {now}",
        f"- Git commit: {commit if commit else '(n/a)'}",
        f"- Mode: {mode}",
        f"- Files included: {len(selected)} (max {MAX_FILE_BYTES} bytes per file, text-only heuristic)",
        "",
    ]
    
    # Files section
    files_header = [
        "---",
        "",
        "# Files",
        "",
    ]
    
    sections: List[str] = []
    total_bytes = bytes_len("\n".join(header + [toc, intelligence_section, file_index] + files_header))
    included = 0
    truncated_count = 0
    
    for idx, rel in enumerate(selected, start=1):
        if MAX_TOTAL_BYTES > 0 and total_bytes >= MAX_TOTAL_BYTES:
            sections.append(f"\n[OUTPUT TRUNCATED BY MAX_TOTAL_BYTES]\n")
            break
        
        # DOUBLE-CHECK: nunca processar arquivos excluded
        if should_exclude(rel):
            continue
        
        abs_path = os.path.join(root, rel)
        content = read_text(abs_path)
        if content is None:
            continue
        
        # Detectar e redigir segredos no conteúdo
        redacted_content, redactions = redact_secrets(content)
        is_redacted = len(redactions) > 0
        file_redactions = redactions  # Guardar para usar depois
        if is_redacted:
            content = redacted_content
            security_stats["redacted_files"].append(rel)
            # Contar padrões
            for redaction in redactions:
                pattern = redaction["pattern"]
                security_stats["redaction_patterns"][pattern] = (
                    security_stats["redaction_patterns"].get(pattern, 0) + redaction["count"]
                )
        
        # Aplicar modo smart se necessário (após redaction)
        lang = lang_for(rel)
        is_truncated = False
        if mode == "smart" and not is_redacted:
            original_size = len(content.encode("utf-8"))
            if original_size > SMART_TRUNCATE_BYTES:
                content = smart_extract(rel, content, lang, SMART_TRUNCATE_BYTES)
                is_truncated = True
                truncated_count += 1
        
        # Metadados do arquivo
        meta = next((m for m in file_metadata if m["path"] == rel), None)
        size_str = f"{meta['size']}" if meta else "?"
        mtime_str = meta["mtime"] if meta else "?"
        
        fence = choose_fence_for(content)
        comment_prefix = "#" if lang in {"python","bash","sh","yaml","toml","ini","sql","markdown","text","dotenv"} else "//"
        comment_lines = [
            f"{comment_prefix} FILE: {rel}",
            f"{comment_prefix} FULL: {os.path.abspath(abs_path)}",
            f"{comment_prefix} SIZE: {size_str} bytes",
            f"{comment_prefix} MTIME: {mtime_str}",
            f"{comment_prefix} NOTE: Concatenated snapshot for review",
        ]
        if is_redacted:
            patterns_found = ", ".join(set(r["pattern"] for r in file_redactions))
            comment_lines.append(f"{comment_prefix} SECURITY: Content redacted due to secret patterns: {patterns_found}")
        if is_truncated:
            comment_lines.append(f"{comment_prefix} TRUNCATED: smart mode applied")
        
        code_header = f"{fence}{lang}" if lang else fence
        code_block = (
            f"## [{idx}] {rel}\n\n"
            f"{code_header}\n"
            + "\n".join(comment_lines) + "\n"
            + content + "\n"
            f"{fence}\n"
        )
        
        block_bytes = bytes_len(code_block)
        if MAX_TOTAL_BYTES > 0 and total_bytes + block_bytes > MAX_TOTAL_BYTES:
            sections.append(f"\n[OUTPUT TRUNCATED BY MAX_TOTAL_BYTES]\n")
            break
        
        sections.append(code_block)
        total_bytes += block_bytes
        included += 1
    
    # Construir Security Report completo agora que temos todas as estatísticas
    security_report_lines = [
        f"- **Files excluded by filename/path**: {security_stats['excluded_by_filename']}",
    ]
    if security_stats['excluded_files']:
        security_report_lines.append("  - Sample excluded files:")
        for exc_file in security_stats['excluded_files'][:10]:
            security_report_lines.append(f"    - `{exc_file}`")
    
    security_report_lines.append(f"- **Files redacted by content**: {len(security_stats['redacted_files'])}")
    if security_stats['redacted_files']:
        security_report_lines.append("  - Redacted files:")
        for red_file in security_stats['redacted_files'][:10]:
            security_report_lines.append(f"    - `{red_file}`")
    
    if security_stats['redaction_patterns']:
        security_report_lines.append("  - Patterns detected:")
        for pattern, count in sorted(security_stats['redaction_patterns'].items(), key=lambda x: x[1], reverse=True):
            security_report_lines.append(f"    - `{pattern}`: {count} occurrences")
    
    security_report = "\n".join(security_report_lines)
    intelligence_section = intelligence_section.replace(security_report_placeholder, security_report)
    
    final_text = "\n".join(header + [toc, intelligence_section, file_index] + files_header + sections)
    
    # Safety Gate: escanear MD final por segredos
    print("[INFO] Executando Safety Gate...")
    safe_final_text, safety_findings = safety_gate_scan(final_text)
    safety_gate_failed = len(safety_findings) > 0
    
    if safety_gate_failed:
        # Listar tipos de padrões detectados (sem valores)
        pattern_types = sorted(set(f["pattern"] for f in safety_findings))
        print(f"[SECURITY] Safety Gate triggered! {len(safety_findings)} segredo(s) detectado(s)", file=sys.stderr)
        print(f"[SECURITY] Tipos detectados: {', '.join(pattern_types)}", file=sys.stderr)
        print(f"[ERRO] Safety Gate detectou {len(safety_findings)} segredo(s) no MD gerado!", file=sys.stderr)
        
        # Reescrever MD com conteúdo sanitizado
        final_text = safe_final_text
        
        # Gerar security_report.json
        security_report_path = os.path.splitext(out_path)[0] + "_security_report.json"
        security_report_data = {
            "generated_at": now,
            "root": os.path.abspath(root),
            "commit": commit,
            "safety_gate_findings": safety_findings,
            "action_taken": "MD reescrito com valores redigidos",
            "excluded_files": security_stats["excluded_files"],
            "redacted_files": security_stats["redacted_files"],
            "redaction_patterns": security_stats["redaction_patterns"]
        }
        try:
            with open(security_report_path, "w", encoding="utf-8") as f:
                json.dump(security_report_data, f, indent=2, ensure_ascii=False)
            print(f"[ERRO] Security report gerado: {security_report_path}", file=sys.stderr)
        except Exception as e:
            print(f"[ERRO] Falha ao gerar security report: {e}", file=sys.stderr)
    else:
        print("[OK] Safety Gate: nenhum segredo detectado no MD final")
    
    # Side-car JSON
    if CONCAT_SIDE_CAR_JSON:
        json_path = os.path.splitext(out_path)[0] + ".meta.json"
        json_data = {
            "root": os.path.abspath(root),
            "generated_at": now,
            "commit": commit,
            "mode": mode,
            "stack_detected": stack,
            "entrypoints": entrypoints,
            "commands": commands,
            "env_vars": {k: {"count": v["count"], "samples": v["samples"]} for k, v in env_vars.items()},
            "api_routes": api_routes[:50],
            "smells": {
                "todos": smells["todos"],
                "tests_present": smells["tests_present"],
                "tests_count": smells["tests_count"],
                "env_files": smells["env_files"],
                "largest_files": [{"path": p, "size": s} for p, s in smells["largest_files"]]
            },
            "security": {
                "excluded_by_filename": security_stats["excluded_by_filename"],
                "excluded_files": security_stats["excluded_files"],
                "redacted_files": security_stats["redacted_files"],
                "redaction_patterns": security_stats["redaction_patterns"]
            },
            "files_included": file_metadata,
            "signals": signals,
        }
        try:
            with open(json_path, "w", encoding="utf-8") as f:
                json.dump(json_data, f, indent=2, ensure_ascii=False)
            print(f"[INFO] Side-car JSON gerado: {json_path}")
        except Exception as e:
            print(f"[WARN] Falha ao gerar side-car JSON: {e}", file=sys.stderr)
    
    # Sobrescrita garantida
    try:
        if os.path.exists(out_path):
            os.remove(out_path)
    except Exception:
        pass
    
    os.makedirs(os.path.dirname(os.path.abspath(out_path)) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8", errors="replace") as f:
        f.write(final_text)
    
    if truncated_count > 0:
        print(f"[INFO] {truncated_count} arquivos truncados no modo smart")
    
    return included, len(selected), safety_gate_failed

def parse_roots_from_env(env_value: str) -> List[str]:
    if not env_value:
        return []
    raw = env_value.replace("|", "\n").replace(";", "\n").splitlines()
    roots = [p.strip().strip('"').strip("'") for p in raw if p.strip()]
    return roots

def resolve_projects() -> Tuple[List[str], bool]:
    cli_roots = [arg for arg in sys.argv[1:] if arg.strip()]
    if cli_roots:
        return cli_roots, True
    env_roots = parse_roots_from_env(CONCAT_ROOTS_ENV)
    if env_roots:
        return env_roots, True
    return [ROOT], False

def main():
    roots, is_multi = resolve_projects()

    if is_multi:
        print(f"[INFO] Projetos a processar ({len(roots)}):")
        for r in roots:
            print("  -", os.path.abspath(r))
        print(f"[INFO] Saída por projeto: <root>\\{CONCAT_OUT_BASENAME}\n")

        any_error = False
        for r in roots:
            if not os.path.isdir(r):
                print(f"[ERRO] ROOT não encontrado: {r}", file=sys.stderr)
                any_error = True
                continue
            out_path = os.path.join(r, CONCAT_OUT_BASENAME)
            exclude_basenames = {os.path.basename(out_path).lower()}
            included, considered, safety_failed = concat_repo(r, out_path, exclude_basenames)
            
            if safety_failed:
                print(f"[ERRO] Safety Gate falhou para {r}!", file=sys.stderr)
                any_error = True
            
            print(f"[OK] Gerado: {out_path}")
            print(f"     Arquivos considerados: {considered} | incluídos (texto): {included}\n")
        if any_error:
            # Se Safety Gate falhou, usar exit code 3 (segurança)
            # Caso contrário, exit code 2 (erro geral)
            sys.exit(3)

    else:
        r = roots[0]
        if not os.path.isdir(r):
            print(f"[ERRO] ROOT não encontrado: {r}", file=sys.stderr)
            sys.exit(2)
        out_path = OUT_PATH
        exclude_basenames = {os.path.basename(out_path).lower()}
        included, considered, safety_failed = concat_repo(r, out_path, exclude_basenames)
        
        if safety_failed:
            print(f"[ERRO] Safety Gate detectou segredos! Build falhou com exit code 3", file=sys.stderr)
            sys.exit(3)
        
        print(f"[OK] Gerado: {out_path}")
        print(f"Arquivos considerados (pós .gitignore): {considered} | incluídos (texto): {included}")

if __name__ == "__main__":
    main()

# ============================================================================
# QUICK SANITY TESTS (comentários para validação manual)
# ============================================================================
#
# Cenário 1: Repo com .git, script no root, sem env/args
#   - Colocar concat_repo_all_text.py na raiz do repo (onde tem .git)
#   - Executar: python concat_repo_all_text.py
#   - Esperado: [OK] e gera <repo>/repo_concat_all.md
#
# Cenário 2: Script em subpasta tools/, repo tem .git acima
#   - Colocar concat_repo_all_text.py em tools/concat_repo_all_text.py
#   - Executar: python tools/concat_repo_all_text.py
#   - Esperado: encontra .git acima e usa repo root, gera <repo>/repo_concat_all.md
#
# Cenário 3: Repo sem .git
#   - Executar script em diretório sem .git
#   - Esperado: usa pasta do script como ROOT, gera <script_dir>/repo_concat_all.md
#
# Cenário 4: Com CONCAT_ROOT e/ou CONCAT_OUT_PATH definidos
#   - Setar env vars: CONCAT_ROOT=C:\outro\repo CONCAT_OUT_PATH=C:\saida.md
#   - Executar: python concat_repo_all_text.py
#   - Esperado: usa valores das env vars (comportamento antigo mantido)
#
# ============================================================================
# SECURITY TESTS (validação de segurança)
# ============================================================================
#
# Teste 1: Arquivo .env em subpasta
#   - Criar backend/.env com: PASSWORD=REDACTED:PASSWORD API_KEY=REDACTED:API_KEY
#   - Executar: python concat_repo_all_text.py
#   - Esperado:
#     * backend/.env NÃO aparece no MD (excluído por nome)
#     * Security Report lista backend/.env como excluído
#     * Nenhum valor de senha/chave aparece no MD
#
# Teste 2: Service account JSON
#   - Criar config/service-account.json com campo "private_key"
#   - Executar: python concat_repo_all_text.py
#   - Esperado:
#     * Se o arquivo passar (não for excluído), o campo private_key deve ser redigido
#     * Security Report lista o arquivo como redigido
#     * Padrão SERVICE_ACCOUNT_KEY aparece no relatório
#
# Teste 3: Security Report
#   - Criar múltiplos arquivos sensíveis: .env, secrets/key.pem, credentials.json
#   - Executar: python concat_repo_all_text.py
#   - Esperado:
#     * Security Report mostra quantidade de arquivos excluídos
#     * Lista de sample files excluídos (até 10)
#     * Se algum arquivo for redigido, mostra padrões detectados
#
# Teste 4: Detecção de .env em qualquer pasta
#   - Criar: backend/.env, frontend/.env.local, .env.production
#   - Executar: python concat_repo_all_text.py
#   - Esperado:
#     * Todos os .env são excluídos do MD
#     * Smells/Gaps lista todos os .env encontrados (mesmo excluídos)
#     * Security Report mostra exclusões
#
# Teste 5: Auto-exclusão do próprio MD
#   - Executar: python concat_repo_all_text.py
#   - Esperado:
#     * repo_concat_all.md NÃO aparece no próprio conteúdo
#     * Não há loop infinito ou auto-inclusão
#
# Teste 6: Safety Gate - Detecção de segredos no MD final
#   - Criar um arquivo de código (ex: config.py) com: API_KEY="REDACTED:API_KEY"
#   - Executar: python concat_repo_all_text.py
#   - Esperado:
#     * O arquivo config.py é incluído no MD
#     * Safety Gate detecta o segredo no MD final
#     * MD é reescrito com REDACTED:OPENAI_KEY
#     * security_report.json é gerado com findings
#     * Script retorna exit code 3
#     * Verificar security_report.json contém:
#       - safety_gate_findings com pattern e linha
#       - action_taken: "MD reescrito com valores redigidos"
#
# Teste 7: Safety Gate - Múltiplos padrões
#   - Criar arquivo test_secrets.py com:
#     * PASSWORD="REDACTED:PASSWORD"
#     * TOKEN="REDACTED:TOKEN"
#     * API_KEY="REDACTED:API_KEY"
#   - Executar: python concat_repo_all_text.py
#   - Esperado:
#     * Safety Gate detecta todos os padrões
#     * security_report.json lista todos os findings
#     * MD final não contém nenhum valor real
#
# ============================================================================
`````

## [69] e2e/.gitkeep

```
// FILE: e2e/.gitkeep
// FULL: c:\Projetos\teste-banco-c4\e2e\.gitkeep
// SIZE: 1 bytes
// MTIME: 2026-04-09T12:12:17.362434
// NOTE: Concatenated snapshot for review


```

## [70] e2e/package-lock.json

```json
// FILE: e2e/package-lock.json
// FULL: c:\Projetos\teste-banco-c4\e2e\package-lock.json
// SIZE: 2245 bytes
// MTIME: 2026-04-09T13:46:31.556315
// NOTE: Concatenated snapshot for review
{
  "name": "teste-banco-c4-e2e",
  "version": "0.1.0",
  "lockfileVersion": 3,
  "requires": true,
  "packages": {
    "": {
      "name": "teste-banco-c4-e2e",
      "version": "0.1.0",
      "devDependencies": {
        "@playwright/test": "^1.54.1"
      }
    },
    "node_modules/@playwright/test": {
      "version": "1.59.1",
      "resolved": "https://registry.npmjs.org/@playwright/test/-/test-1.59.1.tgz",
      "integrity": "sha512-PG6q63nQg5c9rIi4/Z5lR5IVF7yU5MqmKaPOe0HSc0O2cX1fPi96sUQu5j7eo4gKCkB2AnNGoWt7y4/Xx3Kcqg==",
      "dev": true,
      "license": "Apache-2.0",
      "dependencies": {
        "playwright": "1.59.1"
      },
      "bin": {
        "playwright": "cli.js"
      },
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/fsevents": {
      "version": "2.3.2",
      "resolved": "https://registry.npmjs.org/fsevents/-/fsevents-2.3.2.tgz",
      "integrity": "sha512-xiqMQR4xAeHTuB9uWm+fFRcIOgKBMiOBP+eXiyT7jsgVCq1bkVygt00oASowB7EdtpOHaaPgKt812P9ab+DDKA==",
      "dev": true,
      "hasInstallScript": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "darwin"
      ],
      "engines": {
        "node": "^8.16.0 || ^10.6.0 || >=11.0.0"
      }
    },
    "node_modules/playwright": {
      "version": "1.59.1",
      "resolved": "https://registry.npmjs.org/playwright/-/playwright-1.59.1.tgz",
      "integrity": "sha512-C8oWjPR3F81yljW9o5OxcWzfh6avkVwDD2VYdwIGqTkl+OGFISgypqzfu7dOe4QNLL2aqcWBmI3PMtLIK233lw==",
      "dev": true,
      "license": "Apache-2.0",
      "dependencies": {
        "playwright-core": "1.59.1"
      },
      "bin": {
        "playwright": "cli.js"
      },
      "engines": {
        "node": ">=18"
      },
      "optionalDependencies": {
        "fsevents": "2.3.2"
      }
    },
    "node_modules/playwright-core": {
      "version": "1.59.1",
      "resolved": "https://registry.npmjs.org/playwright-core/-/playwright-core-1.59.1.tgz",
      "integrity": "sha512-HBV/RJg81z5BiiZ9yPzIiClYV/QMsDCKUyogwH9p3MCP6IYjUFu/MActgYAvK0oWyV9NlwM3GLBjADyWgydVyg==",
      "dev": true,
      "license": "Apache-2.0",
      "bin": {
        "playwright-core": "cli.js"
      },
      "engines": {
        "node": ">=18"
      }
    }
  }
}

```

## [71] e2e/playwright.config.ts

```ts
// FILE: e2e/playwright.config.ts
// FULL: c:\Projetos\teste-banco-c4\e2e\playwright.config.ts
// SIZE: 306 bytes
// MTIME: 2026-04-09T13:45:09.642076
// NOTE: Concatenated snapshot for review
import { defineConfig } from "@playwright/test";

export default defineConfig({
  testDir: "./tests",
  timeout: 60_000,
  fullyParallel: false,
  use: {
    trace: "retain-on-failure",
  },
  projects: [
    {
      name: "chromium",
      use: {
        browserName: "chromium",
      },
    },
  ],
});

```

## [72] e2e/tests/smoke-backend.spec.ts

```ts
// FILE: e2e/tests/smoke-backend.spec.ts
// FULL: c:\Projetos\teste-banco-c4\e2e\tests\smoke-backend.spec.ts
// SIZE: 2670 bytes
// MTIME: 2026-04-09T13:45:27.702385
// NOTE: Concatenated snapshot for review
import { test, expect } from "@playwright/test";
import { createServicesHarness } from "./support/services";

test.describe("smoke backend-first", () => {
  const harness = createServicesHarness();

  test.beforeAll(async () => {
    await harness.start();
  });

  test.afterAll(async () => {
    await harness.stop();
  });

  test("login, cadastra tipo, registra credito e consulta consolidado", async ({ request }) => {
    const loginResponse = await request.post(`${harness.lancamentosUrl}/api/auth/login`, {
      data: {
        email: "dono@local",
        senha: "dono123",
      },
    });
    expect(loginResponse.ok()).toBeTruthy();
    const loginPayload = await loginResponse.json();
    const headers = {
      Authorization: `Bearer ${loginPayload.access_token}`,
    };

    const tipoResponse = await request.post(`${harness.lancamentosUrl}/api/tipos-lancamento`, {
      headers,
      data: {
        nome: "Receita Smoke",
        natureza: "CREDITO",
        ativo: true,
      },
    });
    expect(tipoResponse.ok()).toBeTruthy();
    const tipo = await tipoResponse.json();

    const lancamentoResponse = await request.post(`${harness.lancamentosUrl}/api/lancamentos`, {
      headers,
      data: {
        business_date: "2026-04-09",
        tipo_lancamento_id: tipo.id,
        valor: "123.45",
        descricao: "Credito smoke e2e",
        filial_id: "filial-matriz",
        correlation_id: "playwright-smoke-001",
        idempotency_key: "playwright-smoke-001",
      },
    });
    expect(lancamentoResponse.ok()).toBeTruthy();
    const lancamento = await lancamentoResponse.json();

    const eventPayload = {
      id: lancamento.id,
      business_date: lancamento.business_date,
      tipo_lancamento_id: lancamento.tipo_lancamento_id,
      natureza: lancamento.natureza,
      valor: lancamento.valor,
      descricao: lancamento.descricao,
      filial_id: lancamento.filial_id,
      usuario_id: lancamento.usuario_id,
      status: lancamento.status,
      idempotency_key: lancamento.idempotency_key,
      correlation_id: lancamento.correlation_id,
      created_at: lancamento.created_at,
    };

    const processResponse = await request.post(
      `${harness.consolidadoUrl}/api/internal/eventos/lancamentos`,
      { data: eventPayload },
    );
    expect(processResponse.ok()).toBeTruthy();

    const consolidadoResponse = await request.get(
      `${harness.consolidadoUrl}/api/consolidado/filiais/filial-matriz?business_date=2026-04-09`,
    );
    expect(consolidadoResponse.ok()).toBeTruthy();
    const consolidado = await consolidadoResponse.json();
    expect(consolidado.saldo).toBe("123.45");
  });
});

```

## [73] e2e/tests/smoke-ui.spec.ts

```ts
// FILE: e2e/tests/smoke-ui.spec.ts
// FULL: c:\Projetos\teste-banco-c4\e2e\tests\smoke-ui.spec.ts
// SIZE: 3698 bytes
// MTIME: 2026-04-09T14:25:08.919260
// NOTE: Concatenated snapshot for review
import { expect, test } from "@playwright/test";

import { createFullStackHarness } from "./support/fullstack";

test.describe("smoke ui ponta a ponta", () => {
  const harness = createFullStackHarness();
  test.setTimeout(180_000);

  test.beforeAll(async () => {
    await harness.start();
  });

  test.afterAll(async () => {
    await harness.stop();
  });

  test("dono cria tipo, operador registra credito e dono visualiza dashboard", async ({
    page,
    request,
  }) => {
    await page.goto(`${harness.uiUrl}/login`);
    await page.getByTestId("login-email").fill("dono@local");
    await page.getByTestId("login-password").fill("dono123");
    await page.getByTestId("login-submit").click();
    await page.waitForURL("**/dashboard");

    await page.getByTestId("nav-tipos").click();
    await page.getByTestId("tipo-nome").fill("Credito E2E");
    await page.getByTestId("tipo-natureza").selectOption("CREDITO");
    await page.getByTestId("tipo-submit").click();
    await expect(page.getByTestId("tipos-table")).toContainText("Credito E2E");

    await page.getByTestId("nav-logout").click();
    await page.waitForURL("**/login");

    await page.getByTestId("login-email").fill("operador@local");
    await page.getByTestId("login-password").fill("operador123");
    await page.getByTestId("login-submit").click();
    await page.waitForURL("**/dashboard");

    await page.getByTestId("nav-lancamentos").click();
    await page.getByTestId("lancamento-tipo").selectOption({ label: "Credito E2E" });
    await page.getByTestId("lancamento-valor").fill("123.45");
    await page.getByTestId("lancamento-descricao").fill("Credito smoke ui");

    const lancamentoResponsePromise = page.waitForResponse(
      (response) =>
        response.url().includes("/api/lancamentos") &&
        response.request().method() === "POST" &&
        response.status() === 201,
    );
    await page.getByTestId("lancamento-submit").click();
    const lancamentoResponse = await lancamentoResponsePromise;
    const lancamento = await lancamentoResponse.json();

    await expect(page.getByTestId("lancamentos-table")).toContainText("Credito smoke ui");

    const processResponse = await request.post(
      `${harness.consolidadoUrl}/api/internal/eventos/lancamentos`,
      {
        data: {
          id: lancamento.id,
          business_date: lancamento.business_date,
          tipo_lancamento_id: lancamento.tipo_lancamento_id,
          natureza: lancamento.natureza,
          valor: lancamento.valor,
          descricao: lancamento.descricao,
          filial_id: lancamento.filial_id,
          usuario_id: lancamento.usuario_id,
          status: lancamento.status,
          idempotency_key: lancamento.idempotency_key,
          correlation_id: lancamento.correlation_id,
          created_at: lancamento.created_at,
        },
      },
    );
    expect(processResponse.ok()).toBeTruthy();

    await page.getByTestId("nav-logout").click();
    await page.waitForURL("**/login");

    await page.getByTestId("login-email").fill("dono@local");
    await page.getByTestId("login-password").fill("dono123");
    await page.getByTestId("login-submit").click();
    await page.waitForURL("**/dashboard");

    await page.getByTestId("dashboard-refresh").click();
    await expect(page.getByTestId("dashboard-card-saldo")).toContainText("123.45");
    await expect(page.getByTestId("dashboard-table")).toContainText("filial-centro");
    await page.getByTestId("dashboard-row-filial-centro").click();
    await expect(page.getByTestId("dashboard-drilldown")).toContainText("filial-centro");
    await expect(page.getByTestId("dashboard-drilldown")).toContainText("123.45");
  });
});

```

## [74] e2e/tests/support/fullstack.ts

```ts
// FILE: e2e/tests/support/fullstack.ts
// FULL: c:\Projetos\teste-banco-c4\e2e\tests\support\fullstack.ts
// SIZE: 3682 bytes
// MTIME: 2026-04-09T14:49:21.107392
// NOTE: Concatenated snapshot for review
import { spawn, ChildProcess } from "node:child_process";
import path from "node:path";

type FullStackHarness = {
  uiUrl: string;
  lancamentosUrl: string;
  consolidadoUrl: string;
  start: () => Promise<void>;
  stop: () => Promise<void>;
};

const workspaceRoot = path.resolve(process.cwd(), "..");
const uiDir = `${workspaceRoot}/ui`;
const lancamentosDir = `${workspaceRoot}/services/lancamentos`;
const consolidadoDir = `${workspaceRoot}/services/consolidado`;

async function waitFor(url: string, timeoutMs = 30000): Promise<void> {
  const deadline = Date.now() + timeoutMs;
  while (Date.now() < deadline) {
    try {
      const response = await fetch(url);
      if (response.ok) {
        return;
      }
    } catch {
      // ignore until timeout
    }
    await new Promise((resolve) => setTimeout(resolve, 500));
  }
  throw new Error(`Servico nao ficou pronto: ${url}`);
}

function startProcess(command: string, args: string[], cwd: string, env: NodeJS.ProcessEnv): ChildProcess {
  if (process.platform === "win32" && command !== "python") {
    const comspec = process.env.ComSpec ?? "C:\\Windows\\System32\\cmd.exe";
    return spawn(comspec, ["/d", "/s", "/c", `${command} ${args.join(" ")}`], {
      cwd,
      env,
      stdio: "ignore",
    });
  }
  return spawn(command, args, {
    cwd,
    env,
    stdio: "ignore",
  });
}

export function createFullStackHarness(): FullStackHarness {
  const lancamentosPort = 8300;
  const consolidadoPort = 8301;
  const uiPort = 3300;

  let lancamentosProcess: ChildProcess | undefined;
  let consolidadoProcess: ChildProcess | undefined;
  let uiProcess: ChildProcess | undefined;

  return {
    uiUrl: `http://127.0.0.1:${uiPort}`,
    lancamentosUrl: `http://127.0.0.1:${lancamentosPort}`,
    consolidadoUrl: `http://127.0.0.1:${consolidadoPort}`,
    async start() {
      lancamentosProcess = startProcess(
        "python",
        [
          "-c",
          [
            "import sys, uvicorn",
            `sys.path.insert(0, r'${lancamentosDir}/src')`,
            "from app.main import app",
            `uvicorn.run(app, host='127.0.0.1', port=${lancamentosPort})`,
          ].join("; "),
        ],
        lancamentosDir,
        {
          ...process.env,
          PYTHONPATH: `${lancamentosDir}/src`,
          APP_STORAGE_MODE: "memory",
          APP_BROKER_MODE: "memory",
        },
      );

      consolidadoProcess = startProcess(
        "python",
        [
          "-c",
          [
            "import sys, uvicorn",
            `sys.path.insert(0, r'${consolidadoDir}/src')`,
            "from app.main import app",
            `uvicorn.run(app, host='127.0.0.1', port=${consolidadoPort})`,
          ].join("; "),
        ],
        consolidadoDir,
        {
          ...process.env,
          PYTHONPATH: `${consolidadoDir}/src`,
          APP_STORAGE_MODE: "memory",
          APP_BROKER_MODE: "memory",
        },
      );

      uiProcess = startProcess(
        "npm",
        ["run", "dev", "--", "--port", String(uiPort)],
        uiDir,
        {
          ...process.env,
          NEXT_PUBLIC_LANCAMENTOS_API_URL: `http://127.0.0.1:${lancamentosPort}`,
          NEXT_PUBLIC_CONSOLIDADO_API_URL: `http://127.0.0.1:${consolidadoPort}`,
        },
      );

      await waitFor(`http://127.0.0.1:${lancamentosPort}/health`, 30000);
      await waitFor(`http://127.0.0.1:${consolidadoPort}/health`, 30000);
      await waitFor(`http://127.0.0.1:${uiPort}/login`, 90000);
    },
    async stop() {
      for (const proc of [uiProcess, lancamentosProcess, consolidadoProcess]) {
        if (proc && !proc.killed) {
          proc.kill();
        }
      }
    },
  };
}

```

## [75] e2e/tests/support/services.ts

```ts
// FILE: e2e/tests/support/services.ts
// FULL: c:\Projetos\teste-banco-c4\e2e\tests\support\services.ts
// SIZE: 2170 bytes
// MTIME: 2026-04-09T13:45:53.040771
// NOTE: Concatenated snapshot for review
import { spawn, ChildProcess } from "node:child_process";
import path from "node:path";

type ServiceHarness = {
  lancamentosUrl: string;
  consolidadoUrl: string;
  start: () => Promise<void>;
  stop: () => Promise<void>;
};

const workspaceRoot = path.resolve(process.cwd(), "..");
const lancamentosDir = `${workspaceRoot}/services/lancamentos`;
const consolidadoDir = `${workspaceRoot}/services/consolidado`;

async function waitFor(url: string, timeoutMs = 20000): Promise<void> {
  const deadline = Date.now() + timeoutMs;
  while (Date.now() < deadline) {
    try {
      const response = await fetch(url);
      if (response.ok) {
        return;
      }
    } catch {
      // ignore until timeout
    }
    await new Promise((resolve) => setTimeout(resolve, 500));
  }
  throw new Error(`Servico nao ficou pronto: ${url}`);
}

function startPythonService(cwd: string, port: number): ChildProcess {
  return spawn(
    "python",
    ["-m", "uvicorn", "app.main:app", "--host", "127.0.0.1", "--port", String(port)],
    {
      cwd,
      env: {
        ...process.env,
        PYTHONPATH: `${cwd}/src`,
        APP_STORAGE_MODE: "memory",
        APP_BROKER_MODE: "memory",
      },
      stdio: "ignore",
    },
  );
}

export function createServicesHarness(): ServiceHarness {
  const lancamentosPort = 8300;
  const consolidadoPort = 8301;
  let lancamentosProcess: ChildProcess | undefined;
  let consolidadoProcess: ChildProcess | undefined;

  return {
    lancamentosUrl: process.env.PLAYWRIGHT_LANCAMENTOS_URL ?? `http://127.0.0.1:${lancamentosPort}`,
    consolidadoUrl: process.env.PLAYWRIGHT_CONSOLIDADO_URL ?? `http://127.0.0.1:${consolidadoPort}`,
    async start() {
      lancamentosProcess = startPythonService(lancamentosDir, lancamentosPort);
      consolidadoProcess = startPythonService(consolidadoDir, consolidadoPort);
      await waitFor(`http://127.0.0.1:${lancamentosPort}/health`);
      await waitFor(`http://127.0.0.1:${consolidadoPort}/health`);
    },
    async stop() {
      for (const proc of [lancamentosProcess, consolidadoProcess]) {
        if (proc && !proc.killed) {
          proc.kill();
        }
      }
    },
  };
}

```

## [76] scripts/bootstrap_local.py

```python
# FILE: scripts/bootstrap_local.py
# FULL: c:\Projetos\teste-banco-c4\scripts\bootstrap_local.py
# SIZE: 1084 bytes
# MTIME: 2026-04-09T13:39:12.620141
# NOTE: Concatenated snapshot for review
# SECURITY: Content redacted due to secret patterns: TOKEN
from __future__ import annotations

import json
import urllib.request


def main() -> None:
    login_request = urllib.request.Request(
        "http://localhost:8000/api/auth/login",
        data=json.dumps({"email": "dono@local", "senha": "dono123"}).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(login_request) as response:
        payload = json.loads(response.read().decode("utf-8"))
        token = REDACTED:TOKEN"access_token"]

    tipos_request = urllib.request.Request(
        "http://localhost:8000/api/tipos-lancamento",
        headers={"Authorization": f"Bearer {token}"},
        method="GET",
    )
    with urllib.request.urlopen(tipos_request) as response:
        tipos = json.loads(response.read().decode("utf-8"))

    print(
        json.dumps(
            {
                "status": "ok",
                "tipos_seed": [item["id"] for item in tipos],
                "usuario_seed": payload["user"]["email"],
            }
        )
    )


if __name__ == "__main__":
    main()

```

## [77] scripts/smoke_local.py

```python
# FILE: scripts/smoke_local.py
# FULL: c:\Projetos\teste-banco-c4\scripts\smoke_local.py
# SIZE: 1972 bytes
# MTIME: 2026-04-09T13:39:24.868054
# NOTE: Concatenated snapshot for review
from __future__ import annotations

import json
import time
import urllib.request


def post_json(url: str, payload: dict, headers: dict[str, str] | None = None) -> dict:
    request = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json", **(headers or {})},
        method="POST",
    )
    with urllib.request.urlopen(request) as response:
        return json.loads(response.read().decode("utf-8"))


def get_json(url: str, headers: dict[str, str] | None = None) -> dict | list:
    request = urllib.request.Request(url, headers=headers or {}, method="GET")
    with urllib.request.urlopen(request) as response:
        return json.loads(response.read().decode("utf-8"))


def main() -> None:
    login = post_json(
        "http://localhost:8000/api/auth/login",
        {"email": "operador@local", "senha": "operador123"},
    )
    headers = {"Authorization": f"Bearer {login['access_token']}"}

    lancamento = post_json(
        "http://localhost:8000/api/lancamentos",
        {
            "business_date": "2026-04-09",
            "tipo_lancamento_id": "tipo-credito-venda",
            "valor": "150.00",
            "descricao": "Smoke local compose",
            "correlation_id": "smoke-local-001",
            "idempotency_key": "smoke-local-001",
        },
        headers=headers,
    )

    saldo = None
    for _ in range(15):
        consolidado = get_json("http://localhost:8001/api/consolidado?business_date=2026-04-09")
        saldo = consolidado["saldo"]
        if saldo == "150.00":
            break
        time.sleep(1)

    print(
        json.dumps(
            {
                "status": "ok" if saldo == "150.00" else "failed",
                "correlation_id": lancamento["correlation_id"],
                "saldo": saldo,
            }
        )
    )
    if saldo != "150.00":
        raise SystemExit(1)


if __name__ == "__main__":
    main()

```

## [78] services/consolidado/Dockerfile

```
// FILE: services/consolidado/Dockerfile
// FULL: c:\Projetos\teste-banco-c4\services\consolidado\Dockerfile
// SIZE: 204 bytes
// MTIME: 2026-04-09T13:38:48.853648
// NOTE: Concatenated snapshot for review
FROM python:3.13-slim

WORKDIR /app

COPY pyproject.toml README.md ./
COPY src ./src

RUN pip install --no-cache-dir .

EXPOSE 8001

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8001"]

```

## [79] services/consolidado/README.md

````markdown
# FILE: services/consolidado/README.md
# FULL: c:\Projetos\teste-banco-c4\services\consolidado\README.md
# SIZE: 869 bytes
# MTIME: 2026-04-09T13:33:17.097033
# NOTE: Concatenated snapshot for review
# svc-consolidado

Servico analitico do MVP responsavel por consumir eventos `LancamentoRegistrado`, manter o read model `ConsolidadoDiario` e expor consultas por data e por filial.

## Escopo atual

- `GET /health`
- `POST /api/internal/eventos/lancamentos`
- `GET /api/consolidado`
- `GET /api/consolidado/filiais/{filial_id}`
- `GET /api/consolidado/filiais`
- `GET /api/metrics`
- consumidor idempotente
- cache de leitura in-memory
- metricas basicas de processamento e cache

## Fila e payload esperados

- fila/topico previsto: `lancamentos.registrados`
- payload esperado: contrato `LancamentoRegistrado` originado no `svc-lancamentos`
- neste CRP o consumo esta exposto por adapter local em `POST /api/internal/eventos/lancamentos`

## Como rodar

```bash
pip install -e .[dev]
uvicorn app.main:app --reload --port 8001
```

## Como testar

```bash
pytest
```

````

## [80] services/consolidado/src/app/__init__.py

```python
# FILE: services/consolidado/src/app/__init__.py
# FULL: c:\Projetos\teste-banco-c4\services\consolidado\src\app\__init__.py
# SIZE: 1 bytes
# MTIME: 2026-04-09T13:32:27.070720
# NOTE: Concatenated snapshot for review


```

## [81] services/consolidado/src/app/adapters/__init__.py

```python
# FILE: services/consolidado/src/app/adapters/__init__.py
# FULL: c:\Projetos\teste-banco-c4\services\consolidado\src\app\adapters\__init__.py
# SIZE: 1 bytes
# MTIME: 2026-04-09T13:32:40.543164
# NOTE: Concatenated snapshot for review


```

## [82] services/consolidado/src/app/adapters/in_memory.py

```python
# FILE: services/consolidado/src/app/adapters/in_memory.py
# FULL: c:\Projetos\teste-banco-c4\services\consolidado\src\app\adapters\in_memory.py
# SIZE: 2850 bytes
# MTIME: 2026-04-09T13:31:56.707794
# NOTE: Concatenated snapshot for review
from __future__ import annotations

from app.domain.models import ConsolidadoMetricas


class InMemoryConsolidadoRepository:
    def __init__(self) -> None:
        self._items = {}

    def get(self, business_date, filial_id):
        return self._items.get((business_date.isoformat(), filial_id))

    def upsert(self, consolidado) -> None:
        self._items[(consolidado.business_date.isoformat(), consolidado.filial_id)] = consolidado

    def list_by_date(self, business_date):
        prefix = business_date.isoformat()
        return [value for (date_key, _), value in self._items.items() if date_key == prefix]


class InMemoryProcessedEventRepository:
    def __init__(self) -> None:
        self._items: set[str] = set()

    def has(self, event_id: str) -> bool:
        return event_id in self._items

    def add(self, event_id: str) -> None:
        self._items.add(event_id)


class InMemoryCache:
    def __init__(self) -> None:
        self._items = {}

    def get(self, key: str):
        return self._items.get(key)

    def set(self, key: str, value) -> None:
        self._items[key] = value

    def invalidate_prefix(self, prefix: str) -> None:
        keys = [key for key in self._items if key.startswith(prefix)]
        for key in keys:
            del self._items[key]


class InMemoryMetrics:
    def __init__(self) -> None:
        self._snapshot = ConsolidadoMetricas()

    def increment_processed(self) -> None:
        self._snapshot = ConsolidadoMetricas(
            eventos_processados=self._snapshot.eventos_processados + 1,
            eventos_duplicados=self._snapshot.eventos_duplicados,
            cache_hits=self._snapshot.cache_hits,
            cache_misses=self._snapshot.cache_misses,
        )

    def increment_duplicate(self) -> None:
        self._snapshot = ConsolidadoMetricas(
            eventos_processados=self._snapshot.eventos_processados,
            eventos_duplicados=self._snapshot.eventos_duplicados + 1,
            cache_hits=self._snapshot.cache_hits,
            cache_misses=self._snapshot.cache_misses,
        )

    def increment_cache_hit(self) -> None:
        self._snapshot = ConsolidadoMetricas(
            eventos_processados=self._snapshot.eventos_processados,
            eventos_duplicados=self._snapshot.eventos_duplicados,
            cache_hits=self._snapshot.cache_hits + 1,
            cache_misses=self._snapshot.cache_misses,
        )

    def increment_cache_miss(self) -> None:
        self._snapshot = ConsolidadoMetricas(
            eventos_processados=self._snapshot.eventos_processados,
            eventos_duplicados=self._snapshot.eventos_duplicados,
            cache_hits=self._snapshot.cache_hits,
            cache_misses=self._snapshot.cache_misses + 1,
        )

    def snapshot(self) -> ConsolidadoMetricas:
        return self._snapshot

```

## [83] services/consolidado/src/app/adapters/postgres.py

```python
# FILE: services/consolidado/src/app/adapters/postgres.py
# FULL: c:\Projetos\teste-banco-c4\services\consolidado\src\app\adapters\postgres.py
# SIZE: 5391 bytes
# MTIME: 2026-04-09T13:37:36.006937
# NOTE: Concatenated snapshot for review
from __future__ import annotations

import os
from decimal import Decimal

import psycopg

from app.domain.models import ConsolidadoDiario


def _dsn() -> str:
    return os.getenv("APP_DB_DSN", "postgresql://postgres:postgres@localhost:5433/consolidado")


def init_db() -> None:
    with psycopg.connect(_dsn()) as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                create table if not exists consolidado_diario (
                    business_date date not null,
                    filial_id text null,
                    total_creditos numeric(14,2) not null,
                    total_debitos numeric(14,2) not null,
                    saldo numeric(14,2) not null,
                    quantidade_lancamentos integer not null,
                    updated_at timestamptz not null,
                    primary key (business_date, filial_id)
                );
                create table if not exists processed_events (
                    event_id text primary key
                );
                """
            )
        conn.commit()


def ping_db() -> bool:
    with psycopg.connect(_dsn()) as conn:
        with conn.cursor() as cur:
            cur.execute("select 1")
            cur.fetchone()
    return True


class PostgresConsolidadoRepository:
    def get(self, business_date, filial_id):
        with psycopg.connect(_dsn()) as conn:
            with conn.cursor() as cur:
                if filial_id is None:
                    cur.execute(
                        """
                        select business_date, filial_id, total_creditos, total_debitos, saldo,
                               quantidade_lancamentos, updated_at
                        from consolidado_diario
                        where business_date = %s and filial_id is null
                        """,
                        (business_date,),
                    )
                else:
                    cur.execute(
                        """
                        select business_date, filial_id, total_creditos, total_debitos, saldo,
                               quantidade_lancamentos, updated_at
                        from consolidado_diario
                        where business_date = %s and filial_id = %s
                        """,
                        (business_date, filial_id),
                    )
                row = cur.fetchone()
        return _from_row(row)

    def upsert(self, consolidado: ConsolidadoDiario) -> None:
        with psycopg.connect(_dsn()) as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    insert into consolidado_diario (
                        business_date, filial_id, total_creditos, total_debitos, saldo,
                        quantidade_lancamentos, updated_at
                    ) values (%s, %s, %s, %s, %s, %s, %s)
                    on conflict (business_date, filial_id) do update
                    set total_creditos = excluded.total_creditos,
                        total_debitos = excluded.total_debitos,
                        saldo = excluded.saldo,
                        quantidade_lancamentos = excluded.quantidade_lancamentos,
                        updated_at = excluded.updated_at
                    """,
                    (
                        consolidado.business_date,
                        consolidado.filial_id,
                        consolidado.total_creditos,
                        consolidado.total_debitos,
                        consolidado.saldo,
                        consolidado.quantidade_lancamentos,
                        consolidado.updated_at,
                    ),
                )
            conn.commit()

    def list_by_date(self, business_date):
        with psycopg.connect(_dsn()) as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    select business_date, filial_id, total_creditos, total_debitos, saldo,
                           quantidade_lancamentos, updated_at
                    from consolidado_diario
                    where business_date = %s
                    """,
                    (business_date,),
                )
                rows = cur.fetchall()
        return [_from_row(row) for row in rows if row is not None]


class PostgresProcessedEventRepository:
    def has(self, event_id: str) -> bool:
        with psycopg.connect(_dsn()) as conn:
            with conn.cursor() as cur:
                cur.execute("select 1 from processed_events where event_id = %s", (event_id,))
                return cur.fetchone() is not None

    def add(self, event_id: str) -> None:
        with psycopg.connect(_dsn()) as conn:
            with conn.cursor() as cur:
                cur.execute(
                    "insert into processed_events (event_id) values (%s) on conflict do nothing",
                    (event_id,),
                )
            conn.commit()


def _from_row(row) -> ConsolidadoDiario | None:
    if row is None:
        return None
    return ConsolidadoDiario(
        business_date=row[0],
        filial_id=row[1],
        total_creditos=Decimal(str(row[2])),
        total_debitos=Decimal(str(row[3])),
        saldo=Decimal(str(row[4])),
        quantidade_lancamentos=row[5],
        updated_at=row[6],
    )

```

## [84] services/consolidado/src/app/adapters/rabbitmq.py

```python
# FILE: services/consolidado/src/app/adapters/rabbitmq.py
# FULL: c:\Projetos\teste-banco-c4\services\consolidado\src\app\adapters\rabbitmq.py
# SIZE: 2304 bytes
# MTIME: 2026-04-09T13:37:47.953285
# NOTE: Concatenated snapshot for review
from __future__ import annotations

import json
import os
import threading
from datetime import date, datetime
from decimal import Decimal

import pika

from app.domain.models import LancamentoRegistrado, Natureza


def _connection_parameters() -> pika.ConnectionParameters:
    return pika.URLParameters(
        os.getenv("APP_BROKER_URL", "amqp://guest:guest@localhost:5672/%2F")
    )


def _queue_name() -> str:
    return os.getenv("APP_BROKER_QUEUE", "lancamentos.registrados")


def ping_broker() -> bool:
    connection = pika.BlockingConnection(_connection_parameters())
    try:
        channel = connection.channel()
        channel.queue_declare(queue=_queue_name(), durable=True)
    finally:
        connection.close()
    return True


class RabbitMqConsumer:
    def __init__(self, on_message) -> None:
        self._on_message = on_message
        self._thread = None

    def start(self) -> None:
        self._thread = threading.Thread(target=self._consume, daemon=True)
        self._thread.start()

    def _consume(self) -> None:
        connection = pika.BlockingConnection(_connection_parameters())
        channel = connection.channel()
        channel.queue_declare(queue=_queue_name(), durable=True)

        def callback(ch, method, properties, body):
            payload = json.loads(body.decode("utf-8"))
            self._on_message(_payload_to_event(payload))
            ch.basic_ack(delivery_tag=method.delivery_tag)

        channel.basic_qos(prefetch_count=10)
        channel.basic_consume(queue=_queue_name(), on_message_callback=callback)
        channel.start_consuming()


def _payload_to_event(payload: dict) -> LancamentoRegistrado:
    return LancamentoRegistrado(
        id=payload["id"],
        business_date=date.fromisoformat(payload["business_date"]),
        tipo_lancamento_id=payload["tipo_lancamento_id"],
        natureza=Natureza(payload["natureza"]),
        valor=Decimal(payload["valor"]),
        descricao=payload["descricao"],
        filial_id=payload["filial_id"],
        usuario_id=payload["usuario_id"],
        status=payload["status"],
        idempotency_key=payload["idempotency_key"],
        correlation_id=payload["correlation_id"],
        created_at=datetime.fromisoformat(payload["created_at"].replace("Z", "+00:00")),
    )

```

## [85] services/consolidado/src/app/application/__init__.py

```python
# FILE: services/consolidado/src/app/application/__init__.py
# FULL: c:\Projetos\teste-banco-c4\services\consolidado\src\app\application\__init__.py
# SIZE: 1 bytes
# MTIME: 2026-04-09T13:32:35.058594
# NOTE: Concatenated snapshot for review


```

## [86] services/consolidado/src/app/application/use_cases.py

```python
# FILE: services/consolidado/src/app/application/use_cases.py
# FULL: c:\Projetos\teste-banco-c4\services\consolidado\src\app\application\use_cases.py
# SIZE: 3779 bytes
# MTIME: 2026-04-09T13:31:46.833728
# NOTE: Concatenated snapshot for review
from __future__ import annotations

from dataclasses import dataclass

from app.domain.models import (
    ConsolidadoDiario,
    LancamentoRegistrado,
    aplicar_lancamento,
    consolidado_vazio,
)
from app.domain.ports import (
    CachePort,
    ConsolidadoRepositoryPort,
    ConsultaConsolidado,
    MetricsPort,
    ProcessedEventRepositoryPort,
)


@dataclass(frozen=True)
class ProcessarEventoResult:
    processed: bool
    geral: ConsolidadoDiario
    filial: ConsolidadoDiario


def _cache_key(query: ConsultaConsolidado) -> str:
    filial = query.filial_id or "geral"
    return f"{query.business_date.isoformat()}:{filial}"


class ProcessarLancamentoRegistradoUseCase:
    def __init__(
        self,
        consolidado_repository: ConsolidadoRepositoryPort,
        processed_event_repository: ProcessedEventRepositoryPort,
        cache: CachePort,
        metrics: MetricsPort,
    ) -> None:
        self._consolidado_repository = consolidado_repository
        self._processed_event_repository = processed_event_repository
        self._cache = cache
        self._metrics = metrics

    def execute(self, event: LancamentoRegistrado) -> ProcessarEventoResult:
        if self._processed_event_repository.has(event.id):
            self._metrics.increment_duplicate()
            geral = self._obter_ou_criar(event.business_date, None)
            filial = self._obter_ou_criar(event.business_date, event.filial_id)
            return ProcessarEventoResult(processed=False, geral=geral, filial=filial)

        geral = aplicar_lancamento(self._obter_ou_criar(event.business_date, None), event)
        filial = aplicar_lancamento(self._obter_ou_criar(event.business_date, event.filial_id), event)
        self._consolidado_repository.upsert(geral)
        self._consolidado_repository.upsert(filial)
        self._processed_event_repository.add(event.id)
        self._cache.invalidate_prefix(event.business_date.isoformat())
        self._metrics.increment_processed()
        return ProcessarEventoResult(processed=True, geral=geral, filial=filial)

    def _obter_ou_criar(self, business_date, filial_id):
        current = self._consolidado_repository.get(business_date, filial_id)
        if current is not None:
            return current
        return consolidado_vazio(business_date=business_date, filial_id=filial_id)


class ConsultarConsolidadoUseCase:
    def __init__(
        self,
        consolidado_repository: ConsolidadoRepositoryPort,
        cache: CachePort,
        metrics: MetricsPort,
    ) -> None:
        self._consolidado_repository = consolidado_repository
        self._cache = cache
        self._metrics = metrics

    def execute(self, query: ConsultaConsolidado) -> ConsolidadoDiario:
        key = _cache_key(query)
        cached = self._cache.get(key)
        if cached is not None:
            self._metrics.increment_cache_hit()
            return cached

        self._metrics.increment_cache_miss()
        consolidado = self._consolidado_repository.get(query.business_date, query.filial_id)
        if consolidado is None:
            consolidado = consolidado_vazio(
                business_date=query.business_date,
                filial_id=query.filial_id,
            )
        self._cache.set(key, consolidado)
        return consolidado


class ListarConsolidadoPorFilialUseCase:
    def __init__(self, consolidado_repository: ConsolidadoRepositoryPort) -> None:
        self._consolidado_repository = consolidado_repository

    def execute(self, business_date) -> list[ConsolidadoDiario]:
        items = self._consolidado_repository.list_by_date(business_date)
        items = [item for item in items if item.filial_id is not None]
        return sorted(items, key=lambda item: item.filial_id or "")

```

## [87] services/consolidado/src/app/domain/__init__.py

```python
# FILE: services/consolidado/src/app/domain/__init__.py
# FULL: c:\Projetos\teste-banco-c4\services\consolidado\src\app\domain\__init__.py
# SIZE: 1 bytes
# MTIME: 2026-04-09T13:32:38.397681
# NOTE: Concatenated snapshot for review


```

## [88] services/consolidado/src/app/domain/models.py

```python
# FILE: services/consolidado/src/app/domain/models.py
# FULL: c:\Projetos\teste-banco-c4\services\consolidado\src\app\domain\models.py
# SIZE: 2103 bytes
# MTIME: 2026-04-09T13:31:26.870068
# NOTE: Concatenated snapshot for review
from __future__ import annotations

from dataclasses import dataclass, replace
from datetime import date, datetime, timezone
from decimal import Decimal
from enum import StrEnum


class Natureza(StrEnum):
    DEBITO = "DEBITO"
    CREDITO = "CREDITO"


@dataclass(frozen=True)
class LancamentoRegistrado:
    id: str
    business_date: date
    tipo_lancamento_id: str
    natureza: Natureza
    valor: Decimal
    descricao: str
    filial_id: str
    usuario_id: str
    status: str
    idempotency_key: str
    correlation_id: str
    created_at: datetime


@dataclass(frozen=True)
class ConsolidadoDiario:
    business_date: date
    filial_id: str | None
    total_creditos: Decimal
    total_debitos: Decimal
    saldo: Decimal
    quantidade_lancamentos: int
    updated_at: datetime


@dataclass(frozen=True)
class ConsolidadoMetricas:
    eventos_processados: int = 0
    eventos_duplicados: int = 0
    cache_hits: int = 0
    cache_misses: int = 0


def utcnow() -> datetime:
    return datetime.now(timezone.utc)


def consolidado_vazio(*, business_date: date, filial_id: str | None) -> ConsolidadoDiario:
    now = utcnow()
    return ConsolidadoDiario(
        business_date=business_date,
        filial_id=filial_id,
        total_creditos=Decimal("0"),
        total_debitos=Decimal("0"),
        saldo=Decimal("0"),
        quantidade_lancamentos=0,
        updated_at=now,
    )


def aplicar_lancamento(
    consolidado: ConsolidadoDiario,
    lancamento: LancamentoRegistrado,
) -> ConsolidadoDiario:
    total_creditos = consolidado.total_creditos
    total_debitos = consolidado.total_debitos
    saldo = consolidado.saldo

    if lancamento.natureza is Natureza.CREDITO:
        total_creditos += lancamento.valor
        saldo += lancamento.valor
    else:
        total_debitos += lancamento.valor
        saldo -= lancamento.valor

    return replace(
        consolidado,
        total_creditos=total_creditos,
        total_debitos=total_debitos,
        saldo=saldo,
        quantidade_lancamentos=consolidado.quantidade_lancamentos + 1,
        updated_at=utcnow(),
    )

```

## [89] services/consolidado/src/app/domain/ports.py

```python
# FILE: services/consolidado/src/app/domain/ports.py
# FULL: c:\Projetos\teste-banco-c4\services\consolidado\src\app\domain\ports.py
# SIZE: 1304 bytes
# MTIME: 2026-04-09T13:31:33.835622
# NOTE: Concatenated snapshot for review
from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from typing import Protocol

from app.domain.models import ConsolidadoDiario, ConsolidadoMetricas, LancamentoRegistrado


@dataclass(frozen=True)
class ConsultaConsolidado:
    business_date: date
    filial_id: str | None = None


class ConsolidadoRepositoryPort(Protocol):
    def get(self, business_date: date, filial_id: str | None) -> ConsolidadoDiario | None:
        ...

    def upsert(self, consolidado: ConsolidadoDiario) -> None:
        ...

    def list_by_date(self, business_date: date) -> list[ConsolidadoDiario]:
        ...


class ProcessedEventRepositoryPort(Protocol):
    def has(self, event_id: str) -> bool:
        ...

    def add(self, event_id: str) -> None:
        ...


class CachePort(Protocol):
    def get(self, key: str):
        ...

    def set(self, key: str, value) -> None:
        ...

    def invalidate_prefix(self, prefix: str) -> None:
        ...


class MetricsPort(Protocol):
    def increment_processed(self) -> None:
        ...

    def increment_duplicate(self) -> None:
        ...

    def increment_cache_hit(self) -> None:
        ...

    def increment_cache_miss(self) -> None:
        ...

    def snapshot(self) -> ConsolidadoMetricas:
        ...

```

## [90] services/consolidado/tests/test_api.py

```python
# FILE: services/consolidado/tests/test_api.py
# FULL: c:\Projetos\teste-banco-c4\services\consolidado\tests\test_api.py
# SIZE: 2124 bytes
# MTIME: 2026-04-09T13:33:08.816105
# NOTE: Concatenated snapshot for review
from fastapi.testclient import TestClient

from app.main import create_app


def build_client() -> TestClient:
    return TestClient(create_app())


def payload(
    *,
    event_id: str = "evento-1",
    natureza: str = "CREDITO",
    valor: str = "100.00",
    filial_id: str = "filial-centro",
) -> dict:
    return {
        "id": event_id,
        "business_date": "2026-04-09",
        "tipo_lancamento_id": "tipo-1",
        "natureza": natureza,
        "valor": valor,
        "descricao": "Lancamento de teste",
        "filial_id": filial_id,
        "usuario_id": "operador-seed",
        "status": "REGISTRADO",
        "idempotency_key": f"idem-{event_id}",
        "correlation_id": f"corr-{event_id}",
        "created_at": "2026-04-09T12:00:00Z",
    }


def test_healthcheck() -> None:
    client = build_client()

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok", "service": "svc-consolidado"}


def test_processa_evento_e_consulta_consolidado() -> None:
    client = build_client()

    process_response = client.post("/api/internal/eventos/lancamentos", json=payload())
    geral_response = client.get("/api/consolidado?business_date=2026-04-09")
    filial_response = client.get("/api/consolidado/filiais/filial-centro?business_date=2026-04-09")

    assert process_response.status_code == 202
    assert process_response.json()["processed"] is True
    assert geral_response.status_code == 200
    assert geral_response.json()["saldo"] == "100.00"
    assert filial_response.status_code == 200
    assert filial_response.json()["saldo"] == "100.00"


def test_metrics_reflete_processamento_e_duplicidade() -> None:
    client = build_client()

    client.post("/api/internal/eventos/lancamentos", json=payload(event_id="evento-duplicado"))
    client.post("/api/internal/eventos/lancamentos", json=payload(event_id="evento-duplicado"))
    response = client.get("/api/metrics")

    assert response.status_code == 200
    assert response.json()["eventos_processados"] == 1
    assert response.json()["eventos_duplicados"] == 1

```

## [91] services/consolidado/tests/test_use_case.py

```python
# FILE: services/consolidado/tests/test_use_case.py
# FULL: c:\Projetos\teste-banco-c4\services\consolidado\tests\test_use_case.py
# SIZE: 4383 bytes
# MTIME: 2026-04-09T13:33:29.819628
# NOTE: Concatenated snapshot for review
from datetime import date, datetime
from decimal import Decimal

from app.adapters.in_memory import (
    InMemoryCache,
    InMemoryConsolidadoRepository,
    InMemoryMetrics,
    InMemoryProcessedEventRepository,
)
from app.application.use_cases import (
    ConsultarConsolidadoUseCase,
    ProcessarLancamentoRegistradoUseCase,
)
from app.domain.models import LancamentoRegistrado, Natureza
from app.domain.ports import ConsultaConsolidado


def build_process_use_case():
    repository = InMemoryConsolidadoRepository()
    processed_repository = InMemoryProcessedEventRepository()
    cache = InMemoryCache()
    metrics = InMemoryMetrics()
    use_case = ProcessarLancamentoRegistradoUseCase(
        consolidado_repository=repository,
        processed_event_repository=processed_repository,
        cache=cache,
        metrics=metrics,
    )
    return use_case, repository, cache, metrics


def evento(
    *,
    event_id: str = "evento-1",
    natureza: Natureza = Natureza.CREDITO,
    valor: str = "10.00",
    filial_id: str = "filial-centro",
) -> LancamentoRegistrado:
    return LancamentoRegistrado(
        id=event_id,
        business_date=date(2026, 4, 9),
        tipo_lancamento_id="tipo-1",
        natureza=natureza,
        valor=Decimal(valor),
        descricao="Lancamento de teste",
        filial_id=filial_id,
        usuario_id="operador-seed",
        status="REGISTRADO",
        idempotency_key=f"idem-{event_id}",
        correlation_id=f"corr-{event_id}",
        created_at=datetime(2026, 4, 9, 12, 0, 0),
    )


def test_processa_evento_de_credito() -> None:
    use_case, repository, _, _ = build_process_use_case()

    result = use_case.execute(evento(natureza=Natureza.CREDITO, valor="100.00"))

    assert result.processed is True
    geral = repository.get(date(2026, 4, 9), None)
    assert geral is not None
    assert geral.total_creditos == Decimal("100.00")
    assert geral.saldo == Decimal("100.00")


def test_processa_evento_de_debito() -> None:
    use_case, repository, _, _ = build_process_use_case()

    result = use_case.execute(evento(natureza=Natureza.DEBITO, valor="40.00"))

    assert result.processed is True
    geral = repository.get(date(2026, 4, 9), None)
    assert geral is not None
    assert geral.total_debitos == Decimal("40.00")
    assert geral.saldo == Decimal("-40.00")


def test_consumidor_e_idempotente() -> None:
    use_case, repository, _, metrics = build_process_use_case()
    event = evento(event_id="evento-unico", valor="55.00")

    first = use_case.execute(event)
    second = use_case.execute(event)

    assert first.processed is True
    assert second.processed is False
    geral = repository.get(date(2026, 4, 9), None)
    assert geral is not None
    assert geral.quantidade_lancamentos == 1
    assert metrics.snapshot().eventos_duplicados == 1


def test_projecao_geral_e_por_filial() -> None:
    use_case, repository, _, _ = build_process_use_case()

    use_case.execute(evento(event_id="evento-1", valor="100.00", filial_id="filial-centro"))
    use_case.execute(evento(event_id="evento-2", valor="50.00", filial_id="filial-leste"))

    geral = repository.get(date(2026, 4, 9), None)
    centro = repository.get(date(2026, 4, 9), "filial-centro")
    leste = repository.get(date(2026, 4, 9), "filial-leste")

    assert geral is not None and geral.saldo == Decimal("150.00")
    assert centro is not None and centro.saldo == Decimal("100.00")
    assert leste is not None and leste.saldo == Decimal("50.00")


def test_invalida_e_refaz_cache() -> None:
    process_use_case, repository, cache, metrics = build_process_use_case()
    query_use_case = ConsultarConsolidadoUseCase(
        consolidado_repository=repository,
        cache=cache,
        metrics=metrics,
    )

    vazio = query_use_case.execute(ConsultaConsolidado(date(2026, 4, 9)))
    assert vazio.quantidade_lancamentos == 0
    assert metrics.snapshot().cache_misses == 1

    cache_hit = query_use_case.execute(ConsultaConsolidado(date(2026, 4, 9)))
    assert cache_hit.quantidade_lancamentos == 0
    assert metrics.snapshot().cache_hits == 1

    process_use_case.execute(evento(event_id="evento-cache", valor="77.00"))
    atualizado = query_use_case.execute(ConsultaConsolidado(date(2026, 4, 9)))
    assert atualizado.quantidade_lancamentos == 1
    assert atualizado.saldo == Decimal("77.00")

```

## [92] services/lancamentos/Dockerfile

```
// FILE: services/lancamentos/Dockerfile
// FULL: c:\Projetos\teste-banco-c4\services\lancamentos\Dockerfile
// SIZE: 204 bytes
// MTIME: 2026-04-09T13:38:42.635486
// NOTE: Concatenated snapshot for review
FROM python:3.13-slim

WORKDIR /app

COPY pyproject.toml README.md ./
COPY src ./src

RUN pip install --no-cache-dir .

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]

```

## [93] services/lancamentos/README.md

````markdown
# FILE: services/lancamentos/README.md
# FULL: c:\Projetos\teste-banco-c4\services\lancamentos\README.md
# SIZE: 1191 bytes
# MTIME: 2026-04-09T13:30:31.770936
# NOTE: Concatenated snapshot for review
# svc-lancamentos

Servico de lancamentos do MVP em FastAPI, com arquitetura hexagonal leve, adapters in-memory, autenticacao JWT simples, RBAC minimo e contrato inicial do evento `LancamentoRegistrado`.

## Escopo atual

- `GET /health`
- `POST /api/auth/login`
- `GET /api/tipos-lancamento`
- `POST /api/tipos-lancamento`
- `PATCH /api/tipos-lancamento/{id}`
- `POST /api/lancamentos`
- `GET /api/lancamentos`
- validacao de tipo de lancamento
- auditoria basica append-only
- publicacao best-effort de evento
- filtros de consulta por perfil e filial

## Usuarios seed

Credenciais previsiveis para ambiente local:

- `operador@local` / `operador123`
- `supervisor@local` / `supervisor123`
- `dono@local` / `dono123`

Perfis:

- `OPERADOR`: registra e ve apenas os proprios lancamentos
- `SUPERVISOR`: ve lancamentos da propria filial
- `DONO`: gerencia tipos e ve visao total

## Tipos seed

- `tipo-credito-venda`
- `tipo-debito-fornecedor`
- `tipo-inativo-teste`

## Como rodar

```bash
pip install -e .[dev]
uvicorn app.main:app --reload
```

## Como testar

```bash
pytest
```

## Contrato de evento

O contrato JSON do evento esta em `src/app/contracts/lancamento_registrado.json`.

````

## [94] services/lancamentos/src/app/__init__.py

```python
# FILE: services/lancamentos/src/app/__init__.py
# FULL: c:\Projetos\teste-banco-c4\services\lancamentos\src\app\__init__.py
# SIZE: 1 bytes
# MTIME: 2026-04-09T12:11:16.123078
# NOTE: Concatenated snapshot for review


```

## [95] services/lancamentos/src/app/adapters/__init__.py

```python
# FILE: services/lancamentos/src/app/adapters/__init__.py
# FULL: c:\Projetos\teste-banco-c4\services\lancamentos\src\app\adapters\__init__.py
# SIZE: 1 bytes
# MTIME: 2026-04-09T12:11:26.124328
# NOTE: Concatenated snapshot for review


```

## [96] services/lancamentos/src/app/adapters/in_memory.py

```python
# FILE: services/lancamentos/src/app/adapters/in_memory.py
# FULL: c:\Projetos\teste-banco-c4\services\lancamentos\src\app\adapters\in_memory.py
# SIZE: 4579 bytes
# MTIME: 2026-04-09T13:26:09.895357
# NOTE: Concatenated snapshot for review
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone

from app.domain.models import AuditoriaLancamento, Natureza, TipoLancamento, Usuario, Perfil
from app.domain.ports import EventPublisherPort, LancamentoRegistradoEvent


class InMemoryTipoLancamentoRepository:
    def __init__(self, seed_data: list[TipoLancamento] | None = None) -> None:
        default_data = [
            TipoLancamento(
                id="tipo-credito-venda",
                nome="Venda",
                natureza=Natureza.CREDITO,
                ativo=True,
                created_at=datetime.now(timezone.utc),
            ),
            TipoLancamento(
                id="tipo-debito-fornecedor",
                nome="Fornecedor",
                natureza=Natureza.DEBITO,
                ativo=True,
                created_at=datetime.now(timezone.utc),
            ),
            TipoLancamento(
                id="tipo-inativo-teste",
                nome="Tipo inativo",
                natureza=Natureza.DEBITO,
                ativo=False,
                created_at=datetime.now(timezone.utc),
            ),
        ]
        self._tipos = {tipo.id: tipo for tipo in (seed_data or default_data)}

    def get_by_id(self, tipo_lancamento_id: str) -> TipoLancamento | None:
        return self._tipos.get(tipo_lancamento_id)

    def list_all(self) -> list[TipoLancamento]:
        return list(self._tipos.values())

    def add(self, tipo_lancamento: TipoLancamento) -> None:
        self._tipos[tipo_lancamento.id] = tipo_lancamento

    def update(self, tipo_lancamento: TipoLancamento) -> None:
        self._tipos[tipo_lancamento.id] = tipo_lancamento


class InMemoryLancamentoRepository:
    def __init__(self) -> None:
        self.items = []

    def add(self, lancamento) -> None:
        self.items.append(lancamento)

    def list_all(self) -> list:
        return list(self.items)


class InMemoryAuditoriaRepository:
    def __init__(self) -> None:
        self.items: list[AuditoriaLancamento] = []

    def add(self, auditoria: AuditoriaLancamento) -> None:
        self.items.append(auditoria)

    def list_all(self) -> list[AuditoriaLancamento]:
        return list(self.items)


class InMemoryEventPublisher(EventPublisherPort):
    def __init__(self, should_fail: bool = False) -> None:
        self.should_fail = should_fail
        self.published: list[tuple[str, LancamentoRegistradoEvent]] = []

    def publish(self, event_name: str, payload: LancamentoRegistradoEvent) -> None:
        if self.should_fail:
            raise RuntimeError("Falha simulada de publicacao.")
        self.published.append((event_name, payload))


@dataclass(frozen=True)
class SeedUserRecord:
    usuario: Usuario
    senha: str


class InMemoryUsuarioRepository:
    def __init__(self) -> None:
        records = [
            SeedUserRecord(
                usuario=Usuario(
                    id="operador-seed",
                    nome="Operador Seed",
                    email="operador@local",
                    perfil=Perfil.OPERADOR,
                    filial_id="filial-centro",
                ),
                senha="operador123",
            ),
            SeedUserRecord(
                usuario=Usuario(
                    id="supervisor-seed",
                    nome="Supervisor Seed",
                    email="supervisor@local",
                    perfil=Perfil.SUPERVISOR,
                    filial_id="filial-centro",
                ),
                senha="supervisor123",
            ),
            SeedUserRecord(
                usuario=Usuario(
                    id="dono-seed",
                    nome="Dono Seed",
                    email="dono@local",
                    perfil=Perfil.DONO,
                    filial_id="filial-matriz",
                ),
                senha="dono123",
            ),
        ]
        self._by_id = {record.usuario.id: record for record in records}
        self._by_email = {record.usuario.email: record for record in records}

    def authenticate(self, email: str, senha: str) -> Usuario | None:
        record = self._by_email.get(email)
        if record is None or record.senha != senha:
            return None
        return record.usuario

    def get_by_id(self, user_id: str) -> Usuario | None:
        record = self._by_id.get(user_id)
        if record is None:
            return None
        return record.usuario

    def list_all(self) -> list[Usuario]:
        return [record.usuario for record in self._by_id.values()]

```

## [97] services/lancamentos/src/app/adapters/jwt_auth.py

```python
# FILE: services/lancamentos/src/app/adapters/jwt_auth.py
# FULL: c:\Projetos\teste-banco-c4\services\lancamentos\src\app\adapters\jwt_auth.py
# SIZE: 1319 bytes
# MTIME: 2026-04-09T13:30:05.914186
# NOTE: Concatenated snapshot for review
# SECURITY: Content redacted due to secret patterns: TOKEN
from __future__ import annotations

import os
from datetime import datetime, timedelta, timezone

import jwt

from app.domain.models import Perfil, TokenClaims, Usuario


class JwtTokenService:
    def __init__(self, secret_key: str | None = None, expires_in: int = 3600) -> None:
        self._secret_key = secret_key or os.getenv(
            "APP_JWT_SECRET",
            "dev-secret-teste-banco-c4-para-mvp-com-32-bytes",
        )
        self._expires_in = expires_in

    def issue(self, usuario: Usuario) -> tuple[str, int]:
        now = datetime.now(timezone.utc)
        payload = {
            "sub": usuario.id,
            "email": usuario.email,
            "perfil": usuario.perfil.value,
            "filial_id": usuario.filial_id,
            "iat": int(now.timestamp()),
            "exp": int((now + timedelta(seconds=self._expires_in)).timestamp()),
        }
        token = REDACTED:TOKEN self._secret_key, algorithm="HS256")
        return token, self._expires_in

    def verify(self, token: str) -> TokenClaims:
        payload = jwt.decode(token, self._secret_key, algorithms=["HS256"])
        return TokenClaims(
            user_id=payload["sub"],
            email=payload["email"],
            perfil=Perfil(payload["perfil"]),
            filial_id=payload["filial_id"],
        )

```

## [98] services/lancamentos/src/app/adapters/postgres.py

```python
# FILE: services/lancamentos/src/app/adapters/postgres.py
# FULL: c:\Projetos\teste-banco-c4\services\lancamentos\src\app\adapters\postgres.py
# SIZE: 9620 bytes
# MTIME: 2026-04-09T13:36:21.965183
# NOTE: Concatenated snapshot for review
from __future__ import annotations

import os
from datetime import datetime, timezone
from decimal import Decimal

import psycopg

from app.domain.models import AuditoriaLancamento, Lancamento, Natureza, TipoLancamento


def _dsn() -> str:
    return os.getenv("APP_DB_DSN", "postgresql://postgres:postgres@localhost:5432/lancamentos")


def init_db() -> None:
    with psycopg.connect(_dsn()) as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                create table if not exists tipos_lancamento (
                    id text primary key,
                    nome text not null,
                    natureza text not null,
                    ativo boolean not null,
                    created_at timestamptz not null
                );
                create table if not exists lancamentos (
                    id text primary key,
                    business_date date not null,
                    tipo_lancamento_id text not null,
                    natureza text not null,
                    valor numeric(14,2) not null,
                    descricao text not null,
                    filial_id text not null,
                    usuario_id text not null,
                    status text not null,
                    idempotency_key text not null,
                    correlation_id text not null,
                    created_at timestamptz not null
                );
                create table if not exists auditorias (
                    id text primary key,
                    acao text not null,
                    usuario_id text not null,
                    filial_id text not null,
                    timestamp timestamptz not null,
                    correlation_id text not null,
                    lancamento_id text null,
                    recurso text not null,
                    recurso_id text null
                );
                """
            )
            now = datetime.now(timezone.utc)
            cur.execute(
                """
                insert into tipos_lancamento (id, nome, natureza, ativo, created_at)
                values
                    (%s, %s, %s, %s, %s),
                    (%s, %s, %s, %s, %s),
                    (%s, %s, %s, %s, %s)
                on conflict (id) do nothing
                """,
                (
                    "tipo-credito-venda",
                    "Venda",
                    "CREDITO",
                    True,
                    now,
                    "tipo-debito-fornecedor",
                    "Fornecedor",
                    "DEBITO",
                    True,
                    now,
                    "tipo-inativo-teste",
                    "Tipo inativo",
                    "DEBITO",
                    False,
                    now,
                ),
            )
        conn.commit()


def ping_db() -> bool:
    with psycopg.connect(_dsn()) as conn:
        with conn.cursor() as cur:
            cur.execute("select 1")
            cur.fetchone()
    return True


class PostgresTipoLancamentoRepository:
    def get_by_id(self, tipo_lancamento_id: str) -> TipoLancamento | None:
        with psycopg.connect(_dsn()) as conn:
            with conn.cursor() as cur:
                cur.execute(
                    "select id, nome, natureza, ativo, created_at from tipos_lancamento where id = %s",
                    (tipo_lancamento_id,),
                )
                row = cur.fetchone()
        return _tipo_from_row(row)

    def list_all(self) -> list[TipoLancamento]:
        with psycopg.connect(_dsn()) as conn:
            with conn.cursor() as cur:
                cur.execute("select id, nome, natureza, ativo, created_at from tipos_lancamento order by nome")
                rows = cur.fetchall()
        return [_tipo_from_row(row) for row in rows if row is not None]

    def add(self, tipo_lancamento: TipoLancamento) -> None:
        with psycopg.connect(_dsn()) as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    insert into tipos_lancamento (id, nome, natureza, ativo, created_at)
                    values (%s, %s, %s, %s, %s)
                    """,
                    (
                        tipo_lancamento.id,
                        tipo_lancamento.nome,
                        tipo_lancamento.natureza.value,
                        tipo_lancamento.ativo,
                        tipo_lancamento.created_at,
                    ),
                )
            conn.commit()

    def update(self, tipo_lancamento: TipoLancamento) -> None:
        with psycopg.connect(_dsn()) as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    update tipos_lancamento
                    set nome = %s, natureza = %s, ativo = %s
                    where id = %s
                    """,
                    (
                        tipo_lancamento.nome,
                        tipo_lancamento.natureza.value,
                        tipo_lancamento.ativo,
                        tipo_lancamento.id,
                    ),
                )
            conn.commit()


class PostgresLancamentoRepository:
    def add(self, lancamento: Lancamento) -> None:
        with psycopg.connect(_dsn()) as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    insert into lancamentos (
                        id, business_date, tipo_lancamento_id, natureza, valor, descricao,
                        filial_id, usuario_id, status, idempotency_key, correlation_id, created_at
                    ) values (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                    """,
                    (
                        lancamento.id,
                        lancamento.business_date,
                        lancamento.tipo_lancamento_id,
                        lancamento.natureza.value,
                        lancamento.valor,
                        lancamento.descricao,
                        lancamento.filial_id,
                        lancamento.usuario_id,
                        lancamento.status.value,
                        lancamento.idempotency_key,
                        lancamento.correlation_id,
                        lancamento.created_at,
                    ),
                )
            conn.commit()

    def list_all(self) -> list[Lancamento]:
        with psycopg.connect(_dsn()) as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    select id, business_date, tipo_lancamento_id, natureza, valor, descricao,
                           filial_id, usuario_id, status, idempotency_key, correlation_id, created_at
                    from lancamentos
                    """
                )
                rows = cur.fetchall()
        return [_lancamento_from_row(row) for row in rows]


class PostgresAuditoriaRepository:
    def add(self, auditoria: AuditoriaLancamento) -> None:
        with psycopg.connect(_dsn()) as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    insert into auditorias (
                        id, acao, usuario_id, filial_id, timestamp, correlation_id,
                        lancamento_id, recurso, recurso_id
                    ) values (%s, %s, %s, %s, %s, %s, %s, %s, %s)
                    """,
                    (
                        auditoria.id,
                        auditoria.acao,
                        auditoria.usuario_id,
                        auditoria.filial_id,
                        auditoria.timestamp,
                        auditoria.correlation_id,
                        auditoria.lancamento_id,
                        auditoria.recurso,
                        auditoria.recurso_id,
                    ),
                )
            conn.commit()

    def list_all(self) -> list[AuditoriaLancamento]:
        with psycopg.connect(_dsn()) as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    select id, acao, usuario_id, filial_id, timestamp, correlation_id,
                           lancamento_id, recurso, recurso_id
                    from auditorias
                    """
                )
                rows = cur.fetchall()
        return [
            AuditoriaLancamento(
                id=row[0],
                acao=row[1],
                usuario_id=row[2],
                filial_id=row[3],
                timestamp=row[4],
                correlation_id=row[5],
                lancamento_id=row[6],
                recurso=row[7],
                recurso_id=row[8],
            )
            for row in rows
        ]


def _tipo_from_row(row) -> TipoLancamento | None:
    if row is None:
        return None
    return TipoLancamento(
        id=row[0],
        nome=row[1],
        natureza=Natureza(row[2]),
        ativo=row[3],
        created_at=row[4],
    )


def _lancamento_from_row(row) -> Lancamento:
    from app.domain.models import StatusLancamento

    return Lancamento(
        id=row[0],
        business_date=row[1],
        tipo_lancamento_id=row[2],
        natureza=Natureza(row[3]),
        valor=Decimal(str(row[4])),
        descricao=row[5],
        filial_id=row[6],
        usuario_id=row[7],
        status=StatusLancamento(row[8]),
        idempotency_key=row[9],
        correlation_id=row[10],
        created_at=row[11],
    )

```

## [99] services/lancamentos/src/app/adapters/rabbitmq.py

```python
# FILE: services/lancamentos/src/app/adapters/rabbitmq.py
# FULL: c:\Projetos\teste-banco-c4\services\lancamentos\src\app\adapters\rabbitmq.py
# SIZE: 1342 bytes
# MTIME: 2026-04-09T13:36:28.229519
# NOTE: Concatenated snapshot for review
from __future__ import annotations

import json
import os

import pika


def _connection_parameters() -> pika.ConnectionParameters:
    return pika.URLParameters(
        os.getenv("APP_BROKER_URL", "amqp://guest:guest@localhost:5672/%2F")
    )


def _queue_name() -> str:
    return os.getenv("APP_BROKER_QUEUE", "lancamentos.registrados")


class RabbitMqEventPublisher:
    def publish(self, event_name: str, payload) -> None:
        connection = pika.BlockingConnection(_connection_parameters())
        try:
            channel = connection.channel()
            channel.queue_declare(queue=_queue_name(), durable=True)
            channel.basic_publish(
                exchange="",
                routing_key=_queue_name(),
                body=json.dumps(payload.__dict__).encode("utf-8"),
                properties=pika.BasicProperties(
                    content_type="application/json",
                    delivery_mode=2,
                    headers={"event_name": event_name},
                ),
            )
        finally:
            connection.close()


def ping_broker() -> bool:
    connection = pika.BlockingConnection(_connection_parameters())
    try:
        channel = connection.channel()
        channel.queue_declare(queue=_queue_name(), durable=True)
    finally:
        connection.close()
    return True

```

## [100] services/lancamentos/src/app/application/__init__.py

```python
# FILE: services/lancamentos/src/app/application/__init__.py
# FULL: c:\Projetos\teste-banco-c4\services\lancamentos\src\app\application\__init__.py
# SIZE: 1 bytes
# MTIME: 2026-04-09T12:11:22.772919
# NOTE: Concatenated snapshot for review


```

## [101] services/lancamentos/src/app/application/use_cases.py

```python
# FILE: services/lancamentos/src/app/application/use_cases.py
# FULL: c:\Projetos\teste-banco-c4\services\lancamentos\src\app\application\use_cases.py
# SIZE: 9967 bytes
# MTIME: 2026-04-09T13:27:21.111126
# NOTE: Concatenated snapshot for review
# SECURITY: Content redacted due to secret patterns: TOKEN
from __future__ import annotations

from dataclasses import dataclass
from uuid import uuid4

from app.domain.models import (
    AuditoriaLancamento,
    Lancamento,
    Natureza,
    Perfil,
    SessaoAutenticada,
    StatusLancamento,
    TipoLancamento,
    utcnow,
)
from app.domain.ports import (
    ActorContext,
    AuthTokenServicePort,
    AutenticarUsuarioCommand,
    AtualizarTipoLancamentoCommand,
    CriarTipoLancamentoCommand,
    AuditoriaRepositoryPort,
    EventPublisherPort,
    LancamentoRegistradoEvent,
    LancamentoRepositoryPort,
    ListarLancamentosQuery,
    RegistrarLancamentoCommand,
    TipoLancamentoRepositoryPort,
    UsuarioRepositoryPort,
)

EVENT_NAME = "LancamentoRegistrado"


class TipoLancamentoInvalidoError(ValueError):
    pass


class AutenticacaoInvalidaError(ValueError):
    pass


class PermissaoNegadaError(PermissionError):
    pass


class TipoLancamentoNaoEncontradoError(LookupError):
    pass


class EscopoFilialInvalidoError(PermissionError):
    pass


@dataclass(frozen=True)
class RegistrarLancamentoResult:
    lancamento: Lancamento
    event_name: str
    event_published: bool


def _registrar_auditoria(
    auditoria_repository: AuditoriaRepositoryPort,
    *,
    acao: str,
    actor: ActorContext,
    correlation_id: str,
    lancamento_id: str | None = None,
    recurso: str = "LANCAMENTO",
    recurso_id: str | None = None,
) -> None:
    auditoria_repository.add(
        AuditoriaLancamento(
            id=str(uuid4()),
            acao=acao,
            usuario_id=actor.user_id,
            filial_id=actor.filial_id,
            timestamp=utcnow(),
            correlation_id=correlation_id,
            lancamento_id=lancamento_id,
            recurso=recurso,
            recurso_id=recurso_id,
        )
    )


def _ensure_owner(actor: ActorContext) -> None:
    if actor.perfil is not Perfil.DONO:
        raise PermissaoNegadaError("Operacao permitida apenas para o perfil DONO.")


class RegistrarLancamentoUseCase:
    def __init__(
        self,
        tipo_repository: TipoLancamentoRepositoryPort,
        lancamento_repository: LancamentoRepositoryPort,
        auditoria_repository: AuditoriaRepositoryPort,
        publisher: EventPublisherPort,
    ) -> None:
        self._tipo_repository = tipo_repository
        self._lancamento_repository = lancamento_repository
        self._auditoria_repository = auditoria_repository
        self._publisher = publisher

    def execute(
        self,
        command: RegistrarLancamentoCommand,
        actor: ActorContext,
    ) -> RegistrarLancamentoResult:
        tipo = self._tipo_repository.get_by_id(command.tipo_lancamento_id)
        if tipo is None or not tipo.ativo:
            raise TipoLancamentoInvalidoError("Tipo de lancamento inexistente ou inativo.")
        if actor.perfil is not Perfil.DONO and command.filial_id and command.filial_id != actor.filial_id:
            raise EscopoFilialInvalidoError("Perfil atual nao pode registrar lancamentos em outra filial.")

        created_at = utcnow()
        lancamento = Lancamento(
            id=str(uuid4()),
            business_date=command.business_date,
            tipo_lancamento_id=tipo.id,
            natureza=tipo.natureza,
            valor=command.valor,
            descricao=command.descricao,
            filial_id=command.filial_id or actor.filial_id,
            usuario_id=actor.user_id,
            status=StatusLancamento.REGISTRADO,
            idempotency_key=command.idempotency_key or str(uuid4()),
            correlation_id=command.correlation_id or str(uuid4()),
            created_at=created_at,
        )
        self._lancamento_repository.add(lancamento)

        self._auditoria_repository.add(
            AuditoriaLancamento(
                id=str(uuid4()),
                lancamento_id=lancamento.id,
                acao="LANCAMENTO_REGISTRADO",
                usuario_id=actor.user_id,
                filial_id=lancamento.filial_id,
                timestamp=created_at,
                correlation_id=lancamento.correlation_id,
                recurso="LANCAMENTO",
                recurso_id=lancamento.id,
            )
        )

        event = LancamentoRegistradoEvent(
            id=lancamento.id,
            business_date=lancamento.business_date.isoformat(),
            tipo_lancamento_id=lancamento.tipo_lancamento_id,
            natureza=lancamento.natureza.value,
            valor=str(lancamento.valor),
            descricao=lancamento.descricao,
            filial_id=lancamento.filial_id,
            usuario_id=lancamento.usuario_id,
            status=lancamento.status.value,
            idempotency_key=lancamento.idempotency_key,
            correlation_id=lancamento.correlation_id,
            created_at=lancamento.created_at.isoformat(),
        )

        event_published = True
        try:
            self._publisher.publish(EVENT_NAME, event)
        except Exception:
            event_published = False

        return RegistrarLancamentoResult(
            lancamento=lancamento,
            event_name=EVENT_NAME,
            event_published=event_published,
        )


class AutenticarUsuarioUseCase:
    def __init__(
        self,
        usuario_repository: UsuarioRepositoryPort,
        token_service: AuthTokenServicePort,
    ) -> None:
        self._usuario_repository = usuario_repository
        self._token_service = token_service

    def execute(self, command: AutenticarUsuarioCommand) -> SessaoAutenticada:
        usuario = self._usuario_repository.authenticate(command.email, command.senha)
        if usuario is None or not usuario.ativo:
            raise AutenticacaoInvalidaError("Credenciais invalidas.")
        access_token, expires_in = self._token_service.issue(usuario)
        return SessaoAutenticada(access_token=REDACTED:TOKEN expires_in=expires_in, usuario=usuario)


class ListarTiposLancamentoUseCase:
    def __init__(self, tipo_repository: TipoLancamentoRepositoryPort) -> None:
        self._tipo_repository = tipo_repository

    def execute(self) -> list[TipoLancamento]:
        return self._tipo_repository.list_all()


class CriarTipoLancamentoUseCase:
    def __init__(
        self,
        tipo_repository: TipoLancamentoRepositoryPort,
        auditoria_repository: AuditoriaRepositoryPort,
    ) -> None:
        self._tipo_repository = tipo_repository
        self._auditoria_repository = auditoria_repository

    def execute(self, command: CriarTipoLancamentoCommand, actor: ActorContext) -> TipoLancamento:
        _ensure_owner(actor)
        correlation_id = command.correlation_id or str(uuid4())
        tipo = TipoLancamento(
            id=str(uuid4()),
            nome=command.nome,
            natureza=Natureza(command.natureza),
            ativo=command.ativo,
            created_at=utcnow(),
        )
        self._tipo_repository.add(tipo)
        _registrar_auditoria(
            self._auditoria_repository,
            acao="TIPO_LANCAMENTO_CRIADO",
            actor=actor,
            correlation_id=correlation_id,
            recurso="TIPO_LANCAMENTO",
            recurso_id=tipo.id,
        )
        return tipo


class AtualizarTipoLancamentoUseCase:
    def __init__(
        self,
        tipo_repository: TipoLancamentoRepositoryPort,
        auditoria_repository: AuditoriaRepositoryPort,
    ) -> None:
        self._tipo_repository = tipo_repository
        self._auditoria_repository = auditoria_repository

    def execute(self, command: AtualizarTipoLancamentoCommand, actor: ActorContext) -> TipoLancamento:
        _ensure_owner(actor)
        tipo = self._tipo_repository.get_by_id(command.tipo_lancamento_id)
        if tipo is None:
            raise TipoLancamentoNaoEncontradoError("Tipo de lancamento nao encontrado.")
        atualizado = TipoLancamento(
            id=tipo.id,
            nome=command.patch.nome or tipo.nome,
            natureza=command.patch.natureza or tipo.natureza,
            ativo=tipo.ativo if command.patch.ativo is None else command.patch.ativo,
            created_at=tipo.created_at,
        )
        self._tipo_repository.update(atualizado)
        _registrar_auditoria(
            self._auditoria_repository,
            acao="TIPO_LANCAMENTO_ATUALIZADO",
            actor=actor,
            correlation_id=command.correlation_id or str(uuid4()),
            recurso="TIPO_LANCAMENTO",
            recurso_id=tipo.id,
        )
        return atualizado


class ListarLancamentosUseCase:
    def __init__(self, lancamento_repository: LancamentoRepositoryPort) -> None:
        self._lancamento_repository = lancamento_repository

    def execute(self, actor: ActorContext, query: ListarLancamentosQuery) -> list[Lancamento]:
        lancamentos = self._lancamento_repository.list_all()

        if actor.perfil is Perfil.OPERADOR:
            lancamentos = [item for item in lancamentos if item.usuario_id == actor.user_id]
        elif actor.perfil is Perfil.SUPERVISOR:
            lancamentos = [item for item in lancamentos if item.filial_id == actor.filial_id]

        if query.business_date is not None:
            lancamentos = [item for item in lancamentos if item.business_date == query.business_date]

        if query.filial_id is not None:
            if actor.perfil is not Perfil.DONO and query.filial_id != actor.filial_id:
                raise PermissaoNegadaError("Perfil atual nao pode consultar outra filial.")
            lancamentos = [item for item in lancamentos if item.filial_id == query.filial_id]

        if query.usuario_id is not None:
            if actor.perfil is Perfil.OPERADOR and query.usuario_id != actor.user_id:
                raise PermissaoNegadaError("Operador pode consultar apenas os proprios lancamentos.")
            lancamentos = [item for item in lancamentos if item.usuario_id == query.usuario_id]

        return sorted(lancamentos, key=lambda item: item.created_at, reverse=True)

```

## [102] services/lancamentos/src/app/contracts/lancamento_registrado.json

```json
// FILE: services/lancamentos/src/app/contracts/lancamento_registrado.json
// FULL: c:\Projetos\teste-banco-c4\services\lancamentos\src\app\contracts\lancamento_registrado.json
// SIZE: 1165 bytes
// MTIME: 2026-04-09T12:11:33.490479
// NOTE: Concatenated snapshot for review
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "LancamentoRegistrado",
  "type": "object",
  "required": [
    "id",
    "business_date",
    "tipo_lancamento_id",
    "natureza",
    "valor",
    "descricao",
    "filial_id",
    "usuario_id",
    "status",
    "idempotency_key",
    "correlation_id",
    "created_at"
  ],
  "properties": {
    "id": {
      "type": "string"
    },
    "business_date": {
      "type": "string",
      "format": "date"
    },
    "tipo_lancamento_id": {
      "type": "string"
    },
    "natureza": {
      "type": "string",
      "enum": ["DEBITO", "CREDITO"]
    },
    "valor": {
      "type": "string"
    },
    "descricao": {
      "type": "string"
    },
    "filial_id": {
      "type": "string"
    },
    "usuario_id": {
      "type": "string"
    },
    "status": {
      "type": "string",
      "enum": ["REGISTRADO", "PROCESSADO", "FALHA_PROCESSAMENTO"]
    },
    "idempotency_key": {
      "type": "string"
    },
    "correlation_id": {
      "type": "string"
    },
    "created_at": {
      "type": "string",
      "format": "date-time"
    }
  },
  "additionalProperties": false
}

```

## [103] services/lancamentos/src/app/domain/__init__.py

```python
# FILE: services/lancamentos/src/app/domain/__init__.py
# FULL: c:\Projetos\teste-banco-c4\services\lancamentos\src\app\domain\__init__.py
# SIZE: 1 bytes
# MTIME: 2026-04-09T12:11:24.444540
# NOTE: Concatenated snapshot for review


```

## [104] services/lancamentos/src/app/domain/models.py

```python
# FILE: services/lancamentos/src/app/domain/models.py
# FULL: c:\Projetos\teste-banco-c4\services\lancamentos\src\app\domain\models.py
# SIZE: 1893 bytes
# MTIME: 2026-04-09T13:25:21.708130
# NOTE: Concatenated snapshot for review
from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime, timezone
from decimal import Decimal
from enum import StrEnum


class Natureza(StrEnum):
    DEBITO = "DEBITO"
    CREDITO = "CREDITO"


class Perfil(StrEnum):
    OPERADOR = "OPERADOR"
    SUPERVISOR = "SUPERVISOR"
    DONO = "DONO"


class StatusLancamento(StrEnum):
    REGISTRADO = "REGISTRADO"
    PROCESSADO = "PROCESSADO"
    FALHA_PROCESSAMENTO = "FALHA_PROCESSAMENTO"


@dataclass(frozen=True)
class TipoLancamento:
    id: str
    nome: str
    natureza: Natureza
    ativo: bool
    created_at: datetime


@dataclass(frozen=True)
class Usuario:
    id: str
    nome: str
    email: str
    perfil: Perfil
    filial_id: str
    ativo: bool = True


@dataclass(frozen=True)
class Filial:
    id: str
    nome: str
    codigo: str
    ativo: bool = True


@dataclass(frozen=True)
class Lancamento:
    id: str
    business_date: date
    tipo_lancamento_id: str
    natureza: Natureza
    valor: Decimal
    descricao: str
    filial_id: str
    usuario_id: str
    status: StatusLancamento
    idempotency_key: str
    correlation_id: str
    created_at: datetime


@dataclass(frozen=True)
class AuditoriaLancamento:
    id: str
    acao: str
    usuario_id: str
    filial_id: str
    timestamp: datetime
    correlation_id: str
    lancamento_id: str | None = None
    recurso: str = "LANCAMENTO"
    recurso_id: str | None = None


@dataclass(frozen=True)
class SessaoAutenticada:
    access_token: str
    expires_in: int
    usuario: Usuario


@dataclass(frozen=True)
class TipoLancamentoPatch:
    nome: str | None = None
    natureza: Natureza | None = None
    ativo: bool | None = None


@dataclass(frozen=True)
class TokenClaims:
    user_id: str
    email: str
    perfil: Perfil
    filial_id: str


def utcnow() -> datetime:
    return datetime.now(timezone.utc)

```

## [105] services/lancamentos/src/app/domain/ports.py

```python
# FILE: services/lancamentos/src/app/domain/ports.py
# FULL: c:\Projetos\teste-banco-c4\services\lancamentos\src\app\domain\ports.py
# SIZE: 2779 bytes
# MTIME: 2026-04-09T13:25:32.310097
# NOTE: Concatenated snapshot for review
from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from decimal import Decimal
from typing import Protocol

from app.domain.models import (
    AuditoriaLancamento,
    Lancamento,
    Perfil,
    TipoLancamento,
    TipoLancamentoPatch,
    TokenClaims,
    Usuario,
)


@dataclass(frozen=True)
class ActorContext:
    user_id: str
    filial_id: str
    perfil: Perfil


@dataclass(frozen=True)
class RegistrarLancamentoCommand:
    business_date: date
    tipo_lancamento_id: str
    valor: Decimal
    descricao: str
    filial_id: str | None = None
    idempotency_key: str | None = None
    correlation_id: str | None = None


@dataclass(frozen=True)
class LancamentoRegistradoEvent:
    id: str
    business_date: str
    tipo_lancamento_id: str
    natureza: str
    valor: str
    descricao: str
    filial_id: str
    usuario_id: str
    status: str
    idempotency_key: str
    correlation_id: str
    created_at: str


@dataclass(frozen=True)
class AutenticarUsuarioCommand:
    email: str
    senha: str


@dataclass(frozen=True)
class CriarTipoLancamentoCommand:
    nome: str
    natureza: str
    ativo: bool = True
    correlation_id: str | None = None


@dataclass(frozen=True)
class AtualizarTipoLancamentoCommand:
    tipo_lancamento_id: str
    patch: TipoLancamentoPatch
    correlation_id: str | None = None


@dataclass(frozen=True)
class ListarLancamentosQuery:
    business_date: date | None = None
    filial_id: str | None = None
    usuario_id: str | None = None


class TipoLancamentoRepositoryPort(Protocol):
    def get_by_id(self, tipo_lancamento_id: str) -> TipoLancamento | None:
        ...

    def list_all(self) -> list[TipoLancamento]:
        ...

    def add(self, tipo_lancamento: TipoLancamento) -> None:
        ...

    def update(self, tipo_lancamento: TipoLancamento) -> None:
        ...


class LancamentoRepositoryPort(Protocol):
    def add(self, lancamento: Lancamento) -> None:
        ...

    def list_all(self) -> list[Lancamento]:
        ...


class AuditoriaRepositoryPort(Protocol):
    def add(self, auditoria: AuditoriaLancamento) -> None:
        ...

    def list_all(self) -> list[AuditoriaLancamento]:
        ...


class EventPublisherPort(Protocol):
    def publish(self, event_name: str, payload: LancamentoRegistradoEvent) -> None:
        ...


class UsuarioRepositoryPort(Protocol):
    def authenticate(self, email: str, senha: str) -> Usuario | None:
        ...

    def get_by_id(self, user_id: str) -> Usuario | None:
        ...

    def list_all(self) -> list[Usuario]:
        ...


class AuthTokenServicePort(Protocol):
    def issue(self, usuario: Usuario) -> tuple[str, int]:
        ...

    def verify(self, token: str) -> TokenClaims:
        ...

```

## [106] services/lancamentos/tests/test_api.py

```python
# FILE: services/lancamentos/tests/test_api.py
# FULL: c:\Projetos\teste-banco-c4\services\lancamentos\tests\test_api.py
# SIZE: 6398 bytes
# MTIME: 2026-04-09T13:28:08.492750
# NOTE: Concatenated snapshot for review
# SECURITY: Content redacted due to secret patterns: TOKEN
from fastapi.testclient import TestClient

from app.main import create_app


def build_client() -> TestClient:
    return TestClient(create_app())


def login_headers(
    client: TestClient,
    *,
    email: str,
    senha: str,
) -> dict[str, str]:
    response = client.post("/api/auth/login", json={"email": email, "senha": senha})
    assert response.status_code == 200
    token = REDACTED:TOKEN"access_token"]
    return {"Authorization": f"Bearer {token}"}


def registrar_lancamento(
    client: TestClient,
    headers: dict[str, str],
    *,
    descricao: str,
    filial_id: str | None = None,
) -> None:
    payload = {
        "business_date": "2026-04-09",
        "tipo_lancamento_id": "tipo-credito-venda",
        "valor": "125.90",
        "descricao": descricao,
    }
    if filial_id is not None:
        payload["filial_id"] = filial_id
    response = client.post("/api/lancamentos", headers=headers, json=payload)
    assert response.status_code == 201


def test_healthcheck() -> None:
    client = build_client()

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok", "service": "svc-lancamentos"}


def test_login_emite_token_valido() -> None:
    client = build_client()

    response = client.post(
        "/api/auth/login",
        json={"email": "operador@local", "senha": "operador123"},
    )

    assert response.status_code == 200
    payload = response.json()
    assert payload["token_type"] == "bearer"
    assert payload["user"]["perfil"] == "OPERADOR"
    assert payload["access_token"]


def test_login_rejeita_credenciais_invalidas() -> None:
    client = build_client()

    response = client.post(
        "/api/auth/login",
        json={"email": "operador@local", "senha": "senha-errada"},
    )

    assert response.status_code == 401


def test_registro_de_lancamento_com_jwt() -> None:
    client = build_client()
    headers = login_headers(client, email="operador@local", senha="operador123")

    response = client.post(
        "/api/lancamentos",
        headers=headers,
        json={
            "business_date": "2026-04-09",
            "tipo_lancamento_id": "tipo-credito-venda",
            "valor": "125.90",
            "descricao": "Venda no caixa",
        },
    )

    assert response.status_code == 201
    payload = response.json()
    assert payload["usuario_id"] == "operador-seed"
    assert payload["filial_id"] == "filial-centro"
    assert payload["event_name"] == "LancamentoRegistrado"
    assert payload["event_published"] is True


def test_owner_consegue_criar_e_inativar_tipo() -> None:
    client = build_client()
    headers = login_headers(client, email="dono@local", senha="dono123")

    create_response = client.post(
        "/api/tipos-lancamento",
        headers=headers,
        json={"nome": "Frete", "natureza": "DEBITO", "ativo": True},
    )

    assert create_response.status_code == 201
    tipo_id = create_response.json()["id"]

    update_response = client.patch(
        f"/api/tipos-lancamento/{tipo_id}",
        headers=headers,
        json={"ativo": False},
    )

    assert update_response.status_code == 200
    assert update_response.json()["ativo"] is False


def test_nao_dono_nao_gerencia_catalogo() -> None:
    client = build_client()
    headers = login_headers(client, email="supervisor@local", senha="supervisor123")

    response = client.post(
        "/api/tipos-lancamento",
        headers=headers,
        json={"nome": "Frete", "natureza": "DEBITO", "ativo": True},
    )

    assert response.status_code == 403


def test_operador_ve_apenas_os_proprios_lancamentos() -> None:
    client = build_client()
    operador_headers = login_headers(client, email="operador@local", senha="operador123")
    supervisor_headers = login_headers(client, email="supervisor@local", senha="supervisor123")

    registrar_lancamento(client, operador_headers, descricao="Venda operador")
    registrar_lancamento(client, supervisor_headers, descricao="Venda supervisor")

    response = client.get("/api/lancamentos", headers=operador_headers)

    assert response.status_code == 200
    payload = response.json()
    assert len(payload) == 1
    assert payload[0]["usuario_id"] == "operador-seed"


def test_supervisor_ve_lancamentos_da_sua_filial() -> None:
    client = build_client()
    supervisor_headers = login_headers(client, email="supervisor@local", senha="supervisor123")
    dono_headers = login_headers(client, email="dono@local", senha="dono123")

    registrar_lancamento(client, supervisor_headers, descricao="Venda filial centro")
    registrar_lancamento(client, dono_headers, descricao="Venda matriz", filial_id="filial-matriz")

    response = client.get("/api/lancamentos", headers=supervisor_headers)

    assert response.status_code == 200
    payload = response.json()
    assert len(payload) == 1
    assert payload[0]["filial_id"] == "filial-centro"


def test_dono_ve_visao_total_e_pode_filtrar_filial() -> None:
    client = build_client()
    supervisor_headers = login_headers(client, email="supervisor@local", senha="supervisor123")
    dono_headers = login_headers(client, email="dono@local", senha="dono123")

    registrar_lancamento(client, supervisor_headers, descricao="Venda filial centro")
    registrar_lancamento(client, dono_headers, descricao="Venda matriz", filial_id="filial-matriz")

    all_response = client.get("/api/lancamentos", headers=dono_headers)
    branch_response = client.get("/api/lancamentos?filial_id=filial-centro", headers=dono_headers)

    assert all_response.status_code == 200
    assert len(all_response.json()) == 2
    assert branch_response.status_code == 200
    assert len(branch_response.json()) == 1
    assert branch_response.json()[0]["filial_id"] == "filial-centro"


def test_retorna_422_para_tipo_invalido() -> None:
    client = build_client()
    headers = login_headers(client, email="operador@local", senha="operador123")

    response = client.post(
        "/api/lancamentos",
        headers=headers,
        json={
            "business_date": "2026-04-09",
            "tipo_lancamento_id": "tipo-ausente",
            "valor": "125.90",
            "descricao": "Venda no caixa",
        },
    )

    assert response.status_code == 422
    assert response.json()["detail"] == "Tipo de lancamento inexistente ou inativo."

```

## [107] services/lancamentos/tests/test_use_case.py

```python
# FILE: services/lancamentos/tests/test_use_case.py
# FULL: c:\Projetos\teste-banco-c4\services\lancamentos\tests\test_use_case.py
# SIZE: 8408 bytes
# MTIME: 2026-04-09T13:29:43.587854
# NOTE: Concatenated snapshot for review
# SECURITY: Content redacted due to secret patterns: SECRET
from datetime import date
from decimal import Decimal

import pytest

from app.adapters.in_memory import (
    InMemoryAuditoriaRepository,
    InMemoryEventPublisher,
    InMemoryLancamentoRepository,
    InMemoryTipoLancamentoRepository,
    InMemoryUsuarioRepository,
)
from app.adapters.jwt_auth import JwtTokenService
from app.application.use_cases import (
    AutenticarUsuarioUseCase,
    CriarTipoLancamentoUseCase,
    ListarLancamentosUseCase,
    PermissaoNegadaError,
    RegistrarLancamentoUseCase,
    TipoLancamentoInvalidoError,
)
from app.domain.models import Perfil
from app.domain.ports import (
    ActorContext,
    AutenticarUsuarioCommand,
    CriarTipoLancamentoCommand,
    ListarLancamentosQuery,
    RegistrarLancamentoCommand,
)


def build_use_case(*, publisher_should_fail: bool = False) -> tuple[
    RegistrarLancamentoUseCase,
    InMemoryLancamentoRepository,
    InMemoryAuditoriaRepository,
    InMemoryEventPublisher,
]:
    lancamento_repository = InMemoryLancamentoRepository()
    auditoria_repository = InMemoryAuditoriaRepository()
    publisher = InMemoryEventPublisher(should_fail=publisher_should_fail)
    use_case = RegistrarLancamentoUseCase(
        tipo_repository=InMemoryTipoLancamentoRepository(),
        lancamento_repository=lancamento_repository,
        auditoria_repository=auditoria_repository,
        publisher=publisher,
    )
    return use_case, lancamento_repository, auditoria_repository, publisher


def actor() -> ActorContext:
    return ActorContext(
        user_id="operador-seed",
        filial_id="filial-centro",
        perfil=Perfil.OPERADOR,
    )


def supervisor() -> ActorContext:
    return ActorContext(
        user_id="supervisor-seed",
        filial_id="filial-centro",
        perfil=Perfil.SUPERVISOR,
    )


def owner() -> ActorContext:
    return ActorContext(
        user_id="dono-seed",
        filial_id="filial-matriz",
        perfil=Perfil.DONO,
    )


def test_registra_lancamento_valido() -> None:
    use_case, lancamentos, auditorias, publisher = build_use_case()

    result = use_case.execute(
        command=RegistrarLancamentoCommand(
            business_date=date(2026, 4, 9),
            tipo_lancamento_id="tipo-credito-venda",
            valor=Decimal("125.90"),
            descricao="Venda balcão",
        ),
        actor=actor(),
    )

    assert result.lancamento.natureza.value == "CREDITO"
    assert len(lancamentos.items) == 1
    assert len(auditorias.items) == 1
    assert publisher.published[0][0] == "LancamentoRegistrado"


def test_rejeita_tipo_inexistente_ou_inativo() -> None:
    use_case, _, _, _ = build_use_case()

    with pytest.raises(TipoLancamentoInvalidoError):
        use_case.execute(
            command=RegistrarLancamentoCommand(
                business_date=date(2026, 4, 9),
                tipo_lancamento_id="tipo-ausente",
                valor=Decimal("50.00"),
                descricao="Tipo inexistente",
            ),
            actor=actor(),
        )

    with pytest.raises(TipoLancamentoInvalidoError):
        use_case.execute(
            command=RegistrarLancamentoCommand(
                business_date=date(2026, 4, 9),
                tipo_lancamento_id="tipo-inativo-teste",
                valor=Decimal("50.00"),
                descricao="Tipo inativo",
            ),
            actor=actor(),
        )


def test_gera_idempotency_key_e_correlation_id_quando_nao_informados() -> None:
    use_case, _, _, _ = build_use_case()

    result = use_case.execute(
        command=RegistrarLancamentoCommand(
            business_date=date(2026, 4, 9),
            tipo_lancamento_id="tipo-debito-fornecedor",
            valor=Decimal("10.00"),
            descricao="Conta de fornecedor",
        ),
        actor=actor(),
    )

    assert result.lancamento.idempotency_key
    assert result.lancamento.correlation_id


def test_persistencia_e_auditoria_basica() -> None:
    use_case, lancamentos, auditorias, _ = build_use_case()

    result = use_case.execute(
        command=RegistrarLancamentoCommand(
            business_date=date(2026, 4, 9),
            tipo_lancamento_id="tipo-debito-fornecedor",
            valor=Decimal("49.99"),
            descricao="Despesa operacional",
            filial_id="filial-leste",
            idempotency_key="idem-123",
            correlation_id="corr-123",
        ),
        actor=owner(),
    )

    assert lancamentos.items[0].filial_id == "filial-leste"
    assert lancamentos.items[0].idempotency_key == "idem-123"
    assert auditorias.items[0].lancamento_id == result.lancamento.id
    assert auditorias.items[0].correlation_id == "corr-123"


def test_publicacao_best_effort_nao_bloqueia_registro() -> None:
    use_case, lancamentos, auditorias, publisher = build_use_case(publisher_should_fail=True)

    result = use_case.execute(
        command=RegistrarLancamentoCommand(
            business_date=date(2026, 4, 9),
            tipo_lancamento_id="tipo-credito-venda",
            valor=Decimal("88.00"),
            descricao="Venda com falha de publicacao",
        ),
        actor=actor(),
    )

    assert result.event_published is False
    assert len(lancamentos.items) == 1
    assert len(auditorias.items) == 1
    assert publisher.published == []


def test_emite_e_valida_token() -> None:
    secret = "REDACTED:SECRET"
    use_case = AutenticarUsuarioUseCase(
        usuario_repository=InMemoryUsuarioRepository(),
        token_service=JwtTokenService(secret_key=secret),
    )

    result = use_case.execute(
        AutenticarUsuarioCommand(email="operador@local", senha="operador123")
    )

    claims = JwtTokenService(secret_key=secret).verify(result.access_token)
    assert claims.user_id == "operador-seed"
    assert claims.perfil.value == "OPERADOR"


def test_restricao_por_perfil_na_listagem() -> None:
    use_case, lancamento_repository, _, _ = build_use_case()
    query_use_case = ListarLancamentosUseCase(lancamento_repository)

    use_case.execute(
        RegistrarLancamentoCommand(
            business_date=date(2026, 4, 9),
            tipo_lancamento_id="tipo-credito-venda",
            valor=Decimal("10.00"),
            descricao="Venda operador",
        ),
        actor=actor(),
    )
    use_case.execute(
        RegistrarLancamentoCommand(
            business_date=date(2026, 4, 9),
            tipo_lancamento_id="tipo-credito-venda",
            valor=Decimal("20.00"),
            descricao="Venda supervisor",
        ),
        actor=supervisor(),
    )
    use_case.execute(
        RegistrarLancamentoCommand(
            business_date=date(2026, 4, 9),
            tipo_lancamento_id="tipo-credito-venda",
            valor=Decimal("30.00"),
            descricao="Venda dono",
            filial_id="filial-matriz",
        ),
        actor=owner(),
    )

    operador_items = query_use_case.execute(actor=actor(), query=ListarLancamentosQuery())
    supervisor_items = query_use_case.execute(actor=supervisor(), query=ListarLancamentosQuery())
    dono_items = query_use_case.execute(actor=owner(), query=ListarLancamentosQuery())

    assert len(operador_items) == 1
    assert len(supervisor_items) == 2
    assert len(dono_items) == 3


def test_operador_nao_gerencia_tipos() -> None:
    use_case = CriarTipoLancamentoUseCase(
        tipo_repository=InMemoryTipoLancamentoRepository(),
        auditoria_repository=InMemoryAuditoriaRepository(),
    )

    with pytest.raises(PermissaoNegadaError):
        use_case.execute(
            command=CriarTipoLancamentoCommand(nome="Frete", natureza="DEBITO"),
            actor=actor(),
        )


def test_grava_auditoria_por_operacao_de_catalogo() -> None:
    auditoria_repository = InMemoryAuditoriaRepository()
    use_case = CriarTipoLancamentoUseCase(
        tipo_repository=InMemoryTipoLancamentoRepository(),
        auditoria_repository=auditoria_repository,
    )

    result = use_case.execute(
        command=CriarTipoLancamentoCommand(
            nome="Frete",
            natureza="DEBITO",
            correlation_id="corr-tipo-1",
        ),
        actor=owner(),
    )

    assert result.nome == "Frete"
    assert len(auditoria_repository.items) == 1
    assert auditoria_repository.items[0].acao == "TIPO_LANCAMENTO_CRIADO"
    assert auditoria_repository.items[0].correlation_id == "corr-tipo-1"

```

## [108] tests/integration/test_services.py

```python
# FILE: tests/integration/test_services.py
# FULL: c:\Projetos\teste-banco-c4\tests\integration\test_services.py
# SIZE: 5757 bytes
# MTIME: 2026-04-09T14:47:42.067780
# NOTE: Concatenated snapshot for review
from __future__ import annotations

import json
import os
import socket
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LANCAMENTOS_DIR = ROOT / "services" / "lancamentos"
CONSOLIDADO_DIR = ROOT / "services" / "consolidado"


def free_port() -> int:
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        return sock.getsockname()[1]


def wait_for(url: str, *, timeout: float = 20.0) -> None:
    deadline = time.time() + timeout
    while time.time() < deadline:
        try:
            with urllib.request.urlopen(url):
                return
        except Exception:
            time.sleep(0.5)
    raise RuntimeError(f"Servico nao ficou pronto: {url}")


def start_service(service_dir: Path, port: int) -> subprocess.Popen:
    env = os.environ.copy()
    env["APP_STORAGE_MODE"] = "memory"
    env["APP_BROKER_MODE"] = "memory"
    return subprocess.Popen(
        [
            sys.executable,
            "-c",
            (
                "import sys, uvicorn; "
                f"sys.path.insert(0, r'{service_dir / 'src'}'); "
                "from app.main import app; "
                f"uvicorn.run(app, host='127.0.0.1', port={port})"
            ),
        ],
        cwd=service_dir,
        env=env,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )


def post_json(url: str, payload: dict, *, headers: dict[str, str] | None = None) -> tuple[int, dict]:
    request = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json", **(headers or {})},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request) as response:
            return response.status, json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        return exc.code, json.loads(exc.read().decode("utf-8"))


def get_json(url: str, *, headers: dict[str, str] | None = None) -> tuple[int, dict | list]:
    request = urllib.request.Request(url, headers=headers or {}, method="GET")
    with urllib.request.urlopen(request) as response:
        return response.status, json.loads(response.read().decode("utf-8"))


def derive_event_payload(lancamento_response: dict) -> dict:
    return {
        "id": lancamento_response["id"],
        "business_date": lancamento_response["business_date"],
        "tipo_lancamento_id": lancamento_response["tipo_lancamento_id"],
        "natureza": lancamento_response["natureza"],
        "valor": lancamento_response["valor"],
        "descricao": lancamento_response["descricao"],
        "filial_id": lancamento_response["filial_id"],
        "usuario_id": lancamento_response["usuario_id"],
        "status": lancamento_response["status"],
        "idempotency_key": lancamento_response["idempotency_key"],
        "correlation_id": lancamento_response["correlation_id"],
        "created_at": lancamento_response["created_at"],
    }


def test_queda_do_consolidado_nao_impede_lancamento_e_retomada_reprocessa() -> None:
    lancamentos_port = free_port()
    consolidado_port = free_port()
    lancamentos = start_service(LANCAMENTOS_DIR, lancamentos_port)
    consolidado = start_service(CONSOLIDADO_DIR, consolidado_port)

    try:
        wait_for(f"http://127.0.0.1:{lancamentos_port}/health")
        wait_for(f"http://127.0.0.1:{consolidado_port}/health")

        status, login = post_json(
            f"http://127.0.0.1:{lancamentos_port}/api/auth/login",
            {"email": "operador@local", "senha": "operador123"},
        )
        assert status == 200
        headers = {"Authorization": f"Bearer {login['access_token']}"}

        consolidado.terminate()
        consolidado.wait(timeout=10)

        status, lancamento = post_json(
            f"http://127.0.0.1:{lancamentos_port}/api/lancamentos",
            {
                "business_date": "2026-04-09",
                "tipo_lancamento_id": "tipo-credito-venda",
                "valor": "99.50",
                "descricao": "Integrado sem consolidado",
            },
            headers=headers,
        )
        assert status == 201
        assert {"id", "business_date", "tipo_lancamento_id", "natureza", "filial_id", "usuario_id"} <= set(
            lancamento.keys()
        )

        consolidado = start_service(CONSOLIDADO_DIR, consolidado_port)
        wait_for(f"http://127.0.0.1:{consolidado_port}/health")

        event_payload = derive_event_payload(lancamento)
        status, processed = post_json(
            f"http://127.0.0.1:{consolidado_port}/api/internal/eventos/lancamentos",
            event_payload,
        )
        assert status == 202
        assert processed["processed"] is True

        status, consolidado_geral = get_json(
            f"http://127.0.0.1:{consolidado_port}/api/consolidado?business_date=2026-04-09"
        )
        assert status == 200
        assert consolidado_geral["saldo"] == "99.50"

        status, duplicado = post_json(
            f"http://127.0.0.1:{consolidado_port}/api/internal/eventos/lancamentos",
            event_payload,
        )
        assert status == 202
        assert duplicado["processed"] is False

        status, por_filial = get_json(
            f"http://127.0.0.1:{consolidado_port}/api/consolidado/filiais/filial-centro?business_date=2026-04-09"
        )
        assert status == 200
        assert por_filial["saldo"] == "99.50"
    finally:
        lancamentos.terminate()
        if lancamentos.poll() is None:
            lancamentos.wait(timeout=10)
        consolidado.terminate()
        if consolidado.poll() is None:
            consolidado.wait(timeout=10)

```

## [109] ui/.dockerignore

```
// FILE: ui/.dockerignore
// FULL: c:\Projetos\teste-banco-c4\ui\.dockerignore
// SIZE: 68 bytes
// MTIME: 2026-04-09T16:48:05.463938
// NOTE: Concatenated snapshot for review
node_modules
.next
.next-runtime
next-runtime
coverage
test-results

```

## [110] ui/Dockerfile

```
// FILE: ui/Dockerfile
// FULL: c:\Projetos\teste-banco-c4\ui\Dockerfile
// SIZE: 233 bytes
// MTIME: 2026-04-09T16:48:01.694659
// NOTE: Concatenated snapshot for review
FROM node:20-bookworm

WORKDIR /app

ENV NEXT_TELEMETRY_DISABLED=1

COPY package.json package-lock.json ./
RUN npm ci

COPY . .

RUN npm run build

EXPOSE 3000

CMD ["npx", "next", "start", "--hostname", "0.0.0.0", "--port", "3000"]

```

## [111] ui/README.md

````markdown
# FILE: ui/README.md
# FULL: c:\Projetos\teste-banco-c4\ui\README.md
# SIZE: 275 bytes
# MTIME: 2026-04-09T14:01:35.889275
# NOTE: Concatenated snapshot for review
# ui

Fundacao da UI do MVP em Next.js + TypeScript, com login local previsivel, shell autenticado, guarda de rota simples, cliente HTTP isolado e `data-testid` nos elementos criticos.

## Como rodar

```bash
npm install
npm run dev
```

## Como testar

```bash
npm test
```

````

## [112] ui/app/(protected)/dashboard/page.tsx

```tsx
// FILE: ui/app/(protected)/dashboard/page.tsx
// FULL: c:\Projetos\teste-banco-c4\ui\app\(protected)\dashboard\page.tsx
// SIZE: 140 bytes
// MTIME: 2026-04-09T14:04:51.748893
// NOTE: Concatenated snapshot for review
import { DashboardScreen } from "@/components/dashboard-screen";

export default function DashboardPage() {
  return <DashboardScreen />;
}

```

## [113] ui/app/(protected)/lancamentos/page.tsx

```tsx
// FILE: ui/app/(protected)/lancamentos/page.tsx
// FULL: c:\Projetos\teste-banco-c4\ui\app\(protected)\lancamentos\page.tsx
// SIZE: 148 bytes
// MTIME: 2026-04-09T14:02:59.740031
// NOTE: Concatenated snapshot for review
import { LancamentosScreen } from "@/components/lancamentos-screen";

export default function LancamentosPage() {
  return <LancamentosScreen />;
}

```

## [114] ui/app/(protected)/layout.tsx

```tsx
// FILE: ui/app/(protected)/layout.tsx
// FULL: c:\Projetos\teste-banco-c4\ui\app\(protected)\layout.tsx
// SIZE: 311 bytes
// MTIME: 2026-04-09T13:49:50.530375
// NOTE: Concatenated snapshot for review
import { ReactNode } from "react";

import { AppShell } from "@/components/app-shell";
import { AuthGuard } from "@/components/auth-guard";

export default function ProtectedLayout({ children }: { children: ReactNode }) {
  return (
    <AuthGuard>
      <AppShell>{children}</AppShell>
    </AuthGuard>
  );
}

```

## [115] ui/app/(protected)/tipos/page.tsx

```tsx
// FILE: ui/app/(protected)/tipos/page.tsx
// FULL: c:\Projetos\teste-banco-c4\ui\app\(protected)\tipos\page.tsx
// SIZE: 124 bytes
// MTIME: 2026-04-09T14:03:03.454536
// NOTE: Concatenated snapshot for review
import { TiposScreen } from "@/components/tipos-screen";

export default function TiposPage() {
  return <TiposScreen />;
}

```

## [116] ui/app/globals.css

```css
// FILE: ui/app/globals.css
// FULL: c:\Projetos\teste-banco-c4\ui\app\globals.css
// SIZE: 370 bytes
// MTIME: 2026-04-09T13:48:30.487458
// NOTE: Concatenated snapshot for review
html,
body {
  margin: 0;
  padding: 0;
  font-family: Arial, sans-serif;
  background: #f5f5f5;
  color: #1f2937;
}

* {
  box-sizing: border-box;
}

a {
  color: inherit;
  text-decoration: none;
}

button,
input {
  font: inherit;
}

.page {
  min-height: 100vh;
}

.card {
  background: #ffffff;
  border: 1px solid #d1d5db;
  border-radius: 8px;
  padding: 16px;
}

```

## [117] ui/app/layout.tsx

```tsx
// FILE: ui/app/layout.tsx
// FULL: c:\Projetos\teste-banco-c4\ui\app\layout.tsx
// SIZE: 380 bytes
// MTIME: 2026-04-09T13:48:36.959014
// NOTE: Concatenated snapshot for review
import "./globals.css";
import type { Metadata } from "next";
import { ReactNode } from "react";

export const metadata: Metadata = {
  title: "teste-banco-c4 UI",
  description: "UI MVP para fluxo de caixa diario",
};

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang="pt-BR">
      <body>{children}</body>
    </html>
  );
}

```

## [118] ui/app/login/page.tsx

```tsx
// FILE: ui/app/login/page.tsx
// FULL: c:\Projetos\teste-banco-c4\ui\app\login\page.tsx
// SIZE: 281 bytes
// MTIME: 2026-04-09T13:49:44.190237
// NOTE: Concatenated snapshot for review
import { LoginForm } from "@/components/login-form";

export default function LoginPage() {
  return (
    <main
      className="page"
      data-testid="login-page"
      style={{ display: "grid", placeItems: "center", padding: 24 }}
    >
      <LoginForm />
    </main>
  );
}

```

## [119] ui/app/page.tsx

```tsx
// FILE: ui/app/page.tsx
// FULL: c:\Projetos\teste-banco-c4\ui\app\page.tsx
// SIZE: 106 bytes
// MTIME: 2026-04-09T13:49:38.236288
// NOTE: Concatenated snapshot for review
import { redirect } from "next/navigation";

export default function HomePage() {
  redirect("/login");
}

```

## [120] ui/components/app-shell.tsx

```tsx
// FILE: ui/components/app-shell.tsx
// FULL: c:\Projetos\teste-banco-c4\ui\components\app-shell.tsx
// SIZE: 2046 bytes
// MTIME: 2026-04-09T13:54:26.801610
// NOTE: Concatenated snapshot for review
"use client";

import React from "react";
import Link from "next/link";
import { ReactNode } from "react";

import { clearSession, getSession } from "@/lib/mock-auth";

export function AppShell({ children }: { children: ReactNode }) {
  const session = getSession();

  return (
    <div className="page" data-testid="app-shell">
      <header
        data-testid="app-shell-header"
        style={{
          display: "flex",
          justifyContent: "space-between",
          alignItems: "center",
          padding: "16px 24px",
          background: "#111827",
          color: "#ffffff",
        }}
      >
        <strong>teste-banco-c4</strong>
        <div data-testid="app-shell-user">{session?.nome ?? "Sessao local"}</div>
      </header>
      <div style={{ display: "grid", gridTemplateColumns: "220px 1fr", minHeight: "calc(100vh - 64px)" }}>
        <nav
          data-testid="app-shell-nav"
          style={{ background: "#ffffff", borderRight: "1px solid #d1d5db", padding: 16 }}
        >
          <ul style={{ listStyle: "none", padding: 0, margin: 0, display: "grid", gap: 12 }}>
            <li>
              <Link href="/dashboard" data-testid="nav-dashboard">
                Dashboard
              </Link>
            </li>
            <li>
              <Link href="/lancamentos" data-testid="nav-lancamentos">
                Lancamentos
              </Link>
            </li>
            <li>
              <Link href="/tipos" data-testid="nav-tipos">
                Tipos
              </Link>
            </li>
            <li>
              <button
                type="button"
                data-testid="nav-logout"
                onClick={() => {
                  clearSession();
                  window.location.assign("/login");
                }}
              >
                Sair
              </button>
            </li>
          </ul>
        </nav>
        <main data-testid="app-shell-content" style={{ padding: 24 }}>
          {children}
        </main>
      </div>
    </div>
  );
}

```

## [121] ui/components/auth-guard.tsx

```tsx
// FILE: ui/components/auth-guard.tsx
// FULL: c:\Projetos\teste-banco-c4\ui\components\auth-guard.tsx
// SIZE: 783 bytes
// MTIME: 2026-04-09T14:35:27.031468
// NOTE: Concatenated snapshot for review
"use client";

import React from "react";
import { ReactNode, useEffect, useState } from "react";
import { useRouter } from "next/navigation";

import { getSession, SessionUser } from "@/lib/mock-auth";

export function AuthGuard({ children }: { children: ReactNode }) {
  const router = useRouter();
  const [session, setSession] = useState<SessionUser | null | undefined>(undefined);

  useEffect(() => {
    const current = getSession();
    setSession(current);
    if (!current) {
      router.replace("/login");
    }
  }, [router]);

  if (session === undefined) {
    return <div data-testid="auth-guard-loading">Carregando sessao...</div>;
  }

  if (!session) {
    return <div data-testid="auth-guard-redirecting">Redirecionando...</div>;
  }

  return <>{children}</>;
}

```

## [122] ui/components/dashboard-screen.tsx

```tsx
// FILE: ui/components/dashboard-screen.tsx
// FULL: c:\Projetos\teste-banco-c4\ui\components\dashboard-screen.tsx
// SIZE: 3581 bytes
// MTIME: 2026-04-09T14:19:36.144978
// NOTE: Concatenated snapshot for review
"use client";

import React from "react";
import { useEffect, useState } from "react";

import { DashboardFilialRow, getDashboardResumo } from "@/lib/backend";

export function DashboardScreen() {
  const [businessDate, setBusinessDate] = useState("2026-04-09");
  const [rows, setRows] = useState<DashboardFilialRow[]>([]);
  const [selected, setSelected] = useState<DashboardFilialRow | null>(null);
  const [totals, setTotals] = useState({ total_creditos: 0, total_debitos: 0, saldo: 0 });
  const [error, setError] = useState("");

  async function refresh() {
    try {
      setError("");
      const resumo = await getDashboardResumo(businessDate);
      setRows(resumo.por_filial);
      setTotals({
        total_creditos: resumo.total_creditos,
        total_debitos: resumo.total_debitos,
        saldo: resumo.saldo,
      });
      setSelected(resumo.por_filial[0] ?? null);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Falha ao carregar dashboard.");
    }
  }

  useEffect(() => {
    void refresh();
  }, []);

  return (
    <section style={{ display: "grid", gap: 16 }}>
      <div style={{ display: "flex", gap: 12, alignItems: "center" }}>
        <input data-testid="dashboard-date" value={businessDate} onChange={(e) => setBusinessDate(e.target.value)} />
        <button data-testid="dashboard-refresh" type="button" onClick={() => void refresh()}>
          Refresh
        </button>
      </div>
      {error ? <div data-testid="dashboard-error">{error}</div> : null}
      <div style={{ display: "grid", gridTemplateColumns: "repeat(3, 1fr)", gap: 12 }}>
        <div className="card" data-testid="dashboard-card-creditos">
          Creditos: {totals.total_creditos.toFixed(2)}
        </div>
        <div className="card" data-testid="dashboard-card-debitos">
          Debitos: {totals.total_debitos.toFixed(2)}
        </div>
        <div className="card" data-testid="dashboard-card-saldo">
          Saldo: {totals.saldo.toFixed(2)}
        </div>
      </div>
      <section className="card">
        <table data-testid="dashboard-table">
          <thead>
            <tr>
              <th>Filial</th>
              <th>Saldo</th>
              <th>Qtd</th>
            </tr>
          </thead>
          <tbody>
            {rows.length === 0 ? (
              <tr>
                <td colSpan={3} data-testid="dashboard-empty">
                  Sem dados para a data selecionada.
                </td>
              </tr>
            ) : (
              rows.map((row) => (
                <tr key={row.filial_id}>
                  <td>
                    <button
                      type="button"
                      data-testid={`dashboard-row-${row.filial_id}`}
                      onClick={() => setSelected(row)}
                    >
                      {row.filial_id}
                    </button>
                  </td>
                  <td>{row.saldo.toFixed(2)}</td>
                  <td>{row.quantidade_lancamentos}</td>
                </tr>
              ))
            )}
          </tbody>
        </table>
      </section>
      <section className="card" data-testid="dashboard-drilldown">
        {selected ? (
          <>
            <h2>{selected.filial_id}</h2>
            <p>Creditos: {selected.total_creditos.toFixed(2)}</p>
            <p>Debitos: {selected.total_debitos.toFixed(2)}</p>
            <p>Saldo: {selected.saldo.toFixed(2)}</p>
          </>
        ) : (
          <p>Selecione uma filial para o drilldown.</p>
        )}
      </section>
    </section>
  );
}

```

## [123] ui/components/lancamentos-screen.tsx

```tsx
// FILE: ui/components/lancamentos-screen.tsx
// FULL: c:\Projetos\teste-banco-c4\ui\components\lancamentos-screen.tsx
// SIZE: 3704 bytes
// MTIME: 2026-04-09T14:19:24.867401
// NOTE: Concatenated snapshot for review
"use client";

import React from "react";
import { useEffect, useState } from "react";

import { createLancamento, LancamentoUi, listLancamentos, listTipos, TipoLancamentoUi } from "@/lib/backend";
import { getSession } from "@/lib/mock-auth";

export function LancamentosScreen() {
  const session = getSession();
  const [tipos, setTipos] = useState<TipoLancamentoUi[]>([]);
  const [items, setItems] = useState<LancamentoUi[]>([]);
  const [businessDate, setBusinessDate] = useState("2026-04-09");
  const [tipoId, setTipoId] = useState("");
  const [valor, setValor] = useState("");
  const [descricao, setDescricao] = useState("");
  const [filialId, setFilialId] = useState("filial-centro");
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  async function loadData() {
    const [tiposData, lancamentosData] = await Promise.all([listTipos(), listLancamentos()]);
    setTipos(tiposData.filter((item) => item.ativo));
    setItems(lancamentosData);
    if (!tipoId && tiposData.filter((item) => item.ativo).length > 0) {
      setTipoId(tiposData.filter((item) => item.ativo)[0].id);
    }
  }

  useEffect(() => {
    void loadData();
  }, []);

  async function handleSubmit(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setMessage("");
    setError("");
    try {
      await createLancamento({
        business_date: businessDate,
        tipo_lancamento_id: tipoId,
        valor,
        descricao,
        filial_id: filialId,
      });
      setMessage("Lancamento salvo com sucesso.");
      setValor("");
      setDescricao("");
      await loadData();
    } catch (err) {
      setError(err instanceof Error ? err.message : "Falha ao salvar.");
    }
  }

  return (
    <section style={{ display: "grid", gap: 16 }}>
      <form className="card" onSubmit={handleSubmit} data-testid="lancamento-form" style={{ display: "grid", gap: 12 }}>
        <h1 style={{ margin: 0 }}>Lancamentos</h1>
        <input data-testid="lancamento-data" value={businessDate} onChange={(e) => setBusinessDate(e.target.value)} />
        <select data-testid="lancamento-tipo" value={tipoId} onChange={(e) => setTipoId(e.target.value)}>
          {tipos.map((item) => (
            <option key={item.id} value={item.id}>
              {item.nome}
            </option>
          ))}
        </select>
        <input data-testid="lancamento-valor" value={valor} onChange={(e) => setValor(e.target.value)} placeholder="150.00" />
        <input data-testid="lancamento-descricao" value={descricao} onChange={(e) => setDescricao(e.target.value)} placeholder="Descricao" />
        <input
          data-testid="lancamento-filial"
          value={filialId}
          onChange={(e) => setFilialId(e.target.value)}
          disabled={session?.perfil !== "DONO"}
        />
        {message ? <div data-testid="lancamento-success">{message}</div> : null}
        {error ? <div data-testid="lancamento-error">{error}</div> : null}
        <button data-testid="lancamento-submit" type="submit">
          Salvar
        </button>
      </form>

      <section className="card">
        <h2>Ultimos lancamentos</h2>
        <table data-testid="lancamentos-table">
          <thead>
            <tr>
              <th>Descricao</th>
              <th>Valor</th>
              <th>Filial</th>
            </tr>
          </thead>
          <tbody>
            {items.map((item) => (
              <tr key={item.id}>
                <td>{item.descricao}</td>
                <td>{item.valor}</td>
                <td>{item.filial_id}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </section>
    </section>
  );
}

```

## [124] ui/components/login-form.tsx

```tsx
// FILE: ui/components/login-form.tsx
// FULL: c:\Projetos\teste-banco-c4\ui\components\login-form.tsx
// SIZE: 1827 bytes
// MTIME: 2026-04-09T14:35:20.809262
// NOTE: Concatenated snapshot for review
"use client";

import React from "react";
import { FormEvent, useState } from "react";
import { useRouter } from "next/navigation";

import { loginLocal } from "@/lib/mock-auth";

export function LoginForm() {
  const router = useRouter();
  const [email, setEmail] = useState("");
  const [senha, setSenha] = useState("");
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setError("");
    if (!email || !senha) {
      setError("Preencha email e senha.");
      return;
    }
    setLoading(true);
    try {
      await loginLocal(email, senha);
      router.push("/dashboard");
    } catch (err) {
      setError(err instanceof Error ? err.message : "Falha ao autenticar.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <form className="card" onSubmit={handleSubmit} data-testid="login-form" style={{ width: 360, display: "grid", gap: 12 }}>
      <h1 style={{ margin: 0 }}>Entrar</h1>
      <label>
        Email
        <input
          data-testid="login-email"
          value={email}
          onChange={(event) => setEmail(event.target.value)}
          placeholder="operador@local"
        />
      </label>
      <label>
        Senha
        <input
          data-testid="login-password"
          value={senha}
          onChange={(event) => setSenha(event.target.value)}
          type="password"
          placeholder="operador123"
        />
      </label>
      {error ? (
        <div data-testid="login-error" style={{ color: "#b91c1c" }}>
          {error}
        </div>
      ) : null}
      <button data-testid="login-submit" type="submit" disabled={loading}>
        {loading ? "Entrando..." : "Entrar"}
      </button>
    </form>
  );
}

```

## [125] ui/components/tipos-screen.tsx

```tsx
// FILE: ui/components/tipos-screen.tsx
// FULL: c:\Projetos\teste-banco-c4\ui\components\tipos-screen.tsx
// SIZE: 2978 bytes
// MTIME: 2026-04-09T14:19:31.885491
// NOTE: Concatenated snapshot for review
"use client";

import React from "react";
import { useEffect, useState } from "react";

import { createTipo, inativarTipo, listTipos, TipoLancamentoUi } from "@/lib/backend";

export function TiposScreen() {
  const [items, setItems] = useState<TipoLancamentoUi[]>([]);
  const [nome, setNome] = useState("");
  const [natureza, setNatureza] = useState<"DEBITO" | "CREDITO">("DEBITO");
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  async function loadData() {
    setItems(await listTipos());
  }

  useEffect(() => {
    void loadData();
  }, []);

  async function handleSubmit(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setMessage("");
    setError("");
    try {
      await createTipo({ nome, natureza, ativo: true });
      setNome("");
      setNatureza("DEBITO");
      setMessage("Tipo cadastrado com sucesso.");
      await loadData();
    } catch (err) {
      setError(err instanceof Error ? err.message : "Falha ao cadastrar tipo.");
    }
  }

  return (
    <section style={{ display: "grid", gap: 16 }}>
      <form className="card" onSubmit={handleSubmit} data-testid="tipo-form" style={{ display: "grid", gap: 12 }}>
        <h1 style={{ margin: 0 }}>Catalogo de tipos</h1>
        <input data-testid="tipo-nome" value={nome} onChange={(e) => setNome(e.target.value)} placeholder="Nome do tipo" />
        <select data-testid="tipo-natureza" value={natureza} onChange={(e) => setNatureza(e.target.value as "DEBITO" | "CREDITO")}>
          <option value="DEBITO">DEBITO</option>
          <option value="CREDITO">CREDITO</option>
        </select>
        {message ? <div data-testid="tipo-success">{message}</div> : null}
        {error ? <div data-testid="tipo-error">{error}</div> : null}
        <button data-testid="tipo-submit" type="submit">
          Cadastrar tipo
        </button>
      </form>

      <section className="card">
        <h2>Tipos existentes</h2>
        <table data-testid="tipos-table">
          <thead>
            <tr>
              <th>Nome</th>
              <th>Natureza</th>
              <th>Status</th>
              <th>Acoes</th>
            </tr>
          </thead>
          <tbody>
            {items.map((item) => (
              <tr key={item.id}>
                <td>{item.nome}</td>
                <td>{item.natureza}</td>
                <td>{item.ativo ? "Ativo" : "Inativo"}</td>
                <td>
                  <button
                    type="button"
                    data-testid={`tipo-inativar-${item.id}`}
                    disabled={!item.ativo}
                    onClick={async () => {
                      await inativarTipo(item.id);
                      await loadData();
                    }}
                  >
                    Inativar
                  </button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </section>
    </section>
  );
}

```

## [126] ui/lib/backend.ts

```ts
// FILE: ui/lib/backend.ts
// FULL: c:\Projetos\teste-banco-c4\ui\lib\backend.ts
// SIZE: 2741 bytes
// MTIME: 2026-04-09T14:50:41.635110
// NOTE: Concatenated snapshot for review
// SECURITY: Content redacted due to secret patterns: TOKEN
import { apiGet, apiPatch, apiPost } from "./http";
import { getAccessToken } from "./mock-auth";

export type TipoLancamentoUi = {
  id: string;
  nome: string;
  natureza: "DEBITO" | "CREDITO";
  ativo: boolean;
  created_at?: string;
};

export type LancamentoUi = {
  id: string;
  business_date: string;
  tipo_lancamento_id: string;
  natureza?: "DEBITO" | "CREDITO";
  valor: string;
  descricao: string;
  filial_id: string;
  usuario_id: string;
  created_at?: string;
};

export type DashboardFilialRow = {
  filial_id: string;
  total_creditos: number;
  total_debitos: number;
  saldo: number;
  quantidade_lancamentos: number;
};

export type DashboardResumo = {
  total_creditos: number;
  total_debitos: number;
  saldo: number;
  por_filial: DashboardFilialRow[];
};

function requireToken(): string {
  const token = REDACTED:TOKEN
  if (!token) {
    throw new Error("Sessao invalida.");
  }
  return token;
}

export async function listTipos(): Promise<TipoLancamentoUi[]> {
  return apiGet<TipoLancamentoUi[]>("/api/tipos-lancamento", { token: REDACTED:TOKEN });
}

export async function createTipo(input: Omit<TipoLancamentoUi, "id">): Promise<TipoLancamentoUi> {
  return apiPost<TipoLancamentoUi>("/api/tipos-lancamento", input, { token: REDACTED:TOKEN });
}

export async function inativarTipo(id: string): Promise<void> {
  await apiPatch(`/api/tipos-lancamento/${id}`, { ativo: false }, { token: REDACTED:TOKEN });
}

export async function listLancamentos(): Promise<LancamentoUi[]> {
  return apiGet<LancamentoUi[]>("/api/lancamentos", { token: REDACTED:TOKEN });
}

export async function createLancamento(
  input: Omit<LancamentoUi, "id" | "usuario_id">,
): Promise<LancamentoUi> {
  return apiPost<LancamentoUi>("/api/lancamentos", input, { token: REDACTED:TOKEN });
}

export async function getDashboardResumo(businessDate: string): Promise<DashboardResumo> {
  const geral = await apiGet<{
    total_creditos: string;
    total_debitos: string;
    saldo: string;
  }>(`/api/consolidado?business_date=${businessDate}`);

  const porFilial = await apiGet<
    Array<{
      filial_id: string;
      total_creditos: string;
      total_debitos: string;
      saldo: string;
      quantidade_lancamentos: number;
    }>
  >(`/api/consolidado/filiais?business_date=${businessDate}`);

  return {
    total_creditos: Number(geral.total_creditos),
    total_debitos: Number(geral.total_debitos),
    saldo: Number(geral.saldo),
    por_filial: porFilial.map((item) => ({
      filial_id: item.filial_id,
      total_creditos: Number(item.total_creditos),
      total_debitos: Number(item.total_debitos),
      saldo: Number(item.saldo),
      quantidade_lancamentos: item.quantidade_lancamentos,
    })),
  };
}

```

## [127] ui/lib/env.ts

```ts
// FILE: ui/lib/env.ts
// FULL: c:\Projetos\teste-banco-c4\ui\lib\env.ts
// SIZE: 213 bytes
// MTIME: 2026-04-09T14:18:38.463545
// NOTE: Concatenated snapshot for review
export const appEnv = {
  lancamentosApiUrl: process.env.NEXT_PUBLIC_LANCAMENTOS_API_URL ?? "http://localhost:8000",
  consolidadoApiUrl: process.env.NEXT_PUBLIC_CONSOLIDADO_API_URL ?? "http://localhost:8001",
};

```

## [128] ui/lib/http.ts

```ts
// FILE: ui/lib/http.ts
// FULL: c:\Projetos\teste-banco-c4\ui\lib\http.ts
// SIZE: 1512 bytes
// MTIME: 2026-04-09T14:50:33.575136
// NOTE: Concatenated snapshot for review
export async function apiGet<T>(
  path: string,
  options?: { token?: string },
): Promise<T> {
  const response = await fetch(path, {
    headers: {
      "Content-Type": "application/json",
      ...(options?.token ? { Authorization: `Bearer ${options.token}` } : {}),
    },
  });
  if (!response.ok) {
    throw new Error("Falha ao consultar API.");
  }
  return (await response.json()) as T;
}

export async function apiPost<T>(
  path: string,
  body: unknown,
  options?: { token?: string },
): Promise<T> {
  const response = await fetch(path, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      ...(options?.token ? { Authorization: `Bearer ${options.token}` } : {}),
    },
    body: JSON.stringify(body),
  });
  if (!response.ok) {
    const payload = await response.json().catch(() => null);
    throw new Error(payload?.detail ?? "Falha ao enviar requisicao.");
  }
  return (await response.json()) as T;
}

export async function apiPatch<T>(
  path: string,
  body: unknown,
  options?: { token?: string },
): Promise<T> {
  const response = await fetch(path, {
    method: "PATCH",
    headers: {
      "Content-Type": "application/json",
      ...(options?.token ? { Authorization: `Bearer ${options.token}` } : {}),
    },
    body: JSON.stringify(body),
  });
  if (!response.ok) {
    const payload = await response.json().catch(() => null);
    throw new Error(payload?.detail ?? "Falha ao atualizar recurso.");
  }
  return (await response.json()) as T;
}

```

## [129] ui/lib/mock-auth.ts

```ts
// FILE: ui/lib/mock-auth.ts
// FULL: c:\Projetos\teste-banco-c4\ui\lib\mock-auth.ts
// SIZE: 1474 bytes
// MTIME: 2026-04-09T14:19:04.597059
// NOTE: Concatenated snapshot for review
// SECURITY: Content redacted due to secret patterns: TOKEN
import { apiPost } from "./http";

export type SessionUser = {
  id: string;
  nome: string;
  email: string;
  perfil: "OPERADOR" | "SUPERVISOR" | "DONO";
  filial_id?: string;
  access_token?: string;
};

const SESSION_KEY = "teste-banco-c4.session";

type LoginResponse = {
  access_token: string;
  token_type: string;
  expires_in: number;
  user: {
    id: string;
    nome: string;
    email: string;
    perfil: "OPERADOR" | "SUPERVISOR" | "DONO";
    filial_id: string;
  };
};

export async function loginLocal(email: string, senha: string): Promise<SessionUser> {
  const payload = await apiPost<LoginResponse>("/api/auth/login", { email, senha });
  const sessionUser: SessionUser = {
    id: payload.user.id,
    nome: payload.user.nome,
    email: payload.user.email,
    perfil: payload.user.perfil,
    filial_id: payload.user.filial_id,
    access_token: REDACTED:TOKEN
  };
  window.localStorage.setItem(SESSION_KEY, JSON.stringify(sessionUser));
  return sessionUser;
}

export function getSession(): SessionUser | null {
  if (typeof window === "undefined") {
    return null;
  }
  const raw = window.localStorage.getItem(SESSION_KEY);
  if (!raw) {
    return null;
  }
  return JSON.parse(raw) as SessionUser;
}

export function clearSession(): void {
  if (typeof window !== "undefined") {
    window.localStorage.removeItem(SESSION_KEY);
  }
}

export function getAccessToken(): string | null {
  return getSession()?.access_token ?? null;
}

```

## [130] ui/lib/mock-backend.ts

```ts
// FILE: ui/lib/mock-backend.ts
// FULL: c:\Projetos\teste-banco-c4\ui\lib\mock-backend.ts
// SIZE: 4429 bytes
// MTIME: 2026-04-09T14:04:29.258365
// NOTE: Concatenated snapshot for review
import { getSession } from "./mock-auth";

export type TipoLancamentoUi = {
  id: string;
  nome: string;
  natureza: "DEBITO" | "CREDITO";
  ativo: boolean;
};

export type LancamentoUi = {
  id: string;
  business_date: string;
  tipo_lancamento_id: string;
  valor: string;
  descricao: string;
  filial_id: string;
  usuario_id: string;
};

export type DashboardFilialRow = {
  filial_id: string;
  total_creditos: number;
  total_debitos: number;
  saldo: number;
  quantidade_lancamentos: number;
};

export type DashboardResumo = {
  total_creditos: number;
  total_debitos: number;
  saldo: number;
  por_filial: DashboardFilialRow[];
};

const TIPOS_KEY = "teste-banco-c4.tipos";
const LANCAMENTOS_KEY = "teste-banco-c4.lancamentos";

const defaultTipos: TipoLancamentoUi[] = [
  { id: "tipo-credito-venda", nome: "Venda", natureza: "CREDITO", ativo: true },
  { id: "tipo-debito-fornecedor", nome: "Fornecedor", natureza: "DEBITO", ativo: true },
];

function generateId(prefix: string): string {
  if (typeof crypto !== "undefined" && typeof crypto.randomUUID === "function") {
    return `${prefix}-${crypto.randomUUID()}`;
  }
  return `${prefix}-${Math.random().toString(16).slice(2)}`;
}

function readStorage<T>(key: string, fallback: T): T {
  const raw = window.localStorage.getItem(key);
  if (!raw) {
    window.localStorage.setItem(key, JSON.stringify(fallback));
    return fallback;
  }
  return JSON.parse(raw) as T;
}

function writeStorage<T>(key: string, value: T): void {
  window.localStorage.setItem(key, JSON.stringify(value));
}

export async function listTipos(): Promise<TipoLancamentoUi[]> {
  return readStorage(TIPOS_KEY, defaultTipos);
}

export async function createTipo(input: Omit<TipoLancamentoUi, "id">): Promise<TipoLancamentoUi> {
  if (!input.nome) {
    throw new Error("Nome do tipo e obrigatorio.");
  }
  const current = readStorage(TIPOS_KEY, defaultTipos);
  const next = {
    id: generateId("tipo"),
    ...input,
  };
  writeStorage(TIPOS_KEY, [next, ...current]);
  return next;
}

export async function inativarTipo(id: string): Promise<void> {
  const current = readStorage(TIPOS_KEY, defaultTipos);
  writeStorage(
    TIPOS_KEY,
    current.map((item) => (item.id === id ? { ...item, ativo: false } : item)),
  );
}

export async function listLancamentos(): Promise<LancamentoUi[]> {
  return readStorage(LANCAMENTOS_KEY, []);
}

export async function createLancamento(input: Omit<LancamentoUi, "id" | "usuario_id">): Promise<LancamentoUi> {
  if (!input.business_date || !input.tipo_lancamento_id || !input.valor) {
    throw new Error("Preencha data, tipo e valor.");
  }
  const session = getSession();
  if (!session) {
    throw new Error("Sessao invalida.");
  }
  const current = readStorage<LancamentoUi[]>(LANCAMENTOS_KEY, []);
  const next: LancamentoUi = {
    id: generateId("lanc"),
    usuario_id: session.id,
    ...input,
  };
  writeStorage(LANCAMENTOS_KEY, [next, ...current]);
  return next;
}

export function resetMockBackend(): void {
  window.localStorage.removeItem(TIPOS_KEY);
  window.localStorage.removeItem(LANCAMENTOS_KEY);
}

export async function getDashboardResumo(businessDate: string): Promise<DashboardResumo> {
  const [tipos, lancamentos] = await Promise.all([listTipos(), listLancamentos()]);
  const tipoNatureza = new Map(tipos.map((item) => [item.id, item.natureza]));
  const rows = new Map<string, DashboardFilialRow>();
  let totalCreditos = 0;
  let totalDebitos = 0;

  for (const item of lancamentos.filter((entry) => entry.business_date === businessDate)) {
    const natureza = tipoNatureza.get(item.tipo_lancamento_id) ?? "CREDITO";
    const valor = Number(item.valor);
    const current = rows.get(item.filial_id) ?? {
      filial_id: item.filial_id,
      total_creditos: 0,
      total_debitos: 0,
      saldo: 0,
      quantidade_lancamentos: 0,
    };

    if (natureza === "CREDITO") {
      current.total_creditos += valor;
      current.saldo += valor;
      totalCreditos += valor;
    } else {
      current.total_debitos += valor;
      current.saldo -= valor;
      totalDebitos += valor;
    }
    current.quantidade_lancamentos += 1;
    rows.set(item.filial_id, current);
  }

  return {
    total_creditos: totalCreditos,
    total_debitos: totalDebitos,
    saldo: totalCreditos - totalDebitos,
    por_filial: Array.from(rows.values()).sort((a, b) => a.filial_id.localeCompare(b.filial_id)),
  };
}

```

## [131] ui/lib/server-proxy.ts

```ts
// FILE: ui/lib/server-proxy.ts
// FULL: c:\Projetos\teste-banco-c4\ui\lib\server-proxy.ts
// SIZE: 1080 bytes
// MTIME: 2026-04-09T14:50:55.638776
// NOTE: Concatenated snapshot for review
import { NextRequest, NextResponse } from "next/server";

import { appEnv } from "./env";

type Target = "lancamentos" | "consolidado";

function baseUrl(target: Target): string {
  return target === "lancamentos" ? appEnv.lancamentosApiUrl : appEnv.consolidadoApiUrl;
}

export async function proxyRequest(
  request: NextRequest,
  target: Target,
  targetPath: string,
): Promise<NextResponse> {
  const url = `${baseUrl(target)}${targetPath}`;
  const headers = new Headers();
  headers.set("Content-Type", "application/json");
  const authorization = request.headers.get("authorization");
  if (authorization) {
    headers.set("Authorization", authorization);
  }

  const response = await fetch(url, {
    method: request.method,
    headers,
    body: ["GET", "HEAD"].includes(request.method) ? undefined : await request.text(),
    cache: "no-store",
  });

  const text = await response.text();
  return new NextResponse(text, {
    status: response.status,
    headers: {
      "Content-Type": response.headers.get("content-type") ?? "application/json",
    },
  });
}

```

## [132] ui/next-env.d.ts

```ts
// FILE: ui/next-env.d.ts
// FULL: c:\Projetos\teste-banco-c4\ui\next-env.d.ts
// SIZE: 269 bytes
// MTIME: 2026-04-09T16:46:37.599760
// NOTE: Concatenated snapshot for review
/// <reference types="next" />
/// <reference types="next/image-types/global" />
/// <reference path="./next-runtime/types/routes.d.ts" />

// NOTE: This file should not be edited
// see https://nextjs.org/docs/app/api-reference/config/typescript for more information.

```

## [133] ui/next-runtime/app-build-manifest.json

```json
// FILE: ui/next-runtime/app-build-manifest.json
// FULL: c:\Projetos\teste-banco-c4\ui\next-runtime\app-build-manifest.json
// SIZE: 17 bytes
// MTIME: 2026-04-09T16:46:44.207663
// NOTE: Concatenated snapshot for review
{
  "pages": {}
}
```

## [134] ui/next-runtime/build-manifest.json

```json
// FILE: ui/next-runtime/build-manifest.json
// FULL: c:\Projetos\teste-banco-c4\ui\next-runtime\build-manifest.json
// SIZE: 321 bytes
// MTIME: 2026-04-09T16:46:44.206663
// NOTE: Concatenated snapshot for review
{
  "polyfillFiles": [
    "static/chunks/polyfills.js"
  ],
  "devFiles": [],
  "ampDevFiles": [],
  "lowPriorityFiles": [
    "static/development/_buildManifest.js",
    "static/development/_ssgManifest.js"
  ],
  "rootMainFiles": [],
  "rootMainFilesTree": {},
  "pages": {
    "/_app": []
  },
  "ampFirstPages": []
}
```

## [135] ui/next-runtime/cache/.rscinfo

```
// FILE: ui/next-runtime/cache/.rscinfo
// FULL: c:\Projetos\teste-banco-c4\ui\next-runtime\cache\.rscinfo
// SIZE: 102 bytes
// MTIME: 2026-04-09T16:46:42.421594
// NOTE: Concatenated snapshot for review
{"encryption.key":"EHqOH5ddR6FNaHLoJINtkCYW6Zdx9fRbHpYZpIF9Rcg=","encryption.expire_at":1776973602419}
```

## [136] ui/next-runtime/cache/next-devtools-config.json

```json
// FILE: ui/next-runtime/cache/next-devtools-config.json
// FULL: c:\Projetos\teste-banco-c4\ui\next-runtime\cache\next-devtools-config.json
// SIZE: 2 bytes
// MTIME: 2026-04-09T16:46:34.577061
// NOTE: Concatenated snapshot for review
{}
```

## [137] ui/next-runtime/react-loadable-manifest.json

```json
// FILE: ui/next-runtime/react-loadable-manifest.json
// FULL: c:\Projetos\teste-banco-c4\ui\next-runtime\react-loadable-manifest.json
// SIZE: 2 bytes
// MTIME: 2026-04-09T16:46:44.201668
// NOTE: Concatenated snapshot for review
{}
```

## [138] ui/next-runtime/server/app-paths-manifest.json

```json
// FILE: ui/next-runtime/server/app-paths-manifest.json
// FULL: c:\Projetos\teste-banco-c4\ui\next-runtime\server\app-paths-manifest.json
// SIZE: 2 bytes
// MTIME: 2026-04-09T16:46:44.728233
// NOTE: Concatenated snapshot for review
{}
```

## [139] ui/next-runtime/server/interception-route-rewrite-manifest.js

```js
// FILE: ui/next-runtime/server/interception-route-rewrite-manifest.js
// FULL: c:\Projetos\teste-banco-c4\ui\next-runtime\server\interception-route-rewrite-manifest.js
// SIZE: 47 bytes
// MTIME: 2026-04-09T16:46:44.973588
// NOTE: Concatenated snapshot for review
self.__INTERCEPTION_ROUTE_REWRITE_MANIFEST="[]"
```

## [140] ui/next-runtime/server/middleware-build-manifest.js

```js
// FILE: ui/next-runtime/server/middleware-build-manifest.js
// FULL: c:\Projetos\teste-banco-c4\ui\next-runtime\server\middleware-build-manifest.js
// SIZE: 446 bytes
// MTIME: 2026-04-09T16:46:44.208169
// NOTE: Concatenated snapshot for review
globalThis.__BUILD_MANIFEST = {
  "polyfillFiles": [
    "static/chunks/polyfills.js"
  ],
  "devFiles": [],
  "ampDevFiles": [],
  "lowPriorityFiles": [],
  "rootMainFiles": [],
  "rootMainFilesTree": {},
  "pages": {
    "/_app": []
  },
  "ampFirstPages": []
};
globalThis.__BUILD_MANIFEST.lowPriorityFiles = [
"/static/" + process.env.__NEXT_BUILD_ID + "/_buildManifest.js",
,"/static/" + process.env.__NEXT_BUILD_ID + "/_ssgManifest.js",

];
```

## [141] ui/next-runtime/server/middleware-manifest.json

```json
// FILE: ui/next-runtime/server/middleware-manifest.json
// FULL: c:\Projetos\teste-banco-c4\ui\next-runtime\server\middleware-manifest.json
// SIZE: 83 bytes
// MTIME: 2026-04-09T16:46:44.973588
// NOTE: Concatenated snapshot for review
{
  "version": 3,
  "middleware": {},
  "functions": {},
  "sortedMiddleware": []
}
```

## [142] ui/next-runtime/server/middleware-react-loadable-manifest.js

```js
// FILE: ui/next-runtime/server/middleware-react-loadable-manifest.js
// FULL: c:\Projetos\teste-banco-c4\ui\next-runtime\server\middleware-react-loadable-manifest.js
// SIZE: 35 bytes
// MTIME: 2026-04-09T16:46:44.208169
// NOTE: Concatenated snapshot for review
self.__REACT_LOADABLE_MANIFEST="{}"
```

## [143] ui/next-runtime/server/next-font-manifest.js

```js
// FILE: ui/next-runtime/server/next-font-manifest.js
// FULL: c:\Projetos\teste-banco-c4\ui\next-runtime\server\next-font-manifest.js
// SIZE: 113 bytes
// MTIME: 2026-04-09T16:46:44.208169
// NOTE: Concatenated snapshot for review
self.__NEXT_FONT_MANIFEST="{\"pages\":{},\"app\":{},\"appUsingSizeAdjust\":false,\"pagesUsingSizeAdjust\":false}"
```

## [144] ui/next-runtime/server/next-font-manifest.json

```json
// FILE: ui/next-runtime/server/next-font-manifest.json
// FULL: c:\Projetos\teste-banco-c4\ui\next-runtime\server\next-font-manifest.json
// SIZE: 77 bytes
// MTIME: 2026-04-09T16:46:44.208169
// NOTE: Concatenated snapshot for review
{"pages":{},"app":{},"appUsingSizeAdjust":false,"pagesUsingSizeAdjust":false}
```

## [145] ui/next-runtime/server/pages-manifest.json

```json
// FILE: ui/next-runtime/server/pages-manifest.json
// FULL: c:\Projetos\teste-banco-c4\ui\next-runtime\server\pages-manifest.json
// SIZE: 2 bytes
// MTIME: 2026-04-09T16:46:44.728233
// NOTE: Concatenated snapshot for review
{}
```

## [146] ui/next-runtime/server/server-reference-manifest.js

```js
// FILE: ui/next-runtime/server/server-reference-manifest.js
// FULL: c:\Projetos\teste-banco-c4\ui\next-runtime\server\server-reference-manifest.js
// SIZE: 140 bytes
// MTIME: 2026-04-09T16:46:44.735772
// NOTE: Concatenated snapshot for review
self.__RSC_SERVER_MANIFEST="{\n  \"node\": {},\n  \"edge\": {},\n  \"encryptionKey\": \"process.env.NEXT_SERVER_ACTIONS_ENCRYPTION_KEY\"\n}"
```

## [147] ui/next-runtime/server/server-reference-manifest.json

```json
// FILE: ui/next-runtime/server/server-reference-manifest.json
// FULL: c:\Projetos\teste-banco-c4\ui\next-runtime\server\server-reference-manifest.json
// SIZE: 97 bytes
// MTIME: 2026-04-09T16:46:44.735772
// NOTE: Concatenated snapshot for review
{
  "node": {},
  "edge": {},
  "encryptionKey": "EHqOH5ddR6FNaHLoJINtkCYW6Zdx9fRbHpYZpIF9Rcg="
}
```

## [148] ui/next-runtime/static/chunks/polyfills.js

```js
// FILE: ui/next-runtime/static/chunks/polyfills.js
// FULL: c:\Projetos\teste-banco-c4\ui\next-runtime\static\chunks\polyfills.js
// SIZE: 112594 bytes
// MTIME: 2026-04-09T16:46:44.277281
// NOTE: Concatenated snapshot for review
// SECURITY: Content redacted due to secret patterns: PASSWORD
!function(){var t="undefined"!=typeof globalThis?globalThis:"undefined"!=typeof window?window:"undefined"!=typeof global?global:"undefined"!=typeof self?self:{};function e(t){var e={exports:{}};return t(e,e.exports),e.exports}var r,n,o=function(t){return t&&t.Math===Math&&t},i=o("object"==typeof globalThis&&globalThis)||o("object"==typeof window&&window)||o("object"==typeof self&&self)||o("object"==typeof t&&t)||o("object"==typeof t&&t)||function(){return this}()||Function("return this")(),a=function(t){try{return!!t()}catch(t){return!0}},u=!a(function(){return 7!==Object.defineProperty({},1,{get:function(){return 7}})[1]}),s=!a(function(){var t=function(){}.bind();return"function"!=typeof t||t.hasOwnProperty("prototype")}),c=Function.prototype.call,f=s?c.bind(c):function(){return c.apply(c,arguments)},l={}.propertyIsEnumerable,h=Object.getOwnPropertyDescriptor,p=h&&!l.call({1:2},1)?function(t){var e=h(this,t);return!!e&&e.enumerable}:l,v={f:p},d=function(t,e){return{enumerable:!(1&t),configurable:!(2&t),writable:!(4&t),value:e}},g=Function.prototype,y=g.call,m=s&&g.bind.bind(y,y),b=s?m:function(t){return function(){return y.apply(t,arguments)}},w=b({}.toString),S=b("".slice),E=function(t){return S(w(t),8,-1)},O=Object,x=b("".split),R=a(function(){return!O("z").propertyIsEnumerable(0)})?function(t){return"String"===E(t)?x(t,""):O(t)}:O,P=function(t){return null==t},A=TypeError,j=function(t){if(P(t))throw new A("Can't call method on "+t);return t},k=function(t){return R(j(t))},I="object"==typeof document&&document.all,T=void 0===I&&void 0!==I?function(t){return"function"==typeof t||t===I}:function(t){return"function"==typeof t},M=function(t){return"object"==typeof t?null!==t:T(t)},L=function(t,e){return arguments.length<2?T(r=i[t])?r:void 0:i[t]&&i[t][e];var r},U=b({}.isPrototypeOf),N=i.navigator,C=N&&N.userAgent,_=C?String(C):"",F=i.process,B=i.Deno,D=F&&F.versions||B&&B.version,z=D&&D.v8;z&&(n=(r=z.split("."))[0]>0&&r[0]<4?1:+(r[0]+r[1])),!n&&_&&(!(r=_.match(/Edge\/(\d+)/))||r[1]>=74)&&(r=_.match(/Chrome\/(\d+)/))&&(n=+r[1]);var W=n,q=i.String,H=!!Object.getOwnPropertySymbols&&!a(function(){var t=Symbol("symbol detection");return!q(t)||!(Object(t)instanceof Symbol)||!Symbol.sham&&W&&W<41}),$=H&&!Symbol.sham&&"symbol"==typeof Symbol.iterator,K=Object,G=$?function(t){return"symbol"==typeof t}:function(t){var e=L("Symbol");return T(e)&&U(e.prototype,K(t))},V=String,Y=function(t){try{return V(t)}catch(t){return"Object"}},X=TypeError,J=function(t){if(T(t))return t;throw new X(Y(t)+" is not a function")},Q=function(t,e){var r=t[e];return P(r)?void 0:J(r)},Z=TypeError,tt=Object.defineProperty,et=function(t,e){try{tt(i,t,{value:e,configurable:!0,writable:!0})}catch(r){i[t]=e}return e},rt=e(function(t){var e="__core-js_shared__",r=t.exports=i[e]||et(e,{});(r.versions||(r.versions=[])).push({version:"3.38.1",mode:"global",copyright:"© 2014-2024 Denis Pushkarev (zloirock.ru)",license:"https://github.com/zloirock/core-js/blob/v3.38.1/LICENSE",source:"https://github.com/zloirock/core-js"})}),nt=function(t,e){return rt[t]||(rt[t]=e||{})},ot=Object,it=function(t){return ot(j(t))},at=b({}.hasOwnProperty),ut=Object.hasOwn||function(t,e){return at(it(t),e)},st=0,ct=Math.random(),ft=b(1..toString),lt=function(t){return"Symbol("+(void 0===t?"":t)+")_"+ft(++st+ct,36)},ht=i.Symbol,pt=nt("wks"),vt=$?ht.for||ht:ht&&ht.withoutSetter||lt,dt=function(t){return ut(pt,t)||(pt[t]=H&&ut(ht,t)?ht[t]:vt("Symbol."+t)),pt[t]},gt=TypeError,yt=dt("toPrimitive"),mt=function(t,e){if(!M(t)||G(t))return t;var r,n=Q(t,yt);if(n){if(void 0===e&&(e="default"),r=f(n,t,e),!M(r)||G(r))return r;throw new gt("Can't convert object to primitive value")}return void 0===e&&(e="number"),function(t,e){var r,n;if("string"===e&&T(r=t.toString)&&!M(n=f(r,t)))return n;if(T(r=t.valueOf)&&!M(n=f(r,t)))return n;if("string"!==e&&T(r=t.toString)&&!M(n=f(r,t)))return n;throw new Z("Can't convert object to primitive value")}(t,e)},bt=function(t){var e=mt(t,"string");return G(e)?e:e+""},wt=i.document,St=M(wt)&&M(wt.createElement),Et=function(t){return St?wt.createElement(t):{}},Ot=!u&&!a(function(){return 7!==Object.defineProperty(Et("div"),"a",{get:function(){return 7}}).a}),xt=Object.getOwnPropertyDescriptor,Rt={f:u?xt:function(t,e){if(t=k(t),e=bt(e),Ot)try{return xt(t,e)}catch(t){}if(ut(t,e))return d(!f(v.f,t,e),t[e])}},Pt=u&&a(function(){return 42!==Object.defineProperty(function(){},"prototype",{value:42,writable:!1}).prototype}),At=String,jt=TypeError,kt=function(t){if(M(t))return t;throw new jt(At(t)+" is not an object")},It=TypeError,Tt=Object.defineProperty,Mt=Object.getOwnPropertyDescriptor,Lt="enumerable",Ut="configurable",Nt="writable",Ct={f:u?Pt?function(t,e,r){if(kt(t),e=bt(e),kt(r),"function"==typeof t&&"prototype"===e&&"value"in r&&Nt in r&&!r[Nt]){var n=Mt(t,e);n&&n[Nt]&&(t[e]=r.value,r={configurable:Ut in r?r[Ut]:n[Ut],enumerable:Lt in r?r[Lt]:n[Lt],writable:!1})}return Tt(t,e,r)}:Tt:function(t,e,r){if(kt(t),e=bt(e),kt(r),Ot)try{return Tt(t,e,r)}catch(t){}if("get"in r||"set"in r)throw new It("Accessors not supported");return"value"in r&&(t[e]=r.value),t}},_t=u?function(t,e,r){return Ct.f(t,e,d(1,r))}:function(t,e,r){return t[e]=r,t},Ft=Function.prototype,Bt=u&&Object.getOwnPropertyDescriptor,Dt=ut(Ft,"name"),zt={EXISTS:Dt,PROPER:Dt&&"something"===function(){}.name,CONFIGURABLE:Dt&&(!u||u&&Bt(Ft,"name").configurable)},Wt=b(Function.toString);T(rt.inspectSource)||(rt.inspectSource=function(t){return Wt(t)});var qt,Ht,$t,Kt=rt.inspectSource,Gt=i.WeakMap,Vt=T(Gt)&&/native code/.test(String(Gt)),Yt=nt("keys"),Xt=function(t){return Yt[t]||(Yt[t]=lt(t))},Jt={},Qt="Object already initialized",Zt=i.TypeError;if(Vt||rt.state){var te=rt.state||(rt.state=new(0,i.WeakMap));te.get=te.get,te.has=te.has,te.set=te.set,qt=function(t,e){if(te.has(t))throw new Zt(Qt);return e.facade=t,te.set(t,e),e},Ht=function(t){return te.get(t)||{}},$t=function(t){return te.has(t)}}else{var ee=Xt("state");Jt[ee]=!0,qt=function(t,e){if(ut(t,ee))throw new Zt(Qt);return e.facade=t,_t(t,ee,e),e},Ht=function(t){return ut(t,ee)?t[ee]:{}},$t=function(t){return ut(t,ee)}}var re,ne={set:qt,get:Ht,has:$t,enforce:function(t){return $t(t)?Ht(t):qt(t,{})},getterFor:function(t){return function(e){var r;if(!M(e)||(r=Ht(e)).type!==t)throw new Zt("Incompatible receiver, "+t+" required");return r}}},oe=e(function(t){var e=zt.CONFIGURABLE,r=ne.enforce,n=ne.get,o=String,i=Object.defineProperty,s=b("".slice),c=b("".replace),f=b([].join),l=u&&!a(function(){return 8!==i(function(){},"length",{value:8}).length}),h=String(String).split("String"),p=t.exports=function(t,n,a){"Symbol("===s(o(n),0,7)&&(n="["+c(o(n),/^Symbol\(([^)]*)\).*$/,"$1")+"]"),a&&a.getter&&(n="get "+n),a&&a.setter&&(n="set "+n),(!ut(t,"name")||e&&t.name!==n)&&(u?i(t,"name",{value:n,configurable:!0}):t.name=n),l&&a&&ut(a,"arity")&&t.length!==a.arity&&i(t,"length",{value:a.arity});try{a&&ut(a,"constructor")&&a.constructor?u&&i(t,"prototype",{writable:!1}):t.prototype&&(t.prototype=void 0)}catch(t){}var p=r(t);return ut(p,"source")||(p.source=f(h,"string"==typeof n?n:"")),t};Function.prototype.toString=p(function(){return T(this)&&n(this).source||Kt(this)},"toString")}),ie=function(t,e,r,n){n||(n={});var o=n.enumerable,i=void 0!==n.name?n.name:e;if(T(r)&&oe(r,i,n),n.global)o?t[e]=r:et(e,r);else{try{n.unsafe?t[e]&&(o=!0):delete t[e]}catch(t){}o?t[e]=r:Ct.f(t,e,{value:r,enumerable:!1,configurable:!n.nonConfigurable,writable:!n.nonWritable})}return t},ae=Math.ceil,ue=Math.floor,se=Math.trunc||function(t){var e=+t;return(e>0?ue:ae)(e)},ce=function(t){var e=+t;return e!=e||0===e?0:se(e)},fe=Math.max,le=Math.min,he=function(t,e){var r=ce(t);return r<0?fe(r+e,0):le(r,e)},pe=Math.min,ve=function(t){var e=ce(t);return e>0?pe(e,9007199254740991):0},de=function(t){return ve(t.length)},ge=function(t){return function(e,r,n){var o=k(e),i=de(o);if(0===i)return!t&&-1;var a,u=he(n,i);if(t&&r!=r){for(;i>u;)if((a=o[u++])!=a)return!0}else for(;i>u;u++)if((t||u in o)&&o[u]===r)return t||u||0;return!t&&-1}},ye={includes:ge(!0),indexOf:ge(!1)},me=ye.indexOf,be=b([].push),we=function(t,e){var r,n=k(t),o=0,i=[];for(r in n)!ut(Jt,r)&&ut(n,r)&&be(i,r);for(;e.length>o;)ut(n,r=e[o++])&&(~me(i,r)||be(i,r));return i},Se=["constructor","hasOwnProperty","isPrototypeOf","propertyIsEnumerable","toLocaleString","toString","valueOf"],Ee=Se.concat("length","prototype"),Oe={f:Object.getOwnPropertyNames||function(t){return we(t,Ee)}},xe={f:Object.getOwnPropertySymbols},Re=b([].concat),Pe=L("Reflect","ownKeys")||function(t){var e=Oe.f(kt(t)),r=xe.f;return r?Re(e,r(t)):e},Ae=function(t,e,r){for(var n=Pe(e),o=Ct.f,i=Rt.f,a=0;a<n.length;a++){var u=n[a];ut(t,u)||r&&ut(r,u)||o(t,u,i(e,u))}},je=/#|\.prototype\./,ke=function(t,e){var r=Te[Ie(t)];return r===Le||r!==Me&&(T(e)?a(e):!!e)},Ie=ke.normalize=function(t){return String(t).replace(je,".").toLowerCase()},Te=ke.data={},Me=ke.NATIVE="N",Le=ke.POLYFILL="P",Ue=ke,Ne=Rt.f,Ce=function(t,e){var r,n,o,a,u,s=t.target,c=t.global,f=t.stat;if(r=c?i:f?i[s]||et(s,{}):i[s]&&i[s].prototype)for(n in e){if(a=e[n],o=t.dontCallGetSet?(u=Ne(r,n))&&u.value:r[n],!Ue(c?n:s+(f?".":"#")+n,t.forced)&&void 0!==o){if(typeof a==typeof o)continue;Ae(a,o)}(t.sham||o&&o.sham)&&_t(a,"sham",!0),ie(r,n,a,t)}},_e=Object.keys||function(t){return we(t,Se)},Fe=u&&!Pt?Object.defineProperties:function(t,e){kt(t);for(var r,n=k(e),o=_e(e),i=o.length,a=0;i>a;)Ct.f(t,r=o[a++],n[r]);return t},Be={f:Fe},De=L("document","documentElement"),ze="prototype",We="script",qe=Xt("IE_PROTO"),He=function(){},$e=function(t){return"<"+We+">"+t+"</"+We+">"},Ke=function(t){t.write($e("")),t.close();var e=t.parentWindow.Object;return t=null,e},Ge=function(){try{re=new ActiveXObject("htmlfile")}catch(t){}var t,e,r;Ge="undefined"!=typeof document?document.domain&&re?Ke(re):(e=Et("iframe"),r="java"+We+":",e.style.display="none",De.appendChild(e),e.src=String(r),(t=e.contentWindow.document).open(),t.write($e("document.F=Object")),t.close(),t.F):Ke(re);for(var n=Se.length;n--;)delete Ge[ze][Se[n]];return Ge()};Jt[qe]=!0;var Ve=Object.create||function(t,e){var r;return null!==t?(He[ze]=kt(t),r=new He,He[ze]=null,r[qe]=t):r=Ge(),void 0===e?r:Be.f(r,e)},Ye=Ct.f,Xe=dt("unscopables"),Je=Array.prototype;void 0===Je[Xe]&&Ye(Je,Xe,{configurable:!0,value:Ve(null)});var Qe=function(t){Je[Xe][t]=!0};Ce({target:"Array",proto:!0},{at:function(t){var e=it(this),r=de(e),n=ce(t),o=n>=0?n:r+n;return o<0||o>=r?void 0:e[o]}}),Qe("at");var Ze=function(t,e){return b(i[t].prototype[e])},tr=(Ze("Array","at"),TypeError),er=function(t,e){if(!delete t[e])throw new tr("Cannot delete property "+Y(e)+" of "+Y(t))},rr=Math.min,nr=[].copyWithin||function(t,e){var r=it(this),n=de(r),o=he(t,n),i=he(e,n),a=arguments.length>2?arguments[2]:void 0,u=rr((void 0===a?n:he(a,n))-i,n-o),s=1;for(i<o&&o<i+u&&(s=-1,i+=u-1,o+=u-1);u-- >0;)i in r?r[o]=r[i]:er(r,o),o+=s,i+=s;return r};Ce({target:"Array",proto:!0},{copyWithin:nr}),Qe("copyWithin"),Ze("Array","copyWithin"),Ce({target:"Array",proto:!0},{fill:function(t){for(var e=it(this),r=de(e),n=arguments.length,o=he(n>1?arguments[1]:void 0,r),i=n>2?arguments[2]:void 0,a=void 0===i?r:he(i,r);a>o;)e[o++]=t;return e}}),Qe("fill"),Ze("Array","fill");var or=function(t){if("Function"===E(t))return b(t)},ir=or(or.bind),ar=function(t,e){return J(t),void 0===e?t:s?ir(t,e):function(){return t.apply(e,arguments)}},ur=Array.isArray||function(t){return"Array"===E(t)},sr={};sr[dt("toStringTag")]="z";var cr="[object z]"===String(sr),fr=dt("toStringTag"),lr=Object,hr="Arguments"===E(function(){return arguments}()),pr=cr?E:function(t){var e,r,n;return void 0===t?"Undefined":null===t?"Null":"string"==typeof(r=function(t,e){try{return t[e]}catch(t){}}(e=lr(t),fr))?r:hr?E(e):"Object"===(n=E(e))&&T(e.callee)?"Arguments":n},vr=function(){},dr=L("Reflect","construct"),gr=/^\s*(?:class|function)\b/,yr=b(gr.exec),mr=!gr.test(vr),br=function(t){if(!T(t))return!1;try{return dr(vr,[],t),!0}catch(t){return!1}},wr=function(t){if(!T(t))return!1;switch(pr(t)){case"AsyncFunction":case"GeneratorFunction":case"AsyncGeneratorFunction":return!1}try{return mr||!!yr(gr,Kt(t))}catch(t){return!0}};wr.sham=!0;var Sr=!dr||a(function(){var t;return br(br.call)||!br(Object)||!br(function(){t=!0})||t})?wr:br,Er=dt("species"),Or=Array,xr=function(t,e){return new(function(t){var e;return ur(t)&&(Sr(e=t.constructor)&&(e===Or||ur(e.prototype))||M(e)&&null===(e=e[Er]))&&(e=void 0),void 0===e?Or:e}(t))(0===e?0:e)},Rr=b([].push),Pr=function(t){var e=1===t,r=2===t,n=3===t,o=4===t,i=6===t,a=7===t,u=5===t||i;return function(s,c,f,l){for(var h,p,v=it(s),d=R(v),g=de(d),y=ar(c,f),m=0,b=l||xr,w=e?b(s,g):r||a?b(s,0):void 0;g>m;m++)if((u||m in d)&&(p=y(h=d[m],m,v),t))if(e)w[m]=p;else if(p)switch(t){case 3:return!0;case 5:return h;case 6:return m;case 2:Rr(w,h)}else switch(t){case 4:return!1;case 7:Rr(w,h)}return i?-1:n||o?o:w}},Ar={forEach:Pr(0),map:Pr(1),filter:Pr(2),some:Pr(3),every:Pr(4),find:Pr(5),findIndex:Pr(6),filterReject:Pr(7)},jr=Ar.find,kr="find",Ir=!0;kr in[]&&Array(1)[kr](function(){Ir=!1}),Ce({target:"Array",proto:!0,forced:Ir},{find:function(t){return jr(this,t,arguments.length>1?arguments[1]:void 0)}}),Qe(kr),Ze("Array","find");var Tr=Ar.findIndex,Mr="findIndex",Lr=!0;Mr in[]&&Array(1)[Mr](function(){Lr=!1}),Ce({target:"Array",proto:!0,forced:Lr},{findIndex:function(t){return Tr(this,t,arguments.length>1?arguments[1]:void 0)}}),Qe(Mr),Ze("Array","findIndex");var Ur=TypeError,Nr=function(t){if(t>9007199254740991)throw Ur("Maximum allowed index exceeded");return t},Cr=function(t,e,r,n,o,i,a,u){for(var s,c,f=o,l=0,h=!!a&&ar(a,u);l<n;)l in r&&(s=h?h(r[l],l,e):r[l],i>0&&ur(s)?(c=de(s),f=Cr(t,e,s,c,f,i-1)-1):(Nr(f+1),t[f]=s),f++),l++;return f},_r=Cr;Ce({target:"Array",proto:!0},{flatMap:function(t){var e,r=it(this),n=de(r);return J(t),(e=xr(r,0)).length=_r(e,r,r,n,0,1,t,arguments.length>1?arguments[1]:void 0),e}}),Qe("flatMap"),Ze("Array","flatMap"),Ce({target:"Array",proto:!0},{flat:function(){var t=arguments.length?arguments[0]:void 0,e=it(this),r=de(e),n=xr(e,0);return n.length=_r(n,e,e,r,0,void 0===t?1:ce(t)),n}}),Qe("flat"),Ze("Array","flat");var Fr,Br,Dr,zr=String,Wr=function(t){if("Symbol"===pr(t))throw new TypeError("Cannot convert a Symbol value to a string");return zr(t)},qr=b("".charAt),Hr=b("".charCodeAt),$r=b("".slice),Kr=function(t){return function(e,r){var n,o,i=Wr(j(e)),a=ce(r),u=i.length;return a<0||a>=u?t?"":void 0:(n=Hr(i,a))<55296||n>56319||a+1===u||(o=Hr(i,a+1))<56320||o>57343?t?qr(i,a):n:t?$r(i,a,a+2):o-56320+(n-55296<<10)+65536}},Gr={codeAt:Kr(!1),charAt:Kr(!0)},Vr=!a(function(){function t(){}return t.prototype.constructor=null,Object.getPrototypeOf(new t)!==t.prototype}),Yr=Xt("IE_PROTO"),Xr=Object,Jr=Xr.prototype,Qr=Vr?Xr.getPrototypeOf:function(t){var e=it(t);if(ut(e,Yr))return e[Yr];var r=e.constructor;return T(r)&&e instanceof r?r.prototype:e instanceof Xr?Jr:null},Zr=dt("iterator"),tn=!1;[].keys&&("next"in(Dr=[].keys())?(Br=Qr(Qr(Dr)))!==Object.prototype&&(Fr=Br):tn=!0);var en=!M(Fr)||a(function(){var t={};return Fr[Zr].call(t)!==t});en&&(Fr={}),T(Fr[Zr])||ie(Fr,Zr,function(){return this});var rn={IteratorPrototype:Fr,BUGGY_SAFARI_ITERATORS:tn},nn=Ct.f,on=dt("toStringTag"),an=function(t,e,r){t&&!r&&(t=t.prototype),t&&!ut(t,on)&&nn(t,on,{configurable:!0,value:e})},un={},sn=rn.IteratorPrototype,cn=function(){return this},fn=function(t,e,r,n){var o=e+" Iterator";return t.prototype=Ve(sn,{next:d(+!n,r)}),an(t,o,!1),un[o]=cn,t},ln=function(t,e,r){try{return b(J(Object.getOwnPropertyDescriptor(t,e)[r]))}catch(t){}},hn=String,pn=TypeError,vn=function(t){if(function(t){return M(t)||null===t}(t))return t;throw new pn("Can't set "+hn(t)+" as a prototype")},dn=Object.setPrototypeOf||("__proto__"in{}?function(){var t,e=!1,r={};try{(t=ln(Object.prototype,"__proto__","set"))(r,[]),e=r instanceof Array}catch(t){}return function(r,n){return j(r),vn(n),M(r)?(e?t(r,n):r.__proto__=n,r):r}}():void 0),gn=zt.PROPER,yn=zt.CONFIGURABLE,mn=rn.IteratorPrototype,bn=rn.BUGGY_SAFARI_ITERATORS,wn=dt("iterator"),Sn="keys",En="values",On="entries",xn=function(){return this},Rn=function(t,e,r,n,o,i,a){fn(r,e,n);var u,s,c,l=function(t){if(t===o&&g)return g;if(!bn&&t&&t in v)return v[t];switch(t){case Sn:case En:case On:return function(){return new r(this,t)}}return function(){return new r(this)}},h=e+" Iterator",p=!1,v=t.prototype,d=v[wn]||v["@@iterator"]||o&&v[o],g=!bn&&d||l(o),y="Array"===e&&v.entries||d;if(y&&(u=Qr(y.call(new t)))!==Object.prototype&&u.next&&(Qr(u)!==mn&&(dn?dn(u,mn):T(u[wn])||ie(u,wn,xn)),an(u,h,!0)),gn&&o===En&&d&&d.name!==En&&(yn?_t(v,"name",En):(p=!0,g=function(){return f(d,this)})),o)if(s={values:l(En),keys:i?g:l(Sn),entries:l(On)},a)for(c in s)(bn||p||!(c in v))&&ie(v,c,s[c]);else Ce({target:e,proto:!0,forced:bn||p},s);return v[wn]!==g&&ie(v,wn,g,{name:o}),un[e]=g,s},Pn=function(t,e){return{value:t,done:e}},An=Gr.charAt,jn="String Iterator",kn=ne.set,In=ne.getterFor(jn);Rn(String,"String",function(t){kn(this,{type:jn,string:Wr(t),index:0})},function(){var t,e=In(this),r=e.string,n=e.index;return n>=r.length?Pn(void 0,!0):(t=An(r,n),e.index+=t.length,Pn(t,!1))});var Tn=function(t,e,r){var n,o;kt(t);try{if(!(n=Q(t,"return"))){if("throw"===e)throw r;return r}n=f(n,t)}catch(t){o=!0,n=t}if("throw"===e)throw r;if(o)throw n;return kt(n),r},Mn=function(t,e,r,n){try{return n?e(kt(r)[0],r[1]):e(r)}catch(e){Tn(t,"throw",e)}},Ln=dt("iterator"),Un=Array.prototype,Nn=function(t){return void 0!==t&&(un.Array===t||Un[Ln]===t)},Cn=function(t,e,r){u?Ct.f(t,e,d(0,r)):t[e]=r},_n=dt("iterator"),Fn=function(t){if(!P(t))return Q(t,_n)||Q(t,"@@iterator")||un[pr(t)]},Bn=TypeError,Dn=function(t,e){var r=arguments.length<2?Fn(t):e;if(J(r))return kt(f(r,t));throw new Bn(Y(t)+" is not iterable")},zn=Array,Wn=function(t){var e=it(t),r=Sr(this),n=arguments.length,o=n>1?arguments[1]:void 0,i=void 0!==o;i&&(o=ar(o,n>2?arguments[2]:void 0));var a,u,s,c,l,h,p=Fn(e),v=0;if(!p||this===zn&&Nn(p))for(a=de(e),u=r?new this(a):zn(a);a>v;v++)h=i?o(e[v],v):e[v],Cn(u,v,h);else for(u=r?new this:[],l=(c=Dn(e,p)).next;!(s=f(l,c)).done;v++)h=i?Mn(c,o,[s.value,v],!0):s.value,Cn(u,v,h);return u.length=v,u},qn=dt("iterator"),Hn=!1;try{var $n=0,Kn={next:function(){return{done:!!$n++}},return:function(){Hn=!0}};Kn[qn]=function(){return this},Array.from(Kn,function(){throw 2})}catch(t){}var Gn=function(t,e){try{if(!e&&!Hn)return!1}catch(t){return!1}var r=!1;try{var n={};n[qn]=function(){return{next:function(){return{done:r=!0}}}},t(n)}catch(t){}return r},Vn=!Gn(function(t){Array.from(t)});Ce({target:"Array",stat:!0,forced:Vn},{from:Wn});var Yn=i,Xn=ye.includes,Jn=a(function(){return!Array(1).includes()});Ce({target:"Array",proto:!0,forced:Jn},{includes:function(t){return Xn(this,t,arguments.length>1?arguments[1]:void 0)}}),Qe("includes"),Ze("Array","includes");var Qn=Ct.f,Zn="Array Iterator",to=ne.set,eo=ne.getterFor(Zn),ro=Rn(Array,"Array",function(t,e){to(this,{type:Zn,target:k(t),index:0,kind:e})},function(){var t=eo(this),e=t.target,r=t.index++;if(!e||r>=e.length)return t.target=null,Pn(void 0,!0);switch(t.kind){case"keys":return Pn(r,!1);case"values":return Pn(e[r],!1)}return Pn([r,e[r]],!1)},"values"),no=un.Arguments=un.Array;if(Qe("keys"),Qe("values"),Qe("entries"),u&&"values"!==no.name)try{Qn(no,"name",{value:"values"})}catch(t){}cr||ie(Object.prototype,"toString",cr?{}.toString:function(){return"[object "+pr(this)+"]"},{unsafe:!0}),Ze("Array","values");var oo=Array,io=a(function(){function t(){}return!(oo.of.call(t)instanceof t)});Ce({target:"Array",stat:!0,forced:io},{of:function(){for(var t=0,e=arguments.length,r=new(Sr(this)?this:oo)(e);e>t;)Cn(r,t,arguments[t++]);return r.length=e,r}});var ao=dt("hasInstance"),uo=Function.prototype;ao in uo||Ct.f(uo,ao,{value:oe(function(t){if(!T(this)||!M(t))return!1;var e=this.prototype;return M(e)?U(e,t):t instanceof this},ao)}),dt("hasInstance");var so=function(t,e,r){return r.get&&oe(r.get,e,{getter:!0}),r.set&&oe(r.set,e,{setter:!0}),Ct.f(t,e,r)},co=zt.EXISTS,fo=Function.prototype,lo=b(fo.toString),ho=/function\b(?:\s|\/\*[\S\s]*?\*\/|\/\/[^\n\r]*[\n\r]+)*([^\s(/]*)/,po=b(ho.exec);u&&!co&&so(fo,"name",{configurable:!0,get:function(){try{return po(ho,lo(this))[1]}catch(t){return""}}});var vo=b([].slice),go=Oe.f,yo="object"==typeof window&&window&&Object.getOwnPropertyNames?Object.getOwnPropertyNames(window):[],mo={f:function(t){return yo&&"Window"===E(t)?function(t){try{return go(t)}catch(t){return vo(yo)}}(t):go(k(t))}},bo=a(function(){if("function"==typeof ArrayBuffer){var t=new ArrayBuffer(8);Object.isExtensible(t)&&Object.defineProperty(t,"a",{value:8})}}),wo=Object.isExtensible,So=a(function(){wo(1)})||bo?function(t){return!!M(t)&&(!bo||"ArrayBuffer"!==E(t))&&(!wo||wo(t))}:wo,Eo=!a(function(){return Object.isExtensible(Object.preventExtensions({}))}),Oo=e(function(t){var e=Ct.f,r=!1,n=lt("meta"),o=0,i=function(t){e(t,n,{value:{objectID:"O"+o++,weakData:{}}})},a=t.exports={enable:function(){a.enable=function(){},r=!0;var t=Oe.f,e=b([].splice),o={};o[n]=1,t(o).length&&(Oe.f=function(r){for(var o=t(r),i=0,a=o.length;i<a;i++)if(o[i]===n){e(o,i,1);break}return o},Ce({target:"Object",stat:!0,forced:!0},{getOwnPropertyNames:mo.f}))},fastKey:function(t,e){if(!M(t))return"symbol"==typeof t?t:("string"==typeof t?"S":"P")+t;if(!ut(t,n)){if(!So(t))return"F";if(!e)return"E";i(t)}return t[n].objectID},getWeakData:function(t,e){if(!ut(t,n)){if(!So(t))return!0;if(!e)return!1;i(t)}return t[n].weakData},onFreeze:function(t){return Eo&&r&&So(t)&&!ut(t,n)&&i(t),t}};Jt[n]=!0}),xo=TypeError,Ro=function(t,e){this.stopped=t,this.result=e},Po=Ro.prototype,Ao=function(t,e,r){var n,o,i,a,u,s,c,l=!(!r||!r.AS_ENTRIES),h=!(!r||!r.IS_RECORD),p=!(!r||!r.IS_ITERATOR),v=!(!r||!r.INTERRUPTED),d=ar(e,r&&r.that),g=function(t){return n&&Tn(n,"normal",t),new Ro(!0,t)},y=function(t){return l?(kt(t),v?d(t[0],t[1],g):d(t[0],t[1])):v?d(t,g):d(t)};if(h)n=t.iterator;else if(p)n=t;else{if(!(o=Fn(t)))throw new xo(Y(t)+" is not iterable");if(Nn(o)){for(i=0,a=de(t);a>i;i++)if((u=y(t[i]))&&U(Po,u))return u;return new Ro(!1)}n=Dn(t,o)}for(s=h?t.next:n.next;!(c=f(s,n)).done;){try{u=y(c.value)}catch(t){Tn(n,"throw",t)}if("object"==typeof u&&u&&U(Po,u))return u}return new Ro(!1)},jo=TypeError,ko=function(t,e){if(U(e,t))return t;throw new jo("Incorrect invocation")},Io=function(t,e,r){var n,o;return dn&&T(n=e.constructor)&&n!==r&&M(o=n.prototype)&&o!==r.prototype&&dn(t,o),t},To=function(t,e,r){var n=-1!==t.indexOf("Map"),o=-1!==t.indexOf("Weak"),u=n?"set":"add",s=i[t],c=s&&s.prototype,f=s,l={},h=function(t){var e=b(c[t]);ie(c,t,"add"===t?function(t){return e(this,0===t?0:t),this}:"delete"===t?function(t){return!(o&&!M(t))&&e(this,0===t?0:t)}:"get"===t?function(t){return o&&!M(t)?void 0:e(this,0===t?0:t)}:"has"===t?function(t){return!(o&&!M(t))&&e(this,0===t?0:t)}:function(t,r){return e(this,0===t?0:t,r),this})};if(Ue(t,!T(s)||!(o||c.forEach&&!a(function(){(new s).entries().next()}))))f=r.getConstructor(e,t,n,u),Oo.enable();else if(Ue(t,!0)){var p=new f,v=p[u](o?{}:-0,1)!==p,d=a(function(){p.has(1)}),g=Gn(function(t){new s(t)}),y=!o&&a(function(){for(var t=new s,e=5;e--;)t[u](e,e);return!t.has(-0)});g||((f=e(function(t,e){ko(t,c);var r=Io(new s,t,f);return P(e)||Ao(e,r[u],{that:r,AS_ENTRIES:n}),r})).prototype=c,c.constructor=f),(d||y)&&(h("delete"),h("has"),n&&h("get")),(y||v)&&h(u),o&&c.clear&&delete c.clear}return l[t]=f,Ce({global:!0,constructor:!0,forced:f!==s},l),an(f,t),o||r.setStrong(f,t,n),f},Mo=function(t,e,r){for(var n in e)ie(t,n,e[n],r);return t},Lo=dt("species"),Uo=function(t){var e=L(t);u&&e&&!e[Lo]&&so(e,Lo,{configurable:!0,get:function(){return this}})},No=Oo.fastKey,Co=ne.set,_o=ne.getterFor,Fo={getConstructor:function(t,e,r,n){var o=t(function(t,o){ko(t,i),Co(t,{type:e,index:Ve(null),first:null,last:null,size:0}),u||(t.size=0),P(o)||Ao(o,t[n],{that:t,AS_ENTRIES:r})}),i=o.prototype,a=_o(e),s=function(t,e,r){var n,o,i=a(t),s=c(t,e);return s?s.value=r:(i.last=s={index:o=No(e,!0),key:e,value:r,previous:n=i.last,next:null,removed:!1},i.first||(i.first=s),n&&(n.next=s),u?i.size++:t.size++,"F"!==o&&(i.index[o]=s)),t},c=function(t,e){var r,n=a(t),o=No(e);if("F"!==o)return n.index[o];for(r=n.first;r;r=r.next)if(r.key===e)return r};return Mo(i,{clear:function(){for(var t=a(this),e=t.first;e;)e.removed=!0,e.previous&&(e.previous=e.previous.next=null),e=e.next;t.first=t.last=null,t.index=Ve(null),u?t.size=0:this.size=0},delete:function(t){var e=this,r=a(e),n=c(e,t);if(n){var o=n.next,i=n.previous;delete r.index[n.index],n.removed=!0,i&&(i.next=o),o&&(o.previous=i),r.first===n&&(r.first=o),r.last===n&&(r.last=i),u?r.size--:e.size--}return!!n},forEach:function(t){for(var e,r=a(this),n=ar(t,arguments.length>1?arguments[1]:void 0);e=e?e.next:r.first;)for(n(e.value,e.key,this);e&&e.removed;)e=e.previous},has:function(t){return!!c(this,t)}}),Mo(i,r?{get:function(t){var e=c(this,t);return e&&e.value},set:function(t,e){return s(this,0===t?0:t,e)}}:{add:function(t){return s(this,t=0===t?0:t,t)}}),u&&so(i,"size",{configurable:!0,get:function(){return a(this).size}}),o},setStrong:function(t,e,r){var n=e+" Iterator",o=_o(e),i=_o(n);Rn(t,e,function(t,e){Co(this,{type:n,target:t,state:o(t),kind:e,last:null})},function(){for(var t=i(this),e=t.kind,r=t.last;r&&r.removed;)r=r.previous;return t.target&&(t.last=r=r?r.next:t.state.first)?Pn("keys"===e?r.key:"values"===e?r.value:[r.key,r.value],!1):(t.target=null,Pn(void 0,!0))},r?"entries":"values",!r,!0),Uo(e)}};To("Map",function(t){return function(){return t(this,arguments.length?arguments[0]:void 0)}},Fo);var Bo=Map.prototype,Do={Map:Map,set:b(Bo.set),get:b(Bo.get),has:b(Bo.has),remove:b(Bo.delete),proto:Bo},zo=Do.Map,Wo=Do.has,qo=Do.get,Ho=Do.set,$o=b([].push),Ko=a(function(){return 1!==zo.groupBy("ab",function(t){return t}).get("a").length});Ce({target:"Map",stat:!0,forced:Ko},{groupBy:function(t,e){j(t),J(e);var r=new zo,n=0;return Ao(t,function(t){var o=e(t,n++);Wo(r,o)?$o(qo(r,o),t):Ho(r,o,[t])}),r}});var Go={CSSRuleList:0,CSSStyleDeclaration:0,CSSValueList:0,ClientRectList:0,DOMRectList:0,DOMStringList:0,DOMTokenList:1,DataTransferItemList:0,FileList:0,HTMLAllCollection:0,HTMLCollection:0,HTMLFormElement:0,HTMLSelectElement:0,MediaList:0,MimeTypeArray:0,NamedNodeMap:0,NodeList:1,PaintRequestList:0,Plugin:0,PluginArray:0,SVGLengthList:0,SVGNumberList:0,SVGPathSegList:0,SVGPointList:0,SVGStringList:0,SVGTransformList:0,SourceBufferList:0,StyleSheetList:0,TextTrackCueList:0,TextTrackList:0,TouchList:0},Vo=Et("span").classList,Yo=Vo&&Vo.constructor&&Vo.constructor.prototype,Xo=Yo===Object.prototype?void 0:Yo,Jo=dt("iterator"),Qo=ro.values,Zo=function(t,e){if(t){if(t[Jo]!==Qo)try{_t(t,Jo,Qo)}catch(e){t[Jo]=Qo}if(an(t,e,!0),Go[e])for(var r in ro)if(t[r]!==ro[r])try{_t(t,r,ro[r])}catch(e){t[r]=ro[r]}}};for(var ti in Go)Zo(i[ti]&&i[ti].prototype,ti);Zo(Xo,"DOMTokenList");var ei=function(t,e,r){return function(n){var o=it(n),i=arguments.length,a=i>1?arguments[1]:void 0,u=void 0!==a,s=u?ar(a,i>2?arguments[2]:void 0):void 0,c=new t,f=0;return Ao(o,function(t){var n=u?s(t,f++):t;r?e(c,kt(n)[0],n[1]):e(c,n)}),c}};Ce({target:"Map",stat:!0,forced:!0},{from:ei(Do.Map,Do.set,!0)});var ri=function(t,e,r){return function(){for(var n=new t,o=arguments.length,i=0;i<o;i++){var a=arguments[i];r?e(n,kt(a)[0],a[1]):e(n,a)}return n}};Ce({target:"Map",stat:!0,forced:!0},{of:ri(Do.Map,Do.set,!0)});var ni=Do.has,oi=function(t){return ni(t),t},ii=Do.remove;Ce({target:"Map",proto:!0,real:!0,forced:!0},{deleteAll:function(){for(var t,e=oi(this),r=!0,n=0,o=arguments.length;n<o;n++)t=ii(e,arguments[n]),r=r&&t;return!!r}});var ai=Do.get,ui=Do.has,si=Do.set;Ce({target:"Map",proto:!0,real:!0,forced:!0},{emplace:function(t,e){var r,n,o=oi(this);return ui(o,t)?(r=ai(o,t),"update"in e&&(r=e.update(r,t,o),si(o,t,r)),r):(n=e.insert(t,o),si(o,t,n),n)}});var ci=function(t,e,r){for(var n,o,i=r?t:t.iterator,a=t.next;!(n=f(a,i)).done;)if(void 0!==(o=e(n.value)))return o},fi=Do.Map,li=Do.proto,hi=b(li.forEach),pi=b(li.entries),vi=pi(new fi).next,di=function(t,e,r){return r?ci({iterator:pi(t),next:vi},function(t){return e(t[1],t[0])}):hi(t,e)};Ce({target:"Map",proto:!0,real:!0,forced:!0},{every:function(t){var e=oi(this),r=ar(t,arguments.length>1?arguments[1]:void 0);return!1!==di(e,function(t,n){if(!r(t,n,e))return!1},!0)}});var gi=Do.Map,yi=Do.set;Ce({target:"Map",proto:!0,real:!0,forced:!0},{filter:function(t){var e=oi(this),r=ar(t,arguments.length>1?arguments[1]:void 0),n=new gi;return di(e,function(t,o){r(t,o,e)&&yi(n,o,t)}),n}}),Ce({target:"Map",proto:!0,real:!0,forced:!0},{find:function(t){var e=oi(this),r=ar(t,arguments.length>1?arguments[1]:void 0),n=di(e,function(t,n){if(r(t,n,e))return{value:t}},!0);return n&&n.value}}),Ce({target:"Map",proto:!0,real:!0,forced:!0},{findKey:function(t){var e=oi(this),r=ar(t,arguments.length>1?arguments[1]:void 0),n=di(e,function(t,n){if(r(t,n,e))return{key:n}},!0);return n&&n.key}}),Ce({target:"Map",proto:!0,real:!0,forced:!0},{includes:function(t){return!0===di(oi(this),function(e){if((r=e)===(n=t)||r!=r&&n!=n)return!0;var r,n},!0)}});var mi=Do.Map;Ce({target:"Map",stat:!0,forced:!0},{keyBy:function(t,e){var r=new(T(this)?this:mi);J(e);var n=J(r.set);return Ao(t,function(t){f(n,r,e(t),t)}),r}}),Ce({target:"Map",proto:!0,real:!0,forced:!0},{keyOf:function(t){var e=di(oi(this),function(e,r){if(e===t)return{key:r}},!0);return e&&e.key}});var bi=Do.Map,wi=Do.set;Ce({target:"Map",proto:!0,real:!0,forced:!0},{mapKeys:function(t){var e=oi(this),r=ar(t,arguments.length>1?arguments[1]:void 0),n=new bi;return di(e,function(t,o){wi(n,r(t,o,e),t)}),n}});var Si=Do.Map,Ei=Do.set;Ce({target:"Map",proto:!0,real:!0,forced:!0},{mapValues:function(t){var e=oi(this),r=ar(t,arguments.length>1?arguments[1]:void 0),n=new Si;return di(e,function(t,o){Ei(n,o,r(t,o,e))}),n}});var Oi=Do.set;Ce({target:"Map",proto:!0,real:!0,arity:1,forced:!0},{merge:function(t){for(var e=oi(this),r=arguments.length,n=0;n<r;)Ao(arguments[n++],function(t,r){Oi(e,t,r)},{AS_ENTRIES:!0});return e}});var xi=TypeError;Ce({target:"Map",proto:!0,real:!0,forced:!0},{reduce:function(t){var e=oi(this),r=arguments.length<2,n=r?void 0:arguments[1];if(J(t),di(e,function(o,i){r?(r=!1,n=o):n=t(n,o,i,e)}),r)throw new xi("Reduce of empty map with no initial value");return n}}),Ce({target:"Map",proto:!0,real:!0,forced:!0},{some:function(t){var e=oi(this),r=ar(t,arguments.length>1?arguments[1]:void 0);return!0===di(e,function(t,n){if(r(t,n,e))return!0},!0)}});var Ri=TypeError,Pi=Do.get,Ai=Do.has,ji=Do.set;Ce({target:"Map",proto:!0,real:!0,forced:!0},{update:function(t,e){var r=oi(this),n=arguments.length;J(e);var o=Ai(r,t);if(!o&&n<3)throw new Ri("Updating absent value");var i=o?Pi(r,t):J(n>2?arguments[2]:void 0)(t,r);return ji(r,t,e(i,t,r)),r}});var ki=TypeError,Ii=function(t,e){var r,n=kt(this),o=J(n.get),i=J(n.has),a=J(n.set),u=arguments.length>2?arguments[2]:void 0;if(!T(e)&&!T(u))throw new ki("At least one callback required");return f(i,n,t)?(r=f(o,n,t),T(e)&&(r=e(r),f(a,n,t,r))):T(u)&&(r=u(),f(a,n,t,r)),r};Ce({target:"Map",proto:!0,real:!0,forced:!0},{upsert:Ii}),Ce({target:"Map",proto:!0,real:!0,name:"upsert",forced:!0},{updateOrInsert:Ii});var Ti=b(1..valueOf),Mi="\t\n\v\f\r                　\u2028\u2029\ufeff",Li=b("".replace),Ui=RegExp("^["+Mi+"]+"),Ni=RegExp("(^|[^"+Mi+"])["+Mi+"]+$"),Ci=function(t){return function(e){var r=Wr(j(e));return 1&t&&(r=Li(r,Ui,"")),2&t&&(r=Li(r,Ni,"$1")),r}},_i={start:Ci(1),end:Ci(2),trim:Ci(3)},Fi=Oe.f,Bi=Rt.f,Di=Ct.f,zi=_i.trim,Wi="Number",qi=i[Wi],Hi=qi.prototype,$i=i.TypeError,Ki=b("".slice),Gi=b("".charCodeAt),Vi=Ue(Wi,!qi(" 0o1")||!qi("0b1")||qi("+0x1")),Yi=function(t){var e,r=arguments.length<1?0:qi(function(t){var e=mt(t,"number");return"bigint"==typeof e?e:function(t){var e,r,n,o,i,a,u,s,c=mt(t,"number");if(G(c))throw new $i("Cannot convert a Symbol value to a number");if("string"==typeof c&&c.length>2)if(c=zi(c),43===(e=Gi(c,0))||45===e){if(88===(r=Gi(c,2))||120===r)return NaN}else if(48===e){switch(Gi(c,1)){case 66:case 98:n=2,o=49;break;case 79:case 111:n=8,o=55;break;default:return+c}for(a=(i=Ki(c,2)).length,u=0;u<a;u++)if((s=Gi(i,u))<48||s>o)return NaN;return parseInt(i,n)}return+c}(e)}(t));return U(Hi,e=this)&&a(function(){Ti(e)})?Io(Object(r),this,Yi):r};Yi.prototype=Hi,Vi&&(Hi.constructor=Yi),Ce({global:!0,constructor:!0,wrap:!0,forced:Vi},{Number:Yi}),Vi&&function(t,e){for(var r,n=u?Fi(e):"MAX_VALUE,MIN_VALUE,NaN,NEGATIVE_INFINITY,POSITIVE_INFINITY,EPSILON,MAX_SAFE_INTEGER,MIN_SAFE_INTEGER,isFinite,isInteger,isNaN,isSafeInteger,parseFloat,parseInt,fromString,range".split(","),o=0;n.length>o;o++)ut(e,r=n[o])&&!ut(t,r)&&Di(t,r,Bi(e,r))}(Yn[Wi],qi),Ce({target:"Number",stat:!0,nonConfigurable:!0,nonWritable:!0},{EPSILON:Math.pow(2,-52)});var Xi=i.isFinite;Ce({target:"Number",stat:!0},{isFinite:Number.isFinite||function(t){return"number"==typeof t&&Xi(t)}});var Ji=Math.floor,Qi=Number.isInteger||function(t){return!M(t)&&isFinite(t)&&Ji(t)===t};Ce({target:"Number",stat:!0},{isInteger:Qi}),Ce({target:"Number",stat:!0},{isNaN:function(t){return t!=t}});var Zi=Math.abs;Ce({target:"Number",stat:!0},{isSafeInteger:function(t){return Qi(t)&&Zi(t)<=9007199254740991}}),Ce({target:"Number",stat:!0,nonConfigurable:!0,nonWritable:!0},{MAX_SAFE_INTEGER:9007199254740991}),Ce({target:"Number",stat:!0,nonConfigurable:!0,nonWritable:!0},{MIN_SAFE_INTEGER:-9007199254740991});var ta=_i.trim,ea=b("".charAt),ra=i.parseFloat,na=i.Symbol,oa=na&&na.iterator,ia=1/ra(Mi+"-0")!=-Infinity||oa&&!a(function(){ra(Object(oa))})?function(t){var e=ta(Wr(t)),r=ra(e);return 0===r&&"-"===ea(e,0)?-0:r}:ra;Ce({target:"Number",stat:!0,forced:Number.parseFloat!==ia},{parseFloat:ia});var aa=_i.trim,ua=i.parseInt,sa=i.Symbol,ca=sa&&sa.iterator,fa=/^[+-]?0x/i,la=b(fa.exec),ha=8!==ua(Mi+"08")||22!==ua(Mi+"0x16")||ca&&!a(function(){ua(Object(ca))})?function(t,e){var r=aa(Wr(t));return ua(r,e>>>0||(la(fa,r)?16:10))}:ua;Ce({target:"Number",stat:!0,forced:Number.parseInt!==ha},{parseInt:ha});var pa=b(v.f),va=b([].push),da=u&&a(function(){var t=Object.create(null);return t[2]=2,!pa(t,2)}),ga=function(t){return function(e){for(var r,n=k(e),o=_e(n),i=da&&null===Qr(n),a=o.length,s=0,c=[];a>s;)r=o[s++],u&&!(i?r in n:pa(n,r))||va(c,t?[r,n[r]]:n[r]);return c}},ya={entries:ga(!0),values:ga(!1)},ma=ya.entries;Ce({target:"Object",stat:!0},{entries:function(t){return ma(t)}}),Ce({target:"Object",stat:!0,sham:!u},{getOwnPropertyDescriptors:function(t){for(var e,r,n=k(t),o=Rt.f,i=Pe(n),a={},u=0;i.length>u;)void 0!==(r=o(n,e=i[u++]))&&Cn(a,e,r);return a}});var ba=a(function(){_e(1)});Ce({target:"Object",stat:!0,forced:ba},{keys:function(t){return _e(it(t))}});var wa=Object.is||function(t,e){return t===e?0!==t||1/t==1/e:t!=t&&e!=e};Ce({target:"Object",stat:!0},{is:wa});var Sa=ya.values;Ce({target:"Object",stat:!0},{values:function(t){return Sa(t)}}),Ce({target:"Object",stat:!0},{hasOwn:ut});var Ea=Function.prototype,Oa=Ea.apply,xa=Ea.call,Ra="object"==typeof Reflect&&Reflect.apply||(s?xa.bind(Oa):function(){return xa.apply(Oa,arguments)}),Pa=!a(function(){Reflect.apply(function(){})});Ce({target:"Reflect",stat:!0,forced:Pa},{apply:function(t,e,r){return Ra(J(t),e,kt(r))}});var Aa=Function,ja=b([].concat),ka=b([].join),Ia={},Ta=s?Aa.bind:function(t){var e=J(this),r=e.prototype,n=vo(arguments,1),o=function(){var r=ja(n,vo(arguments));return this instanceof o?function(t,e,r){if(!ut(Ia,e)){for(var n=[],o=0;o<e;o++)n[o]="a["+o+"]";Ia[e]=Aa("C,a","return new C("+ka(n,",")+")")}return Ia[e](t,r)}(e,r.length,r):e.apply(t,r)};return M(r)&&(o.prototype=r),o},Ma=TypeError,La=function(t){if(Sr(t))return t;throw new Ma(Y(t)+" is not a constructor")},Ua=L("Reflect","construct"),Na=Object.prototype,Ca=[].push,_a=a(function(){function t(){}return!(Ua(function(){},[],t)instanceof t)}),Fa=!a(function(){Ua(function(){})}),Ba=_a||Fa;Ce({target:"Reflect",stat:!0,forced:Ba,sham:Ba},{construct:function(t,e){La(t),kt(e);var r=arguments.length<3?t:La(arguments[2]);if(Fa&&!_a)return Ua(t,e,r);if(t===r){switch(e.length){case 0:return new t;case 1:return new t(e[0]);case 2:return new t(e[0],e[1]);case 3:return new t(e[0],e[1],e[2]);case 4:return new t(e[0],e[1],e[2],e[3])}var n=[null];return Ra(Ca,n,e),new(Ra(Ta,t,n))}var o=r.prototype,i=Ve(M(o)?o:Na),a=Ra(t,i,e);return M(a)?a:i}});var Da=a(function(){Reflect.defineProperty(Ct.f({},1,{value:1}),1,{value:2})});Ce({target:"Reflect",stat:!0,forced:Da,sham:!u},{defineProperty:function(t,e,r){kt(t);var n=bt(e);kt(r);try{return Ct.f(t,n,r),!0}catch(t){return!1}}});var za=Rt.f;Ce({target:"Reflect",stat:!0},{deleteProperty:function(t,e){var r=za(kt(t),e);return!(r&&!r.configurable)&&delete t[e]}});var Wa=function(t){return void 0!==t&&(ut(t,"value")||ut(t,"writable"))};Ce({target:"Reflect",stat:!0},{get:function t(e,r){var n,o,i=arguments.length<3?e:arguments[2];return kt(e)===i?e[r]:(n=Rt.f(e,r))?Wa(n)?n.value:void 0===n.get?void 0:f(n.get,i):M(o=Qr(e))?t(o,r,i):void 0}}),Ce({target:"Reflect",stat:!0,sham:!u},{getOwnPropertyDescriptor:function(t,e){return Rt.f(kt(t),e)}}),Ce({target:"Reflect",stat:!0,sham:!Vr},{getPrototypeOf:function(t){return Qr(kt(t))}}),Ce({target:"Reflect",stat:!0},{has:function(t,e){return e in t}}),Ce({target:"Reflect",stat:!0},{isExtensible:function(t){return kt(t),So(t)}}),Ce({target:"Reflect",stat:!0},{ownKeys:Pe}),Ce({target:"Reflect",stat:!0,sham:!Eo},{preventExtensions:function(t){kt(t);try{var e=L("Object","preventExtensions");return e&&e(t),!0}catch(t){return!1}}});var qa=a(function(){var t=function(){},e=Ct.f(new t,"a",{configurable:!0});return!1!==Reflect.set(t.prototype,"a",1,e)});Ce({target:"Reflect",stat:!0,forced:qa},{set:function t(e,r,n){var o,i,a,u=arguments.length<4?e:arguments[3],s=Rt.f(kt(e),r);if(!s){if(M(i=Qr(e)))return t(i,r,n,u);s=d(0)}if(Wa(s)){if(!1===s.writable||!M(u))return!1;if(o=Rt.f(u,r)){if(o.get||o.set||!1===o.writable)return!1;o.value=n,Ct.f(u,r,o)}else Ct.f(u,r,d(0,n))}else{if(void 0===(a=s.set))return!1;f(a,u,n)}return!0}}),dn&&Ce({target:"Reflect",stat:!0},{setPrototypeOf:function(t,e){kt(t),vn(e);try{return dn(t,e),!0}catch(t){return!1}}}),Ce({global:!0},{Reflect:{}}),an(i.Reflect,"Reflect",!0);var Ha=Oo.getWeakData,$a=ne.set,Ka=ne.getterFor,Ga=Ar.find,Va=Ar.findIndex,Ya=b([].splice),Xa=0,Ja=function(t){return t.frozen||(t.frozen=new Qa)},Qa=function(){this.entries=[]},Za=function(t,e){return Ga(t.entries,function(t){return t[0]===e})};Qa.prototype={get:function(t){var e=Za(this,t);if(e)return e[1]},has:function(t){return!!Za(this,t)},set:function(t,e){var r=Za(this,t);r?r[1]=e:this.entries.push([t,e])},delete:function(t){var e=Va(this.entries,function(e){return e[0]===t});return~e&&Ya(this.entries,e,1),!!~e}};var tu,eu={getConstructor:function(t,e,r,n){var o=t(function(t,o){ko(t,i),$a(t,{type:e,id:Xa++,frozen:null}),P(o)||Ao(o,t[n],{that:t,AS_ENTRIES:r})}),i=o.prototype,a=Ka(e),u=function(t,e,r){var n=a(t),o=Ha(kt(e),!0);return!0===o?Ja(n).set(e,r):o[n.id]=r,t};return Mo(i,{delete:function(t){var e=a(this);if(!M(t))return!1;var r=Ha(t);return!0===r?Ja(e).delete(t):r&&ut(r,e.id)&&delete r[e.id]},has:function(t){var e=a(this);if(!M(t))return!1;var r=Ha(t);return!0===r?Ja(e).has(t):r&&ut(r,e.id)}}),Mo(i,r?{get:function(t){var e=a(this);if(M(t)){var r=Ha(t);if(!0===r)return Ja(e).get(t);if(r)return r[e.id]}},set:function(t,e){return u(this,t,e)}}:{add:function(t){return u(this,t,!0)}}),o}},ru=ne.enforce,nu=Object,ou=Array.isArray,iu=nu.isExtensible,au=nu.isFrozen,uu=nu.isSealed,su=nu.freeze,cu=nu.seal,fu=!i.ActiveXObject&&"ActiveXObject"in i,lu=function(t){return function(){return t(this,arguments.length?arguments[0]:void 0)}},hu=To("WeakMap",lu,eu),pu=hu.prototype,vu=b(pu.set);if(Vt)if(fu){tu=eu.getConstructor(lu,"WeakMap",!0),Oo.enable();var du=b(pu.delete),gu=b(pu.has),yu=b(pu.get);Mo(pu,{delete:function(t){if(M(t)&&!iu(t)){var e=ru(this);return e.frozen||(e.frozen=new tu),du(this,t)||e.frozen.delete(t)}return du(this,t)},has:function(t){if(M(t)&&!iu(t)){var e=ru(this);return e.frozen||(e.frozen=new tu),gu(this,t)||e.frozen.has(t)}return gu(this,t)},get:function(t){if(M(t)&&!iu(t)){var e=ru(this);return e.frozen||(e.frozen=new tu),gu(this,t)?yu(this,t):e.frozen.get(t)}return yu(this,t)},set:function(t,e){if(M(t)&&!iu(t)){var r=ru(this);r.frozen||(r.frozen=new tu),gu(this,t)?vu(this,t,e):r.frozen.set(t,e)}else vu(this,t,e);return this}})}else Eo&&a(function(){var t=su([]);return vu(new hu,t,1),!au(t)})&&Mo(pu,{set:function(t,e){var r;return ou(t)&&(au(t)?r=su:uu(t)&&(r=cu)),vu(this,t,e),r&&r(t),this}});var mu=L("Map"),bu=L("WeakMap"),wu=b([].push),Su=nt("metadata"),Eu=Su.store||(Su.store=new bu),Ou=function(t,e,r){var n=Eu.get(t);if(!n){if(!r)return;Eu.set(t,n=new mu)}var o=n.get(e);if(!o){if(!r)return;n.set(e,o=new mu)}return o},xu={store:Eu,getMap:Ou,has:function(t,e,r){var n=Ou(e,r,!1);return void 0!==n&&n.has(t)},get:function(t,e,r){var n=Ou(e,r,!1);return void 0===n?void 0:n.get(t)},set:function(t,e,r,n){Ou(r,n,!0).set(t,e)},keys:function(t,e){var r=Ou(t,e,!1),n=[];return r&&r.forEach(function(t,e){wu(n,e)}),n},toKey:function(t){return void 0===t||"symbol"==typeof t?t:String(t)}},Ru=xu.toKey,Pu=xu.set;Ce({target:"Reflect",stat:!0},{defineMetadata:function(t,e,r){var n=arguments.length<4?void 0:Ru(arguments[3]);Pu(t,e,kt(r),n)}});var Au=xu.toKey,ju=xu.getMap,ku=xu.store;Ce({target:"Reflect",stat:!0},{deleteMetadata:function(t,e){var r=arguments.length<3?void 0:Au(arguments[2]),n=ju(kt(e),r,!1);if(void 0===n||!n.delete(t))return!1;if(n.size)return!0;var o=ku.get(e);return o.delete(r),!!o.size||ku.delete(e)}});var Iu=xu.has,Tu=xu.get,Mu=xu.toKey,Lu=function(t,e,r){if(Iu(t,e,r))return Tu(t,e,r);var n=Qr(e);return null!==n?Lu(t,n,r):void 0};Ce({target:"Reflect",stat:!0},{getMetadata:function(t,e){var r=arguments.length<3?void 0:Mu(arguments[2]);return Lu(t,kt(e),r)}});var Uu=Do.Map,Nu=Do.has,Cu=Do.set,_u=b([].push),Fu=b(function(t){var e,r,n,o=it(this),i=de(o),a=[],u=new Uu,s=P(t)?function(t){return t}:J(t);for(e=0;e<i;e++)n=s(r=o[e]),Nu(u,n)||Cu(u,n,r);return di(u,function(t){_u(a,t)}),a}),Bu=b([].concat),Du=xu.keys,zu=xu.toKey,Wu=function(t,e){var r=Du(t,e),n=Qr(t);if(null===n)return r;var o=Wu(n,e);return o.length?r.length?Fu(Bu(r,o)):o:r};Ce({target:"Reflect",stat:!0},{getMetadataKeys:function(t){var e=arguments.length<2?void 0:zu(arguments[1]);return Wu(kt(t),e)}});var qu=xu.get,Hu=xu.toKey;Ce({target:"Reflect",stat:!0},{getOwnMetadata:function(t,e){var r=arguments.length<3?void 0:Hu(arguments[2]);return qu(t,kt(e),r)}});var $u=xu.keys,Ku=xu.toKey;Ce({target:"Reflect",stat:!0},{getOwnMetadataKeys:function(t){var e=arguments.length<2?void 0:Ku(arguments[1]);return $u(kt(t),e)}});var Gu=xu.has,Vu=xu.toKey,Yu=function(t,e,r){if(Gu(t,e,r))return!0;var n=Qr(e);return null!==n&&Yu(t,n,r)};Ce({target:"Reflect",stat:!0},{hasMetadata:function(t,e){var r=arguments.length<3?void 0:Vu(arguments[2]);return Yu(t,kt(e),r)}});var Xu=xu.has,Ju=xu.toKey;Ce({target:"Reflect",stat:!0},{hasOwnMetadata:function(t,e){var r=arguments.length<3?void 0:Ju(arguments[2]);return Xu(t,kt(e),r)}});var Qu=xu.toKey,Zu=xu.set;Ce({target:"Reflect",stat:!0},{metadata:function(t,e){return function(r,n){Zu(t,e,kt(r),Qu(n))}}});var ts=dt("match"),es=function(t){var e;return M(t)&&(void 0!==(e=t[ts])?!!e:"RegExp"===E(t))},rs=function(){var t=kt(this),e="";return t.hasIndices&&(e+="d"),t.global&&(e+="g"),t.ignoreCase&&(e+="i"),t.multiline&&(e+="m"),t.dotAll&&(e+="s"),t.unicode&&(e+="u"),t.unicodeSets&&(e+="v"),t.sticky&&(e+="y"),e},ns=RegExp.prototype,os=function(t){var e=t.flags;return void 0!==e||"flags"in ns||ut(t,"flags")||!U(ns,t)?e:f(rs,t)},is=i.RegExp,as=a(function(){var t=is("a","y");return t.lastIndex=2,null!==t.exec("abcd")}),us=as||a(function(){return!is("a","y").sticky}),ss=as||a(function(){var t=is("^r","gy");return t.lastIndex=2,null!==t.exec("str")}),cs={BROKEN_CARET:ss,MISSED_STICKY:us,UNSUPPORTED_Y:as},fs=Ct.f,ls=function(t,e,r){r in t||fs(t,r,{configurable:!0,get:function(){return e[r]},set:function(t){e[r]=t}})},hs=i.RegExp,ps=a(function(){var t=hs(".","s");return!(t.dotAll&&t.test("\n")&&"s"===t.flags)}),vs=i.RegExp,ds=a(function(){var t=vs("(?<a>b)","g");return"b"!==t.exec("b").groups.a||"bc"!=="b".replace(t,"$<a>c")}),gs=Oe.f,ys=ne.enforce,ms=dt("match"),bs=i.RegExp,ws=bs.prototype,Ss=i.SyntaxError,Es=b(ws.exec),Os=b("".charAt),xs=b("".replace),Rs=b("".indexOf),Ps=b("".slice),As=/^\?<[^\s\d!#%&*+<=>@^][^\s!#%&*+<=>@^]*>/,js=/a/g,ks=/a/g,Is=new bs(js)!==js,Ts=cs.MISSED_STICKY,Ms=cs.UNSUPPORTED_Y,Ls=u&&(!Is||Ts||ps||ds||a(function(){return ks[ms]=!1,bs(js)!==js||bs(ks)===ks||"/a/i"!==String(bs(js,"i"))}));if(Ue("RegExp",Ls)){for(var Us=function(t,e){var r,n,o,i,a,u,s=U(ws,this),c=es(t),f=void 0===e,l=[],h=t;if(!s&&c&&f&&t.constructor===Us)return t;if((c||U(ws,t))&&(t=t.source,f&&(e=os(h))),t=void 0===t?"":Wr(t),e=void 0===e?"":Wr(e),h=t,ps&&"dotAll"in js&&(n=!!e&&Rs(e,"s")>-1)&&(e=xs(e,/s/g,"")),r=e,Ts&&"sticky"in js&&(o=!!e&&Rs(e,"y")>-1)&&Ms&&(e=xs(e,/y/g,"")),ds&&(i=function(t){for(var e,r=t.length,n=0,o="",i=[],a=Ve(null),u=!1,s=!1,c=0,f="";n<=r;n++){if("\\"===(e=Os(t,n)))e+=Os(t,++n);else if("]"===e)u=!1;else if(!u)switch(!0){case"["===e:u=!0;break;case"("===e:if(o+=e,"?:"===Ps(t,n+1,n+3))continue;Es(As,Ps(t,n+1))&&(n+=2,s=!0),c++;continue;case">"===e&&s:if(""===f||ut(a,f))throw new Ss("Invalid capture group name");a[f]=!0,i[i.length]=[f,c],s=!1,f="";continue}s?f+=e:o+=e}return[o,i]}(t),t=i[0],l=i[1]),a=Io(bs(t,e),s?this:ws,Us),(n||o||l.length)&&(u=ys(a),n&&(u.dotAll=!0,u.raw=Us(function(t){for(var e,r=t.length,n=0,o="",i=!1;n<=r;n++)"\\"!==(e=Os(t,n))?i||"."!==e?("["===e?i=!0:"]"===e&&(i=!1),o+=e):o+="[\\s\\S]":o+=e+Os(t,++n);return o}(t),r)),o&&(u.sticky=!0),l.length&&(u.groups=l)),t!==h)try{_t(a,"source",""===h?"(?:)":h)}catch(t){}return a},Ns=gs(bs),Cs=0;Ns.length>Cs;)ls(Us,bs,Ns[Cs++]);ws.constructor=Us,Us.prototype=ws,ie(i,"RegExp",Us,{constructor:!0})}Uo("RegExp");var _s=zt.PROPER,Fs="toString",Bs=RegExp.prototype,Ds=Bs[Fs];(a(function(){return"/a/b"!==Ds.call({source:"a",flags:"b"})})||_s&&Ds.name!==Fs)&&ie(Bs,Fs,function(){var t=kt(this);return"/"+Wr(t.source)+"/"+Wr(os(t))},{unsafe:!0});var zs=ne.get,Ws=RegExp.prototype,qs=TypeError;u&&ps&&so(Ws,"dotAll",{configurable:!0,get:function(){if(this!==Ws){if("RegExp"===E(this))return!!zs(this).dotAll;throw new qs("Incompatible receiver, RegExp required")}}});var Hs=ne.get,$s=nt("native-string-replace",String.prototype.replace),Ks=RegExp.prototype.exec,Gs=Ks,Vs=b("".charAt),Ys=b("".indexOf),Xs=b("".replace),Js=b("".slice),Qs=function(){var t=/a/,e=/b*/g;return f(Ks,t,"a"),f(Ks,e,"a"),0!==t.lastIndex||0!==e.lastIndex}(),Zs=cs.BROKEN_CARET,tc=void 0!==/()??/.exec("")[1];(Qs||tc||Zs||ps||ds)&&(Gs=function(t){var e,r,n,o,i,a,u,s=this,c=Hs(s),l=Wr(t),h=c.raw;if(h)return h.lastIndex=s.lastIndex,e=f(Gs,h,l),s.lastIndex=h.lastIndex,e;var p=c.groups,v=Zs&&s.sticky,d=f(rs,s),g=s.source,y=0,m=l;if(v&&(d=Xs(d,"y",""),-1===Ys(d,"g")&&(d+="g"),m=Js(l,s.lastIndex),s.lastIndex>0&&(!s.multiline||s.multiline&&"\n"!==Vs(l,s.lastIndex-1))&&(g="(?: "+g+")",m=" "+m,y++),r=new RegExp("^(?:"+g+")",d)),tc&&(r=new RegExp("^"+g+"$(?!\\s)",d)),Qs&&(n=s.lastIndex),o=f(Ks,v?r:s,m),v?o?(o.input=Js(o.input,y),o[0]=Js(o[0],y),o.index=s.lastIndex,s.lastIndex+=o[0].length):s.lastIndex=0:Qs&&o&&(s.lastIndex=s.global?o.index+o[0].length:n),tc&&o&&o.length>1&&f($s,o[0],r,function(){for(i=1;i<arguments.length-2;i++)void 0===arguments[i]&&(o[i]=void 0)}),o&&p)for(o.groups=a=Ve(null),i=0;i<p.length;i++)a[(u=p[i])[0]]=o[u[1]];return o});var ec=Gs;Ce({target:"RegExp",proto:!0,forced:/./.exec!==ec},{exec:ec});var rc=i.RegExp,nc=rc.prototype;u&&a(function(){var t=!0;try{rc(".","d")}catch(e){t=!1}var e={},r="",n=t?"dgimsy":"gimsy",o=function(t,n){Object.defineProperty(e,t,{get:function(){return r+=n,!0}})},i={dotAll:"s",global:"g",ignoreCase:"i",multiline:"m",sticky:"y"};for(var a in t&&(i.hasIndices="d"),i)o(a,i[a]);return Object.getOwnPropertyDescriptor(nc,"flags").get.call(e)!==n||r!==n})&&so(nc,"flags",{configurable:!0,get:rs});var oc=ne.get,ic=RegExp.prototype,ac=TypeError;u&&cs.MISSED_STICKY&&so(ic,"sticky",{configurable:!0,get:function(){if(this!==ic){if("RegExp"===E(this))return!!oc(this).sticky;throw new ac("Incompatible receiver, RegExp required")}}});var uc,sc,cc=(uc=!1,(sc=/[ac]/).exec=function(){return uc=!0,/./.exec.apply(this,arguments)},!0===sc.test("abc")&&uc),fc=/./.test;Ce({target:"RegExp",proto:!0,forced:!cc},{test:function(t){var e=kt(this),r=Wr(t),n=e.exec;if(!T(n))return f(fc,e,r);var o=f(n,e,r);return null!==o&&(kt(o),!0)}});var lc=dt("species"),hc=RegExp.prototype,pc=function(t,e,r,n){var o=dt(t),i=!a(function(){var e={};return e[o]=function(){return 7},7!==""[t](e)}),u=i&&!a(function(){var e=!1,r=/a/;return"split"===t&&((r={}).constructor={},r.constructor[lc]=function(){return r},r.flags="",r[o]=/./[o]),r.exec=function(){return e=!0,null},r[o](""),!e});if(!i||!u||r){var s=/./[o],c=e(o,""[t],function(t,e,r,n,o){var a=e.exec;return a===ec||a===hc.exec?i&&!o?{done:!0,value:f(s,e,r,n)}:{done:!0,value:f(t,r,e,n)}:{done:!1}});ie(String.prototype,t,c[0]),ie(hc,o,c[1])}n&&_t(hc[o],"sham",!0)},vc=Gr.charAt,dc=function(t,e,r){return e+(r?vc(t,e).length:1)},gc=TypeError,yc=function(t,e){var r=t.exec;if(T(r)){var n=f(r,t,e);return null!==n&&kt(n),n}if("RegExp"===E(t))return f(ec,t,e);throw new gc("RegExp#exec called on incompatible receiver")};pc("match",function(t,e,r){return[function(e){var r=j(this),n=P(e)?void 0:Q(e,t);return n?f(n,e,r):new RegExp(e)[t](Wr(r))},function(t){var n=kt(this),o=Wr(t),i=r(e,n,o);if(i.done)return i.value;if(!n.global)return yc(n,o);var a=n.unicode;n.lastIndex=0;for(var u,s=[],c=0;null!==(u=yc(n,o));){var f=Wr(u[0]);s[c]=f,""===f&&(n.lastIndex=dc(o,ve(n.lastIndex),a)),c++}return 0===c?null:s}]});var mc=Math.floor,bc=b("".charAt),wc=b("".replace),Sc=b("".slice),Ec=/\$([$&'`]|\d{1,2}|<[^>]*>)/g,Oc=/\$([$&'`]|\d{1,2})/g,xc=function(t,e,r,n,o,i){var a=r+t.length,u=n.length,s=Oc;return void 0!==o&&(o=it(o),s=Ec),wc(i,s,function(i,s){var c;switch(bc(s,0)){case"$":return"$";case"&":return t;case"`":return Sc(e,0,r);case"'":return Sc(e,a);case"<":c=o[Sc(s,1,-1)];break;default:var f=+s;if(0===f)return i;if(f>u){var l=mc(f/10);return 0===l?i:l<=u?void 0===n[l-1]?bc(s,1):n[l-1]+bc(s,1):i}c=n[f-1]}return void 0===c?"":c})},Rc=dt("replace"),Pc=Math.max,Ac=Math.min,jc=b([].concat),kc=b([].push),Ic=b("".indexOf),Tc=b("".slice),Mc="$0"==="a".replace(/./,"$0"),Lc=!!/./[Rc]&&""===/./[Rc]("a","$0"),Uc=!a(function(){var t=/./;return t.exec=function(){var t=[];return t.groups={a:"7"},t},"7"!=="".replace(t,"$<a>")});pc("replace",function(t,e,r){var n=Lc?"$":"$0";return[function(t,r){var n=j(this),o=P(t)?void 0:Q(t,Rc);return o?f(o,t,n,r):f(e,Wr(n),t,r)},function(t,o){var i=kt(this),a=Wr(t);if("string"==typeof o&&-1===Ic(o,n)&&-1===Ic(o,"$<")){var u=r(e,i,a,o);if(u.done)return u.value}var s=T(o);s||(o=Wr(o));var c,f=i.global;f&&(c=i.unicode,i.lastIndex=0);for(var l,h=[];null!==(l=yc(i,a))&&(kc(h,l),f);)""===Wr(l[0])&&(i.lastIndex=dc(a,ve(i.lastIndex),c));for(var p,v="",d=0,g=0;g<h.length;g++){for(var y,m=Wr((l=h[g])[0]),b=Pc(Ac(ce(l.index),a.length),0),w=[],S=1;S<l.length;S++)kc(w,void 0===(p=l[S])?p:String(p));var E=l.groups;if(s){var O=jc([m],w,b,a);void 0!==E&&kc(O,E),y=Wr(Ra(o,void 0,O))}else y=xc(m,a,b,w,E,o);b>=d&&(v+=Tc(a,d,b)+y,d=b+m.length)}return v+Tc(a,d)}]},!Uc||!Mc||Lc),pc("search",function(t,e,r){return[function(e){var r=j(this),n=P(e)?void 0:Q(e,t);return n?f(n,e,r):new RegExp(e)[t](Wr(r))},function(t){var n=kt(this),o=Wr(t),i=r(e,n,o);if(i.done)return i.value;var a=n.lastIndex;wa(a,0)||(n.lastIndex=0);var u=yc(n,o);return wa(n.lastIndex,a)||(n.lastIndex=a),null===u?-1:u.index}]});var Nc=dt("species"),Cc=function(t,e){var r,n=kt(t).constructor;return void 0===n||P(r=kt(n)[Nc])?e:La(r)},_c=cs.UNSUPPORTED_Y,Fc=Math.min,Bc=b([].push),Dc=b("".slice),zc=!a(function(){var t=/(?:)/,e=t.exec;t.exec=function(){return e.apply(this,arguments)};var r="ab".split(t);return 2!==r.length||"a"!==r[0]||"b"!==r[1]}),Wc="c"==="abbc".split(/(b)*/)[1]||4!=="test".split(/(?:)/,-1).length||2!=="ab".split(/(?:ab)*/).length||4!==".".split(/(.?)(.?)/).length||".".split(/()()/).length>1||"".split(/.?/).length;pc("split",function(t,e,r){var n="0".split(void 0,0).length?function(t,r){return void 0===t&&0===r?[]:f(e,this,t,r)}:e;return[function(e,r){var o=j(this),i=P(e)?void 0:Q(e,t);return i?f(i,e,o,r):f(n,Wr(o),e,r)},function(t,o){var i=kt(this),a=Wr(t);if(!Wc){var u=r(n,i,a,o,n!==e);if(u.done)return u.value}var s=Cc(i,RegExp),c=i.unicode,f=new s(_c?"^(?:"+i.source+")":i,(i.ignoreCase?"i":"")+(i.multiline?"m":"")+(i.unicode?"u":"")+(_c?"g":"y")),l=void 0===o?4294967295:o>>>0;if(0===l)return[];if(0===a.length)return null===yc(f,a)?[a]:[];for(var h=0,p=0,v=[];p<a.length;){f.lastIndex=_c?0:p;var d,g=yc(f,_c?Dc(a,p):a);if(null===g||(d=Fc(ve(f.lastIndex+(_c?p:0)),a.length))===h)p=dc(a,p,c);else{if(Bc(v,Dc(a,h,p)),v.length===l)return v;for(var y=1;y<=g.length-1;y++)if(Bc(v,g[y]),v.length===l)return v;p=h=d}}return Bc(v,Dc(a,h)),v}]},Wc||!zc,_c);var qc=TypeError,Hc=RangeError,$c=function(t){var e=Wr(j(this)),r="",n=ce(t);if(n<0||Infinity===n)throw new Hc("Wrong number of repetitions");for(;n>0;(n>>>=1)&&(e+=e))1&n&&(r+=e);return r},Kc=b($c),Gc=b("".slice),Vc=Math.ceil,Yc=function(t){return function(e,r,n){var o,i,a=Wr(j(e)),u=ve(r),s=a.length,c=void 0===n?" ":Wr(n);return u<=s||""===c?a:((i=Kc(c,Vc((o=u-s)/c.length))).length>o&&(i=Gc(i,0,o)),t?a+i:i+a)}},Xc={start:Yc(!1),end:Yc(!0)},Jc=Xc.start,Qc=Array,Zc=RegExp.escape,tf=b("".charAt),ef=b("".charCodeAt),rf=b(1.1.toString),nf=b([].join),of=/^[0-9a-z]/i,af=/^[$()*+./?[\\\]^{|}]/,uf=RegExp("^[!\"#%&',\\-:;<=>@`~"+Mi+"]"),sf=b(of.exec),cf={"\t":"t","\n":"n","\v":"v","\f":"f","\r":"r"},ff=function(t){var e=rf(ef(t,0),16);return e.length<3?"\\x"+Jc(e,2,"0"):"\\u"+Jc(e,4,"0")},lf=!Zc||"\\x61b"!==Zc("ab");Ce({target:"RegExp",stat:!0,forced:lf},{escape:function(t){!function(t){if("string"==typeof t)return t;throw new qc("Argument is not a string")}(t);for(var e=t.length,r=Qc(e),n=0;n<e;n++){var o=tf(t,n);if(0===n&&sf(of,o))r[n]=ff(o);else if(ut(cf,o))r[n]="\\"+cf[o];else if(sf(af,o))r[n]="\\"+o;else if(sf(uf,o))r[n]=ff(o);else{var i=ef(o,0);55296!=(63488&i)?r[n]=o:i>=56320||n+1>=e||56320!=(64512&ef(t,n+1))?r[n]=ff(o):(r[n]=o,r[++n]=tf(t,n))}}return nf(r,"")}}),To("Set",function(t){return function(){return t(this,arguments.length?arguments[0]:void 0)}},Fo);var hf=Set.prototype,pf={Set:Set,add:b(hf.add),has:b(hf.has),remove:b(hf.delete),proto:hf},vf=pf.has,df=function(t){return vf(t),t},gf=pf.Set,yf=pf.proto,mf=b(yf.forEach),bf=b(yf.keys),wf=bf(new gf).next,Sf=function(t,e,r){return r?ci({iterator:bf(t),next:wf},e):mf(t,e)},Ef=pf.Set,Of=pf.add,xf=function(t){var e=new Ef;return Sf(t,function(t){Of(e,t)}),e},Rf=ln(pf.proto,"size","get")||function(t){return t.size},Pf="Invalid size",Af=RangeError,jf=TypeError,kf=Math.max,If=function(t,e){this.set=t,this.size=kf(e,0),this.has=J(t.has),this.keys=J(t.keys)};If.prototype={getIterator:function(){return{iterator:t=kt(f(this.keys,this.set)),next:t.next,done:!1};var t},includes:function(t){return f(this.has,this.set,t)}};var Tf=function(t){kt(t);var e=+t.size;if(e!=e)throw new jf(Pf);var r=ce(e);if(r<0)throw new Af(Pf);return new If(t,r)},Mf=pf.has,Lf=pf.remove,Uf=function(t){var e=df(this),r=Tf(t),n=xf(e);return Rf(e)<=r.size?Sf(e,function(t){r.includes(t)&&Lf(n,t)}):ci(r.getIterator(),function(t){Mf(e,t)&&Lf(n,t)}),n},Nf=function(t){return{size:t,has:function(){return!1},keys:function(){return{next:function(){return{done:!0}}}}}},Cf=function(t){var e=L("Set");try{(new e)[t](Nf(0));try{return(new e)[t](Nf(-1)),!1}catch(t){return!0}}catch(t){return!1}};Ce({target:"Set",proto:!0,real:!0,forced:!Cf("difference")},{difference:Uf});var _f=pf.Set,Ff=pf.add,Bf=pf.has,Df=function(t){var e=df(this),r=Tf(t),n=new _f;return Rf(e)>r.size?ci(r.getIterator(),function(t){Bf(e,t)&&Ff(n,t)}):Sf(e,function(t){r.includes(t)&&Ff(n,t)}),n},zf=!Cf("intersection")||a(function(){return"3,2"!==String(Array.from(new Set([1,2,3]).intersection(new Set([3,2]))))});Ce({target:"Set",proto:!0,real:!0,forced:zf},{intersection:Df});var Wf=pf.has,qf=function(t){var e=df(this),r=Tf(t);if(Rf(e)<=r.size)return!1!==Sf(e,function(t){if(r.includes(t))return!1},!0);var n=r.getIterator();return!1!==ci(n,function(t){if(Wf(e,t))return Tn(n,"normal",!1)})};Ce({target:"Set",proto:!0,real:!0,forced:!Cf("isDisjointFrom")},{isDisjointFrom:qf});var Hf=function(t){var e=df(this),r=Tf(t);return!(Rf(e)>r.size)&&!1!==Sf(e,function(t){if(!r.includes(t))return!1},!0)};Ce({target:"Set",proto:!0,real:!0,forced:!Cf("isSubsetOf")},{isSubsetOf:Hf});var $f=pf.has,Kf=function(t){var e=df(this),r=Tf(t);if(Rf(e)<r.size)return!1;var n=r.getIterator();return!1!==ci(n,function(t){if(!$f(e,t))return Tn(n,"normal",!1)})};Ce({target:"Set",proto:!0,real:!0,forced:!Cf("isSupersetOf")},{isSupersetOf:Kf});var Gf=pf.add,Vf=pf.has,Yf=pf.remove,Xf=function(t){var e=df(this),r=Tf(t).getIterator(),n=xf(e);return ci(r,function(t){Vf(e,t)?Yf(n,t):Gf(n,t)}),n};Ce({target:"Set",proto:!0,real:!0,forced:!Cf("symmetricDifference")},{symmetricDifference:Xf});var Jf=pf.add,Qf=function(t){var e=df(this),r=Tf(t).getIterator(),n=xf(e);return ci(r,function(t){Jf(n,t)}),n};Ce({target:"Set",proto:!0,real:!0,forced:!Cf("union")},{union:Qf}),Ce({target:"Set",stat:!0,forced:!0},{from:ei(pf.Set,pf.add,!1)}),Ce({target:"Set",stat:!0,forced:!0},{of:ri(pf.Set,pf.add,!1)});var Zf=pf.add;Ce({target:"Set",proto:!0,real:!0,forced:!0},{addAll:function(){for(var t=df(this),e=0,r=arguments.length;e<r;e++)Zf(t,arguments[e]);return t}});var tl=pf.remove;Ce({target:"Set",proto:!0,real:!0,forced:!0},{deleteAll:function(){for(var t,e=df(this),r=!0,n=0,o=arguments.length;n<o;n++)t=tl(e,arguments[n]),r=r&&t;return!!r}}),Ce({target:"Set",proto:!0,real:!0,forced:!0},{every:function(t){var e=df(this),r=ar(t,arguments.length>1?arguments[1]:void 0);return!1!==Sf(e,function(t){if(!r(t,t,e))return!1},!0)}});var el=dt("iterator"),rl=Object,nl=L("Set"),ol=function(t){return function(t){return M(t)&&"number"==typeof t.size&&T(t.has)&&T(t.keys)}(t)?t:function(t){if(P(t))return!1;var e=rl(t);return void 0!==e[el]||"@@iterator"in e||ut(un,pr(e))}(t)?new nl(t):t};Ce({target:"Set",proto:!0,real:!0,forced:!0},{difference:function(t){return f(Uf,this,ol(t))}});var il=pf.Set,al=pf.add;Ce({target:"Set",proto:!0,real:!0,forced:!0},{filter:function(t){var e=df(this),r=ar(t,arguments.length>1?arguments[1]:void 0),n=new il;return Sf(e,function(t){r(t,t,e)&&al(n,t)}),n}}),Ce({target:"Set",proto:!0,real:!0,forced:!0},{find:function(t){var e=df(this),r=ar(t,arguments.length>1?arguments[1]:void 0),n=Sf(e,function(t){if(r(t,t,e))return{value:t}},!0);return n&&n.value}}),Ce({target:"Set",proto:!0,real:!0,forced:!0},{intersection:function(t){return f(Df,this,ol(t))}}),Ce({target:"Set",proto:!0,real:!0,forced:!0},{isDisjointFrom:function(t){return f(qf,this,ol(t))}}),Ce({target:"Set",proto:!0,real:!0,forced:!0},{isSubsetOf:function(t){return f(Hf,this,ol(t))}}),Ce({target:"Set",proto:!0,real:!0,forced:!0},{isSupersetOf:function(t){return f(Kf,this,ol(t))}});var ul=b([].join),sl=b([].push);Ce({target:"Set",proto:!0,real:!0,forced:!0},{join:function(t){var e=df(this),r=void 0===t?",":Wr(t),n=[];return Sf(e,function(t){sl(n,t)}),ul(n,r)}});var cl=pf.Set,fl=pf.add;Ce({target:"Set",proto:!0,real:!0,forced:!0},{map:function(t){var e=df(this),r=ar(t,arguments.length>1?arguments[1]:void 0),n=new cl;return Sf(e,function(t){fl(n,r(t,t,e))}),n}});var ll=TypeError;Ce({target:"Set",proto:!0,real:!0,forced:!0},{reduce:function(t){var e=df(this),r=arguments.length<2,n=r?void 0:arguments[1];if(J(t),Sf(e,function(o){r?(r=!1,n=o):n=t(n,o,o,e)}),r)throw new ll("Reduce of empty set with no initial value");return n}}),Ce({target:"Set",proto:!0,real:!0,forced:!0},{some:function(t){var e=df(this),r=ar(t,arguments.length>1?arguments[1]:void 0);return!0===Sf(e,function(t){if(r(t,t,e))return!0},!0)}}),Ce({target:"Set",proto:!0,real:!0,forced:!0},{symmetricDifference:function(t){return f(Xf,this,ol(t))}}),Ce({target:"Set",proto:!0,real:!0,forced:!0},{union:function(t){return f(Qf,this,ol(t))}});var hl=dt("species"),pl=dt("isConcatSpreadable"),vl=W>=51||!a(function(){var t=[];return t[pl]=!1,t.concat()[0]!==t}),dl=function(t){if(!M(t))return!1;var e=t[pl];return void 0!==e?!!e:ur(t)},gl=!(vl&&(W>=51||!a(function(){var t=[];return(t.constructor={})[hl]=function(){return{foo:1}},1!==t.concat(Boolean).foo})));Ce({target:"Array",proto:!0,arity:1,forced:gl},{concat:function(t){var e,r,n,o,i,a=it(this),u=xr(a,0),s=0;for(e=-1,n=arguments.length;e<n;e++)if(dl(i=-1===e?a:arguments[e]))for(o=de(i),Nr(s+o),r=0;r<o;r++,s++)r in i&&Cn(u,s,i[r]);else Nr(s+1),Cn(u,s++,i);return u.length=s,u}});var yl={f:dt},ml=Ct.f,bl=function(t){var e=Yn.Symbol||(Yn.Symbol={});ut(e,t)||ml(e,t,{value:yl.f(t)})},wl=function(){var t=L("Symbol"),e=t&&t.prototype,r=e&&e.valueOf,n=dt("toPrimitive");e&&!e[n]&&ie(e,n,function(t){return f(r,this)},{arity:1})},Sl=Ar.forEach,El=Xt("hidden"),Ol="Symbol",xl="prototype",Rl=ne.set,Pl=ne.getterFor(Ol),Al=Object[xl],jl=i.Symbol,kl=jl&&jl[xl],Il=i.RangeError,Tl=i.TypeError,Ml=i.QObject,Ll=Rt.f,Ul=Ct.f,Nl=mo.f,Cl=v.f,_l=b([].push),Fl=nt("symbols"),Bl=nt("op-symbols"),Dl=nt("wks"),zl=!Ml||!Ml[xl]||!Ml[xl].findChild,Wl=function(t,e,r){var n=Ll(Al,e);n&&delete Al[e],Ul(t,e,r),n&&t!==Al&&Ul(Al,e,n)},ql=u&&a(function(){return 7!==Ve(Ul({},"a",{get:function(){return Ul(this,"a",{value:7}).a}})).a})?Wl:Ul,Hl=function(t,e){var r=Fl[t]=Ve(kl);return Rl(r,{type:Ol,tag:t,description:e}),u||(r.description=e),r},$l=function(t,e,r){t===Al&&$l(Bl,e,r),kt(t);var n=bt(e);return kt(r),ut(Fl,n)?(r.enumerable?(ut(t,El)&&t[El][n]&&(t[El][n]=!1),r=Ve(r,{enumerable:d(0,!1)})):(ut(t,El)||Ul(t,El,d(1,Ve(null))),t[El][n]=!0),ql(t,n,r)):Ul(t,n,r)},Kl=function(t,e){kt(t);var r=k(e),n=_e(r).concat(Xl(r));return Sl(n,function(e){u&&!f(Gl,r,e)||$l(t,e,r[e])}),t},Gl=function(t){var e=bt(t),r=f(Cl,this,e);return!(this===Al&&ut(Fl,e)&&!ut(Bl,e))&&(!(r||!ut(this,e)||!ut(Fl,e)||ut(this,El)&&this[El][e])||r)},Vl=function(t,e){var r=k(t),n=bt(e);if(r!==Al||!ut(Fl,n)||ut(Bl,n)){var o=Ll(r,n);return!o||!ut(Fl,n)||ut(r,El)&&r[El][n]||(o.enumerable=!0),o}},Yl=function(t){var e=Nl(k(t)),r=[];return Sl(e,function(t){ut(Fl,t)||ut(Jt,t)||_l(r,t)}),r},Xl=function(t){var e=t===Al,r=Nl(e?Bl:k(t)),n=[];return Sl(r,function(t){!ut(Fl,t)||e&&!ut(Al,t)||_l(n,Fl[t])}),n};H||(jl=function(){if(U(kl,this))throw new Tl("Symbol is not a constructor");var t=arguments.length&&void 0!==arguments[0]?Wr(arguments[0]):void 0,e=lt(t),r=function(t){var n=void 0===this?i:this;n===Al&&f(r,Bl,t),ut(n,El)&&ut(n[El],e)&&(n[El][e]=!1);var o=d(1,t);try{ql(n,e,o)}catch(t){if(!(t instanceof Il))throw t;Wl(n,e,o)}};return u&&zl&&ql(Al,e,{configurable:!0,set:r}),Hl(e,t)},ie(kl=jl[xl],"toString",function(){return Pl(this).tag}),ie(jl,"withoutSetter",function(t){return Hl(lt(t),t)}),v.f=Gl,Ct.f=$l,Be.f=Kl,Rt.f=Vl,Oe.f=mo.f=Yl,xe.f=Xl,yl.f=function(t){return Hl(dt(t),t)},u&&(so(kl,"description",{configurable:!0,get:function(){return Pl(this).description}}),ie(Al,"propertyIsEnumerable",Gl,{unsafe:!0}))),Ce({global:!0,constructor:!0,wrap:!0,forced:!H,sham:!H},{Symbol:jl}),Sl(_e(Dl),function(t){bl(t)}),Ce({target:Ol,stat:!0,forced:!H},{useSetter:function(){zl=!0},useSimple:function(){zl=!1}}),Ce({target:"Object",stat:!0,forced:!H,sham:!u},{create:function(t,e){return void 0===e?Ve(t):Kl(Ve(t),e)},defineProperty:$l,defineProperties:Kl,getOwnPropertyDescriptor:Vl}),Ce({target:"Object",stat:!0,forced:!H},{getOwnPropertyNames:Yl}),wl(),an(jl,Ol),Jt[El]=!0;var Jl=H&&!!Symbol.for&&!!Symbol.keyFor,Ql=nt("string-to-symbol-registry"),Zl=nt("symbol-to-string-registry");Ce({target:"Symbol",stat:!0,forced:!Jl},{for:function(t){var e=Wr(t);if(ut(Ql,e))return Ql[e];var r=L("Symbol")(e);return Ql[e]=r,Zl[r]=e,r}});var th=nt("symbol-to-string-registry");Ce({target:"Symbol",stat:!0,forced:!Jl},{keyFor:function(t){if(!G(t))throw new TypeError(Y(t)+" is not a symbol");if(ut(th,t))return th[t]}});var eh=b([].push),rh=String,nh=L("JSON","stringify"),oh=b(/./.exec),ih=b("".charAt),ah=b("".charCodeAt),uh=b("".replace),sh=b(1..toString),ch=/[\uD800-\uDFFF]/g,fh=/^[\uD800-\uDBFF]$/,lh=/^[\uDC00-\uDFFF]$/,hh=!H||a(function(){var t=L("Symbol")("stringify detection");return"[null]"!==nh([t])||"{}"!==nh({a:t})||"{}"!==nh(Object(t))}),ph=a(function(){return'"\\udf06\\ud834"'!==nh("\udf06\ud834")||'"\\udead"'!==nh("\udead")}),vh=function(t,e){var r=vo(arguments),n=function(t){if(T(t))return t;if(ur(t)){for(var e=t.length,r=[],n=0;n<e;n++){var o=t[n];"string"==typeof o?eh(r,o):"number"!=typeof o&&"Number"!==E(o)&&"String"!==E(o)||eh(r,Wr(o))}var i=r.length,a=!0;return function(t,e){if(a)return a=!1,e;if(ur(this))return e;for(var n=0;n<i;n++)if(r[n]===t)return e}}}(e);if(T(n)||void 0!==t&&!G(t))return r[1]=function(t,e){if(T(n)&&(e=f(n,this,rh(t),e)),!G(e))return e},Ra(nh,null,r)},dh=function(t,e,r){var n=ih(r,e-1),o=ih(r,e+1);return oh(fh,t)&&!oh(lh,o)||oh(lh,t)&&!oh(fh,n)?"\\u"+sh(ah(t,0),16):t};nh&&Ce({target:"JSON",stat:!0,arity:3,forced:hh||ph},{stringify:function(t,e,r){var n=vo(arguments),o=Ra(hh?vh:nh,null,n);return ph&&"string"==typeof o?uh(o,ch,dh):o}});var gh=!H||a(function(){xe.f(1)});Ce({target:"Object",stat:!0,forced:gh},{getOwnPropertySymbols:function(t){var e=xe.f;return e?e(it(t)):[]}}),bl("asyncIterator");var yh=i.Symbol,mh=yh&&yh.prototype;if(u&&T(yh)&&(!("description"in mh)||void 0!==yh().description)){var bh={},wh=function(){var t=arguments.length<1||void 0===arguments[0]?void 0:Wr(arguments[0]),e=U(mh,this)?new yh(t):void 0===t?yh():yh(t);return""===t&&(bh[e]=!0),e};Ae(wh,yh),wh.prototype=mh,mh.constructor=wh;var Sh="Symbol(description detection)"===String(yh("description detection")),Eh=b(mh.valueOf),Oh=b(mh.toString),xh=/^Symbol\((.*)\)[^)]+$/,Rh=b("".replace),Ph=b("".slice);so(mh,"description",{configurable:!0,get:function(){var t=Eh(this);if(ut(bh,t))return"";var e=Oh(t),r=Sh?Ph(e,7,-1):Rh(e,xh,"$1");return""===r?void 0:r}}),Ce({global:!0,constructor:!0,forced:!0},{Symbol:wh})}bl("hasInstance"),bl("isConcatSpreadable"),bl("iterator"),bl("match"),bl("matchAll"),bl("replace"),bl("search"),bl("species"),bl("split"),bl("toPrimitive"),wl(),bl("toStringTag"),an(L("Symbol"),"Symbol"),bl("unscopables"),an(i.JSON,"JSON",!0),an(Math,"Math",!0);var Ah=Ct.f,jh=dt("metadata"),kh=Function.prototype;void 0===kh[jh]&&Ah(kh,jh,{value:null});var Ih=Ct.f,Th=Rt.f,Mh=i.Symbol;if(bl("asyncDispose"),Mh){var Lh=Th(Mh,"asyncDispose");Lh.enumerable&&Lh.configurable&&Lh.writable&&Ih(Mh,"asyncDispose",{value:Lh.value,enumerable:!1,configurable:!1,writable:!1})}var Uh=Ct.f,Nh=Rt.f,Ch=i.Symbol;if(bl("dispose"),Ch){var _h=Nh(Ch,"dispose");_h.enumerable&&_h.configurable&&_h.writable&&Uh(Ch,"dispose",{value:_h.value,enumerable:!1,configurable:!1,writable:!1})}bl("metadata");var Fh=L("Symbol"),Bh=Fh.keyFor,Dh=b(Fh.prototype.valueOf),zh=Fh.isRegisteredSymbol||function(t){try{return void 0!==Bh(Dh(t))}catch(t){return!1}};Ce({target:"Symbol",stat:!0},{isRegisteredSymbol:zh});for(var Wh=L("Symbol"),qh=Wh.isWellKnownSymbol,Hh=L("Object","getOwnPropertyNames"),$h=b(Wh.prototype.valueOf),Kh=nt("wks"),Gh=0,Vh=Hh(Wh),Yh=Vh.length;Gh<Yh;Gh++)try{var Xh=Vh[Gh];G(Wh[Xh])&&dt(Xh)}catch(t){}var Jh=function(t){if(qh&&qh(t))return!0;try{for(var e=$h(t),r=0,n=Hh(Kh),o=n.length;r<o;r++)if(Kh[n[r]]==e)return!0}catch(t){}return!1};Ce({target:"Symbol",stat:!0,forced:!0},{isWellKnownSymbol:Jh}),bl("customMatcher"),bl("observable"),Ce({target:"Symbol",stat:!0,name:"isRegisteredSymbol"},{isRegistered:zh}),Ce({target:"Symbol",stat:!0,name:"isWellKnownSymbol",forced:!0},{isWellKnown:Jh}),bl("matcher"),bl("metadataKey"),bl("patternMatch"),bl("replaceAll"),yl.f("asyncIterator");var Qh=Gr.codeAt;Ce({target:"String",proto:!0},{codePointAt:function(t){return Qh(this,t)}}),Ze("String","codePointAt");var Zh=TypeError,tp=function(t){if(es(t))throw new Zh("The method doesn't accept regular expressions");return t},ep=dt("match"),rp=function(t){var e=/./;try{"/./"[t](e)}catch(r){try{return e[ep]=!1,"/./"[t](e)}catch(t){}}return!1},np=Rt.f,op=or("".slice),ip=Math.min,ap=rp("endsWith"),up=!ap&&!!function(){var t=np(String.prototype,"endsWith");return t&&!t.writable}();Ce({target:"String",proto:!0,forced:!up&&!ap},{endsWith:function(t){var e=Wr(j(this));tp(t);var r=arguments.length>1?arguments[1]:void 0,n=e.length,o=void 0===r?n:ip(ve(r),n),i=Wr(t);return op(e,o-i.length,o)===i}}),Ze("String","endsWith");var sp=RangeError,cp=String.fromCharCode,fp=String.fromCodePoint,lp=b([].join);Ce({target:"String",stat:!0,arity:1,forced:!!fp&&1!==fp.length},{fromCodePoint:function(t){for(var e,r=[],n=arguments.length,o=0;n>o;){if(e=+arguments[o++],he(e,1114111)!==e)throw new sp(e+" is not a valid code point");r[o]=e<65536?cp(e):cp(55296+((e-=65536)>>10),e%1024+56320)}return lp(r,"")}});var hp=b("".indexOf);Ce({target:"String",proto:!0,forced:!rp("includes")},{includes:function(t){return!!~hp(Wr(j(this)),Wr(tp(t)),arguments.length>1?arguments[1]:void 0)}}),Ze("String","includes"),b(un.String);var pp=/Version\/10(?:\.\d+){1,2}(?: [\w./]+)?(?: Mobile\/\w+)? Safari\//.test(_),vp=Xc.start;Ce({target:"String",proto:!0,forced:pp},{padStart:function(t){return vp(this,t,arguments.length>1?arguments[1]:void 0)}}),Ze("String","padStart");var dp=Xc.end;Ce({target:"String",proto:!0,forced:pp},{padEnd:function(t){return dp(this,t,arguments.length>1?arguments[1]:void 0)}}),Ze("String","padEnd");var gp=b([].push),yp=b([].join);Ce({target:"String",stat:!0},{raw:function(t){var e=k(it(t).raw),r=de(e);if(!r)return"";for(var n=arguments.length,o=[],i=0;;){if(gp(o,Wr(e[i++])),i===r)return yp(o,"");i<n&&gp(o,Wr(arguments[i]))}}}),Ce({target:"String",proto:!0},{repeat:$c}),Ze("String","repeat");var mp=Rt.f,bp=or("".slice),wp=Math.min,Sp=rp("startsWith"),Ep=!Sp&&!!function(){var t=mp(String.prototype,"startsWith");return t&&!t.writable}();Ce({target:"String",proto:!0,forced:!Ep&&!Sp},{startsWith:function(t){var e=Wr(j(this));tp(t);var r=ve(wp(arguments.length>1?arguments[1]:void 0,e.length)),n=Wr(t);return bp(e,r,r+n.length)===n}}),Ze("String","startsWith");var Op=zt.PROPER,xp=function(t){return a(function(){return!!Mi[t]()||"​᠎"!=="​᠎"[t]()||Op&&Mi[t].name!==t})},Rp=_i.start,Pp=xp("trimStart")?function(){return Rp(this)}:"".trimStart;Ce({target:"String",proto:!0,name:"trimStart",forced:"".trimLeft!==Pp},{trimLeft:Pp}),Ce({target:"String",proto:!0,name:"trimStart",forced:"".trimStart!==Pp},{trimStart:Pp}),Ze("String","trimLeft");var Ap=_i.end,jp=xp("trimEnd")?function(){return Ap(this)}:"".trimEnd;Ce({target:"String",proto:!0,name:"trimEnd",forced:"".trimRight!==jp},{trimRight:jp}),Ce({target:"String",proto:!0,name:"trimEnd",forced:"".trimEnd!==jp},{trimEnd:jp}),Ze("String","trimRight");var kp=Object.getOwnPropertyDescriptor,Ip=function(t){if(!u)return i[t];var e=kp(i,t);return e&&e.value},Tp=dt("iterator"),Mp=!a(function(){var t=new URL("b?a=1&b=2&c=3","https://a"),e=t.searchParams,r=new URLSearchParams("a=1&a=2&b=3"),n="";return t.pathname="c%20d",e.forEach(function(t,r){e.delete("b"),n+=r+t}),r.delete("a",2),r.delete("b",void 0),!e.size&&!u||!e.sort||"https://a/c%20d?a=1&c=3"!==t.href||"3"!==e.get("c")||"a=1"!==String(new URLSearchParams("?a=1"))||!e[Tp]||"a"!==new URL("https://a@b").username||"b"!==new URLSearchParams(new URLSearchParams("a=b")).get("a")||"xn--e1aybc"!==new URL("https://тест").host||"#%D0%B1"!==new URL("https://a#б").hash||"a1c3"!==n||"x"!==new URL("https://x",void 0).host}),Lp=TypeError,Up=function(t,e){if(t<e)throw new Lp("Not enough arguments");return t},Np=Math.floor,Cp=function(t,e){var r=t.length;if(r<8)for(var n,o,i=1;i<r;){for(o=i,n=t[i];o&&e(t[o-1],n)>0;)t[o]=t[--o];o!==i++&&(t[o]=n)}else for(var a=Np(r/2),u=Cp(vo(t,0,a),e),s=Cp(vo(t,a),e),c=u.length,f=s.length,l=0,h=0;l<c||h<f;)t[l+h]=l<c&&h<f?e(u[l],s[h])<=0?u[l++]:s[h++]:l<c?u[l++]:s[h++];return t},_p=Cp,Fp=dt("iterator"),Bp="URLSearchParams",Dp=Bp+"Iterator",zp=ne.set,Wp=ne.getterFor(Bp),qp=ne.getterFor(Dp),Hp=Ip("fetch"),$p=Ip("Request"),Kp=Ip("Headers"),Gp=$p&&$p.prototype,Vp=Kp&&Kp.prototype,Yp=i.TypeError,Xp=i.encodeURIComponent,Jp=String.fromCharCode,Qp=L("String","fromCodePoint"),Zp=parseInt,tv=b("".charAt),ev=b([].join),rv=b([].push),nv=b("".replace),ov=b([].shift),iv=b([].splice),av=b("".split),uv=b("".slice),sv=b(/./.exec),cv=/\+/g,fv=/^[0-9a-f]+$/i,lv=function(t,e){var r=uv(t,e,e+2);return sv(fv,r)?Zp(r,16):NaN},hv=function(t){for(var e=0,r=128;r>0&&0!=(t&r);r>>=1)e++;return e},pv=function(t){var e=null;switch(t.length){case 1:e=t[0];break;case 2:e=(31&t[0])<<6|63&t[1];break;case 3:e=(15&t[0])<<12|(63&t[1])<<6|63&t[2];break;case 4:e=(7&t[0])<<18|(63&t[1])<<12|(63&t[2])<<6|63&t[3]}return e>1114111?null:e},vv=function(t){for(var e=(t=nv(t,cv," ")).length,r="",n=0;n<e;){var o=tv(t,n);if("%"===o){if("%"===tv(t,n+1)||n+3>e){r+="%",n++;continue}var i=lv(t,n+1);if(i!=i){r+=o,n++;continue}n+=2;var a=hv(i);if(0===a)o=Jp(i);else{if(1===a||a>4){r+="�",n++;continue}for(var u=[i],s=1;s<a&&!(3+ ++n>e||"%"!==tv(t,n));){var c=lv(t,n+1);if(c!=c){n+=3;break}if(c>191||c<128)break;rv(u,c),n+=2,s++}if(u.length!==a){r+="�";continue}var f=pv(u);null===f?r+="�":o=Qp(f)}}r+=o,n++}return r},dv=/[!'()~]|%20/g,gv={"!":"%21","'":"%27","(":"%28",")":"%29","~":"%7E","%20":"+"},yv=function(t){return gv[t]},mv=function(t){return nv(Xp(t),dv,yv)},bv=fn(function(t,e){zp(this,{type:Dp,target:Wp(t).entries,index:0,kind:e})},Bp,function(){var t=qp(this),e=t.target,r=t.index++;if(!e||r>=e.length)return t.target=null,Pn(void 0,!0);var n=e[r];switch(t.kind){case"keys":return Pn(n.key,!1);case"values":return Pn(n.value,!1)}return Pn([n.key,n.value],!1)},!0),wv=function(t){this.entries=[],this.url=null,void 0!==t&&(M(t)?this.parseObject(t):this.parseQuery("string"==typeof t?"?"===tv(t,0)?uv(t,1):t:Wr(t)))};wv.prototype={type:Bp,bindURL:function(t){this.url=t,this.update()},parseObject:function(t){var e,r,n,o,i,a,u,s=this.entries,c=Fn(t);if(c)for(r=(e=Dn(t,c)).next;!(n=f(r,e)).done;){if(o=Dn(kt(n.value)),(a=f(i=o.next,o)).done||(u=f(i,o)).done||!f(i,o).done)throw new Yp("Expected sequence with length 2");rv(s,{key:Wr(a.value),value:Wr(u.value)})}else for(var l in t)ut(t,l)&&rv(s,{key:l,value:Wr(t[l])})},parseQuery:function(t){if(t)for(var e,r,n=this.entries,o=av(t,"&"),i=0;i<o.length;)(e=o[i++]).length&&(r=av(e,"="),rv(n,{key:vv(ov(r)),value:vv(ev(r,"="))}))},serialize:function(){for(var t,e=this.entries,r=[],n=0;n<e.length;)t=e[n++],rv(r,mv(t.key)+"="+mv(t.value));return ev(r,"&")},update:function(){this.entries.length=0,this.parseQuery(this.url.query)},updateURL:function(){this.url&&this.url.update()}};var Sv=function(){ko(this,Ev);var t=zp(this,new wv(arguments.length>0?arguments[0]:void 0));u||(this.size=t.entries.length)},Ev=Sv.prototype;if(Mo(Ev,{append:function(t,e){var r=Wp(this);Up(arguments.length,2),rv(r.entries,{key:Wr(t),value:Wr(e)}),u||this.length++,r.updateURL()},delete:function(t){for(var e=Wp(this),r=Up(arguments.length,1),n=e.entries,o=Wr(t),i=r<2?void 0:arguments[1],a=void 0===i?i:Wr(i),s=0;s<n.length;){var c=n[s];if(c.key!==o||void 0!==a&&c.value!==a)s++;else if(iv(n,s,1),void 0!==a)break}u||(this.size=n.length),e.updateURL()},get:function(t){var e=Wp(this).entries;Up(arguments.length,1);for(var r=Wr(t),n=0;n<e.length;n++)if(e[n].key===r)return e[n].value;return null},getAll:function(t){var e=Wp(this).entries;Up(arguments.length,1);for(var r=Wr(t),n=[],o=0;o<e.length;o++)e[o].key===r&&rv(n,e[o].value);return n},has:function(t){for(var e=Wp(this).entries,r=Up(arguments.length,1),n=Wr(t),o=r<2?void 0:arguments[1],i=void 0===o?o:Wr(o),a=0;a<e.length;){var u=e[a++];if(u.key===n&&(void 0===i||u.value===i))return!0}return!1},set:function(t,e){var r=Wp(this);Up(arguments.length,1);for(var n,o=r.entries,i=!1,a=Wr(t),s=Wr(e),c=0;c<o.length;c++)(n=o[c]).key===a&&(i?iv(o,c--,1):(i=!0,n.value=s));i||rv(o,{key:a,value:s}),u||(this.size=o.length),r.updateURL()},sort:function(){var t=Wp(this);_p(t.entries,function(t,e){return t.key>e.key?1:-1}),t.updateURL()},forEach:function(t){for(var e,r=Wp(this).entries,n=ar(t,arguments.length>1?arguments[1]:void 0),o=0;o<r.length;)n((e=r[o++]).value,e.key,this)},keys:function(){return new bv(this,"keys")},values:function(){return new bv(this,"values")},entries:function(){return new bv(this,"entries")}},{enumerable:!0}),ie(Ev,Fp,Ev.entries,{name:"entries"}),ie(Ev,"toString",function(){return Wp(this).serialize()},{enumerable:!0}),u&&so(Ev,"size",{get:function(){return Wp(this).entries.length},configurable:!0,enumerable:!0}),an(Sv,Bp),Ce({global:!0,constructor:!0,forced:!Mp},{URLSearchParams:Sv}),!Mp&&T(Kp)){var Ov=b(Vp.has),xv=b(Vp.set),Rv=function(t){if(M(t)){var e,r=t.body;if(pr(r)===Bp)return e=t.headers?new Kp(t.headers):new Kp,Ov(e,"content-type")||xv(e,"content-type","application/x-www-form-urlencoded;charset=UTF-8"),Ve(t,{body:d(0,Wr(r)),headers:d(0,e)})}return t};if(T(Hp)&&Ce({global:!0,enumerable:!0,dontCallGetSet:!0,forced:!0},{fetch:function(t){return Hp(t,arguments.length>1?Rv(arguments[1]):{})}}),T($p)){var Pv=function(t){return ko(this,Gp),new $p(t,arguments.length>1?Rv(arguments[1]):{})};Gp.constructor=Pv,Pv.prototype=Gp,Ce({global:!0,constructor:!0,dontCallGetSet:!0,forced:!0},{Request:Pv})}}var Av={URLSearchParams:Sv,getState:Wp},jv=URLSearchParams,kv=jv.prototype,Iv=b(kv.append),Tv=b(kv.delete),Mv=b(kv.forEach),Lv=b([].push),Uv=new jv("a=1&a=2&b=3");Uv.delete("a",1),Uv.delete("b",void 0),Uv+""!="a=2"&&ie(kv,"delete",function(t){var e=arguments.length,r=e<2?void 0:arguments[1];if(e&&void 0===r)return Tv(this,t);var n=[];Mv(this,function(t,e){Lv(n,{key:e,value:t})}),Up(e,1);for(var o,i=Wr(t),a=Wr(r),u=0,s=0,c=!1,f=n.length;u<f;)o=n[u++],c||o.key===i?(c=!0,Tv(this,o.key)):s++;for(;s<f;)(o=n[s++]).key===i&&o.value===a||Iv(this,o.key,o.value)},{enumerable:!0,unsafe:!0});var Nv=URLSearchParams,Cv=Nv.prototype,_v=b(Cv.getAll),Fv=b(Cv.has),Bv=new Nv("a=1");!Bv.has("a",2)&&Bv.has("a",void 0)||ie(Cv,"has",function(t){var e=arguments.length,r=e<2?void 0:arguments[1];if(e&&void 0===r)return Fv(this,t);var n=_v(this,t);Up(e,1);for(var o=Wr(r),i=0;i<n.length;)if(n[i++]===o)return!0;return!1},{enumerable:!0,unsafe:!0});var Dv=URLSearchParams.prototype,zv=b(Dv.forEach);u&&!("size"in Dv)&&so(Dv,"size",{get:function(){var t=0;return zv(this,function(){t++}),t},configurable:!0,enumerable:!0});var Wv,qv=Object.assign,Hv=Object.defineProperty,$v=b([].concat),Kv=!qv||a(function(){if(u&&1!==qv({b:1},qv(Hv({},"a",{enumerable:!0,get:function(){Hv(this,"b",{value:3,enumerable:!1})}}),{b:2})).b)return!0;var t={},e={},r=Symbol("assign detection"),n="abcdefghijklmnopqrst";return t[r]=7,n.split("").forEach(function(t){e[t]=t}),7!==qv({},t)[r]||_e(qv({},e)).join("")!==n})?function(t,e){for(var r=it(t),n=arguments.length,o=1,i=xe.f,a=v.f;n>o;)for(var s,c=R(arguments[o++]),l=i?$v(_e(c),i(c)):_e(c),h=l.length,p=0;h>p;)s=l[p++],u&&!f(a,c,s)||(r[s]=c[s]);return r}:qv,Gv=2147483647,Vv=/[^\0-\u007E]/,Yv=/[.\u3002\uFF0E\uFF61]/g,Xv="Overflow: input needs wider integers to process",Jv=RangeError,Qv=b(Yv.exec),Zv=Math.floor,td=String.fromCharCode,ed=b("".charCodeAt),rd=b([].join),nd=b([].push),od=b("".replace),id=b("".split),ad=b("".toLowerCase),ud=function(t){return t+22+75*(t<26)},sd=function(t,e,r){var n=0;for(t=r?Zv(t/700):t>>1,t+=Zv(t/e);t>455;)t=Zv(t/35),n+=36;return Zv(n+36*t/(t+38))},cd=function(t){var e=[];t=function(t){for(var e=[],r=0,n=t.length;r<n;){var o=ed(t,r++);if(o>=55296&&o<=56319&&r<n){var i=ed(t,r++);56320==(64512&i)?nd(e,((1023&o)<<10)+(1023&i)+65536):(nd(e,o),r--)}else nd(e,o)}return e}(t);var r,n,o=t.length,i=128,a=0,u=72;for(r=0;r<t.length;r++)(n=t[r])<128&&nd(e,td(n));var s=e.length,c=s;for(s&&nd(e,"-");c<o;){var f=Gv;for(r=0;r<t.length;r++)(n=t[r])>=i&&n<f&&(f=n);var l=c+1;if(f-i>Zv((Gv-a)/l))throw new Jv(Xv);for(a+=(f-i)*l,i=f,r=0;r<t.length;r++){if((n=t[r])<i&&++a>Gv)throw new Jv(Xv);if(n===i){for(var h=a,p=36;;){var v=p<=u?1:p>=u+26?26:p-u;if(h<v)break;var d=h-v,g=36-v;nd(e,td(ud(v+d%g))),h=Zv(d/g),p+=36}nd(e,td(ud(h))),u=sd(a,l,c===s),a=0,c++}}a++,i++}return rd(e,"")},fd=Gr.codeAt,ld=ne.set,hd=ne.getterFor("URL"),pd=Av.URLSearchParams,vd=Av.getState,dd=i.URL,gd=i.TypeError,yd=i.parseInt,md=Math.floor,bd=Math.pow,wd=b("".charAt),Sd=b(/./.exec),Ed=b([].join),Od=b(1..toString),xd=b([].pop),Rd=b([].push),Pd=b("".replace),Ad=b([].shift),jd=b("".split),kd=b("".slice),Id=b("".toLowerCase),Td=b([].unshift),Md="Invalid scheme",Ld="Invalid host",Ud="Invalid port",Nd=/[a-z]/i,Cd=/[\d+-.a-z]/i,_d=/\d/,Fd=/^0x/i,Bd=/^[0-7]+$/,Dd=/^\d+$/,zd=/^[\da-f]+$/i,Wd=/[\0\t\n\r #%/:<>?@[\\\]^|]/,qd=/[\0\t\n\r #/:<>?@[\\\]^|]/,Hd=/^[\u0000-\u0020]+/,$d=/(^|[^\u0000-\u0020])[\u0000-\u0020]+$/,Kd=/[\t\n\r]/g,Gd=function(t){var e,r,n,o;if("number"==typeof t){for(e=[],r=0;r<4;r++)Td(e,t%256),t=md(t/256);return Ed(e,".")}if("object"==typeof t){for(e="",n=function(t){for(var e=null,r=1,n=null,o=0,i=0;i<8;i++)0!==t[i]?(o>r&&(e=n,r=o),n=null,o=0):(null===n&&(n=i),++o);return o>r?n:e}(t),r=0;r<8;r++)o&&0===t[r]||(o&&(o=!1),n===r?(e+=r?":":"::",o=!0):(e+=Od(t[r],16),r<7&&(e+=":")));return"["+e+"]"}return t},Vd={},Yd=Kv({},Vd,{" ":1,'"':1,"<":1,">":1,"`":1}),Xd=Kv({},Yd,{"#":1,"?":1,"{":1,"}":1}),Jd=Kv({},Xd,{"/":1,":":1,";":1,"=":1,"@":1,"[":1,"\\":1,"]":1,"^":1,"|":1}),Qd=function(t,e){var r=fd(t,0);return r>32&&r<127&&!ut(e,t)?t:encodeURIComponent(t)},Zd={ftp:21,file:null,http:80,https:443,ws:80,wss:443},tg=function(t,e){var r;return 2===t.length&&Sd(Nd,wd(t,0))&&(":"===(r=wd(t,1))||!e&&"|"===r)},eg=function(t){var e;return t.length>1&&tg(kd(t,0,2))&&(2===t.length||"/"===(e=wd(t,2))||"\\"===e||"?"===e||"#"===e)},rg=function(t){return"."===t||"%2e"===Id(t)},ng={},og={},ig={},ag={},ug={},sg={},cg={},fg={},lg={},hg={},pg={},vg={},dg={},gg={},yg={},mg={},bg={},wg={},Sg={},Eg={},Og={},xg=function(t,e,r){var n,o,i,a=Wr(t);if(e){if(o=this.parse(a))throw new gd(o);this.searchParams=null}else{if(void 0!==r&&(n=new xg(r,!0)),o=this.parse(a,null,n))throw new gd(o);(i=vd(new pd)).bindURL(this),this.searchParams=i}};xg.prototype={type:"URL",parse:function(t,e,r){var n,o,i,a,u,s=this,c=e||ng,f=0,l="",h=!1,p=!1,v=!1;for(t=Wr(t),e||(s.scheme="",s.username="",s.password="",s.host=null,s.port=null,s.path=[],s.query=null,s.fragment=null,s.cannotBeABaseURL=!1,t=Pd(t,Hd,""),t=Pd(t,$d,"$1")),t=Pd(t,Kd,""),n=Wn(t);f<=n.length;){switch(o=n[f],c){case ng:if(!o||!Sd(Nd,o)){if(e)return Md;c=ig;continue}l+=Id(o),c=og;break;case og:if(o&&(Sd(Cd,o)||"+"===o||"-"===o||"."===o))l+=Id(o);else{if(":"!==o){if(e)return Md;l="",c=ig,f=0;continue}if(e&&(s.isSpecial()!==ut(Zd,l)||"file"===l&&(s.includesCredentials()||null!==s.port)||"file"===s.scheme&&!s.host))return;if(s.scheme=l,e)return void(s.isSpecial()&&Zd[s.scheme]===s.port&&(s.port=null));l="","file"===s.scheme?c=gg:s.isSpecial()&&r&&r.scheme===s.scheme?c=ag:s.isSpecial()?c=fg:"/"===n[f+1]?(c=ug,f++):(s.cannotBeABaseURL=!0,Rd(s.path,""),c=Sg)}break;case ig:if(!r||r.cannotBeABaseURL&&"#"!==o)return Md;if(r.cannotBeABaseURL&&"#"===o){s.scheme=r.scheme,s.path=vo(r.path),s.query=r.query,s.fragment="",s.cannotBeABaseURL=!0,c=Og;break}c="file"===r.scheme?gg:sg;continue;case ag:if("/"!==o||"/"!==n[f+1]){c=sg;continue}c=lg,f++;break;case ug:if("/"===o){c=hg;break}c=wg;continue;case sg:if(s.scheme=r.scheme,o===Wv)s.username=r.username,s.password=REDACTED:PASSWORD if("/"===o||"\\"===o&&s.isSpecial())c=cg;else if("?"===o)s.username=r.username,s.password=REDACTED:PASSWORD"",c=Eg;else{if("#"!==o){s.username=r.username,s.password=REDACTED:PASSWORD"",c=Og}break;case cg:if(!s.isSpecial()||"/"!==o&&"\\"!==o){if("/"!==o){s.username=r.username,s.password=REDACTED:PASSWORD c=lg;break;case fg:if(c=lg,"/"!==o||"/"!==wd(l,f+1))continue;f++;break;case lg:if("/"!==o&&"\\"!==o){c=hg;continue}break;case hg:if("@"===o){h&&(l="%40"+l),h=!0,i=Wn(l);for(var d=0;d<i.length;d++){var g=i[d];if(":"!==g||v){var y=Qd(g,Jd);v?s.password+=y:s.username+=y}else v=!0}l=""}else if(o===Wv||"/"===o||"?"===o||"#"===o||"\\"===o&&s.isSpecial()){if(h&&""===l)return"Invalid authority";f-=Wn(l).length+1,l="",c=pg}else l+=o;break;case pg:case vg:if(e&&"file"===s.scheme){c=mg;continue}if(":"!==o||p){if(o===Wv||"/"===o||"?"===o||"#"===o||"\\"===o&&s.isSpecial()){if(s.isSpecial()&&""===l)return Ld;if(e&&""===l&&(s.includesCredentials()||null!==s.port))return;if(a=s.parseHost(l))return a;if(l="",c=bg,e)return;continue}"["===o?p=!0:"]"===o&&(p=!1),l+=o}else{if(""===l)return Ld;if(a=s.parseHost(l))return a;if(l="",c=dg,e===vg)return}break;case dg:if(!Sd(_d,o)){if(o===Wv||"/"===o||"?"===o||"#"===o||"\\"===o&&s.isSpecial()||e){if(""!==l){var m=yd(l,10);if(m>65535)return Ud;s.port=s.isSpecial()&&m===Zd[s.scheme]?null:m,l=""}if(e)return;c=bg;continue}return Ud}l+=o;break;case gg:if(s.scheme="file","/"===o||"\\"===o)c=yg;else{if(!r||"file"!==r.scheme){c=wg;continue}switch(o){case Wv:s.host=r.host,s.path=vo(r.path),s.query=r.query;break;case"?":s.host=r.host,s.path=vo(r.path),s.query="",c=Eg;break;case"#":s.host=r.host,s.path=vo(r.path),s.query=r.query,s.fragment="",c=Og;break;default:eg(Ed(vo(n,f),""))||(s.host=r.host,s.path=vo(r.path),s.shortenPath()),c=wg;continue}}break;case yg:if("/"===o||"\\"===o){c=mg;break}r&&"file"===r.scheme&&!eg(Ed(vo(n,f),""))&&(tg(r.path[0],!0)?Rd(s.path,r.path[0]):s.host=r.host),c=wg;continue;case mg:if(o===Wv||"/"===o||"\\"===o||"?"===o||"#"===o){if(!e&&tg(l))c=wg;else if(""===l){if(s.host="",e)return;c=bg}else{if(a=s.parseHost(l))return a;if("localhost"===s.host&&(s.host=""),e)return;l="",c=bg}continue}l+=o;break;case bg:if(s.isSpecial()){if(c=wg,"/"!==o&&"\\"!==o)continue}else if(e||"?"!==o)if(e||"#"!==o){if(o!==Wv&&(c=wg,"/"!==o))continue}else s.fragment="",c=Og;else s.query="",c=Eg;break;case wg:if(o===Wv||"/"===o||"\\"===o&&s.isSpecial()||!e&&("?"===o||"#"===o)){if(".."===(u=Id(u=l))||"%2e."===u||".%2e"===u||"%2e%2e"===u?(s.shortenPath(),"/"===o||"\\"===o&&s.isSpecial()||Rd(s.path,"")):rg(l)?"/"===o||"\\"===o&&s.isSpecial()||Rd(s.path,""):("file"===s.scheme&&!s.path.length&&tg(l)&&(s.host&&(s.host=""),l=wd(l,0)+":"),Rd(s.path,l)),l="","file"===s.scheme&&(o===Wv||"?"===o||"#"===o))for(;s.path.length>1&&""===s.path[0];)Ad(s.path);"?"===o?(s.query="",c=Eg):"#"===o&&(s.fragment="",c=Og)}else l+=Qd(o,Xd);break;case Sg:"?"===o?(s.query="",c=Eg):"#"===o?(s.fragment="",c=Og):o!==Wv&&(s.path[0]+=Qd(o,Vd));break;case Eg:e||"#"!==o?o!==Wv&&("'"===o&&s.isSpecial()?s.query+="%27":s.query+="#"===o?"%23":Qd(o,Vd)):(s.fragment="",c=Og);break;case Og:o!==Wv&&(s.fragment+=Qd(o,Yd))}f++}},parseHost:function(t){var e,r,n;if("["===wd(t,0)){if("]"!==wd(t,t.length-1))return Ld;if(e=function(t){var e,r,n,o,i,a,u,s=[0,0,0,0,0,0,0,0],c=0,f=null,l=0,h=function(){return wd(t,l)};if(":"===h()){if(":"!==wd(t,1))return;l+=2,f=++c}for(;h();){if(8===c)return;if(":"!==h()){for(e=r=0;r<4&&Sd(zd,h());)e=16*e+yd(h(),16),l++,r++;if("."===h()){if(0===r)return;if(l-=r,c>6)return;for(n=0;h();){if(o=null,n>0){if(!("."===h()&&n<4))return;l++}if(!Sd(_d,h()))return;for(;Sd(_d,h());){if(i=yd(h(),10),null===o)o=i;else{if(0===o)return;o=10*o+i}if(o>255)return;l++}s[c]=256*s[c]+o,2!=++n&&4!==n||c++}if(4!==n)return;break}if(":"===h()){if(l++,!h())return}else if(h())return;s[c++]=e}else{if(null!==f)return;l++,f=++c}}if(null!==f)for(a=c-f,c=7;0!==c&&a>0;)u=s[c],s[c--]=s[f+a-1],s[f+--a]=u;else if(8!==c)return;return s}(kd(t,1,-1)),!e)return Ld;this.host=e}else if(this.isSpecial()){if(t=function(t){var e,r,n=[],o=id(od(ad(t),Yv,"."),".");for(e=0;e<o.length;e++)nd(n,Qv(Vv,r=o[e])?"xn--"+cd(r):r);return rd(n,".")}(t),Sd(Wd,t))return Ld;if(e=function(t){var e,r,n,o,i,a,u,s=jd(t,".");if(s.length&&""===s[s.length-1]&&s.length--,(e=s.length)>4)return t;for(r=[],n=0;n<e;n++){if(""===(o=s[n]))return t;if(i=10,o.length>1&&"0"===wd(o,0)&&(i=Sd(Fd,o)?16:8,o=kd(o,8===i?1:2)),""===o)a=0;else{if(!Sd(10===i?Dd:8===i?Bd:zd,o))return t;a=yd(o,i)}Rd(r,a)}for(n=0;n<e;n++)if(a=r[n],n===e-1){if(a>=bd(256,5-e))return null}else if(a>255)return null;for(u=xd(r),n=0;n<r.length;n++)u+=r[n]*bd(256,3-n);return u}(t),null===e)return Ld;this.host=e}else{if(Sd(qd,t))return Ld;for(e="",r=Wn(t),n=0;n<r.length;n++)e+=Qd(r[n],Vd);this.host=e}},cannotHaveUsernamePasswordPort:function(){return!this.host||this.cannotBeABaseURL||"file"===this.scheme},includesCredentials:function(){return""!==this.username||""!==this.password},isSpecial:function(){return ut(Zd,this.scheme)},shortenPath:function(){var t=this.path,e=t.length;!e||"file"===this.scheme&&1===e&&tg(t[0],!0)||t.length--},serialize:function(){var t=this,e=t.scheme,r=t.username,n=t.password,o=t.host,i=t.port,a=t.path,u=t.query,s=t.fragment,c=e+":";return null!==o?(c+="//",t.includesCredentials()&&(c+=r+(n?":"+n:"")+"@"),c+=Gd(o),null!==i&&(c+=":"+i)):"file"===e&&(c+="//"),c+=t.cannotBeABaseURL?a[0]:a.length?"/"+Ed(a,"/"):"",null!==u&&(c+="?"+u),null!==s&&(c+="#"+s),c},setHref:function(t){var e=this.parse(t);if(e)throw new gd(e);this.searchParams.update()},getOrigin:function(){var t=this.scheme,e=this.port;if("blob"===t)try{return new Rg(t.path[0]).origin}catch(t){return"null"}return"file"!==t&&this.isSpecial()?t+"://"+Gd(this.host)+(null!==e?":"+e:""):"null"},getProtocol:function(){return this.scheme+":"},setProtocol:function(t){this.parse(Wr(t)+":",ng)},getUsername:function(){return this.username},setUsername:function(t){var e=Wn(Wr(t));if(!this.cannotHaveUsernamePasswordPort()){this.username="";for(var r=0;r<e.length;r++)this.username+=Qd(e[r],Jd)}},getPassword:REDACTED:PASSWORD this.password},setPassword:REDACTED:PASSWORD e=Wn(Wr(t));if(!this.cannotHaveUsernamePasswordPort()){this.password="";for(var r=0;r<e.length;r++)this.password+=Qd(e[r],Jd)}},getHost:function(){var t=this.host,e=this.port;return null===t?"":null===e?Gd(t):Gd(t)+":"+e},setHost:function(t){this.cannotBeABaseURL||this.parse(t,pg)},getHostname:function(){var t=this.host;return null===t?"":Gd(t)},setHostname:function(t){this.cannotBeABaseURL||this.parse(t,vg)},getPort:function(){var t=this.port;return null===t?"":Wr(t)},setPort:function(t){this.cannotHaveUsernamePasswordPort()||(""===(t=Wr(t))?this.port=null:this.parse(t,dg))},getPathname:function(){var t=this.path;return this.cannotBeABaseURL?t[0]:t.length?"/"+Ed(t,"/"):""},setPathname:function(t){this.cannotBeABaseURL||(this.path=[],this.parse(t,bg))},getSearch:function(){var t=this.query;return t?"?"+t:""},setSearch:function(t){""===(t=Wr(t))?this.query=null:("?"===wd(t,0)&&(t=kd(t,1)),this.query="",this.parse(t,Eg)),this.searchParams.update()},getSearchParams:function(){return this.searchParams.facade},getHash:function(){var t=this.fragment;return t?"#"+t:""},setHash:function(t){""!==(t=Wr(t))?("#"===wd(t,0)&&(t=kd(t,1)),this.fragment="",this.parse(t,Og)):this.fragment=null},update:function(){this.query=this.searchParams.serialize()||null}};var Rg=function(t){var e=ko(this,Pg),r=Up(arguments.length,1)>1?arguments[1]:void 0,n=ld(e,new xg(t,!1,r));u||(e.href=n.serialize(),e.origin=n.getOrigin(),e.protocol=n.getProtocol(),e.username=n.getUsername(),e.password=REDACTED:PASSWORD hd(this)[t]()},set:e&&function(t){return hd(this)[e](t)},configurable:!0,enumerable:!0}};if(u&&(so(Pg,"href",Ag("serialize","setHref")),so(Pg,"origin",Ag("getOrigin")),so(Pg,"protocol",Ag("getProtocol","setProtocol")),so(Pg,"username",Ag("getUsername","setUsername")),so(Pg,"password",Ag("getPassword","setPassword")),so(Pg,"host",Ag("getHost","setHost")),so(Pg,"hostname",Ag("getHostname","setHostname")),so(Pg,"port",Ag("getPort","setPort")),so(Pg,"pathname",Ag("getPathname","setPathname")),so(Pg,"search",Ag("getSearch","setSearch")),so(Pg,"searchParams",Ag("getSearchParams")),so(Pg,"hash",Ag("getHash","setHash"))),ie(Pg,"toJSON",function(){return hd(this).serialize()},{enumerable:!0}),ie(Pg,"toString",function(){return hd(this).serialize()},{enumerable:!0}),dd){var jg=dd.createObjectURL,kg=dd.revokeObjectURL;jg&&ie(Rg,"createObjectURL",ar(jg,dd)),kg&&ie(Rg,"revokeObjectURL",ar(kg,dd))}an(Rg,"URL"),Ce({global:!0,constructor:!0,forced:!Mp,sham:!u},{URL:Rg});var Ig=L("URL"),Tg=Mp&&a(function(){Ig.canParse()}),Mg=a(function(){return 1!==Ig.canParse.length});Ce({target:"URL",stat:!0,forced:!Tg||Mg},{canParse:function(t){var e=Up(arguments.length,1),r=Wr(t),n=e<2||void 0===arguments[1]?void 0:Wr(arguments[1]);try{return!!new Ig(r,n)}catch(t){return!1}}});var Lg=L("URL");Ce({target:"URL",stat:!0,forced:!Mp},{parse:function(t){var e=Up(arguments.length,1),r=Wr(t),n=e<2||void 0===arguments[1]?void 0:Wr(arguments[1]);try{return new Lg(r,n)}catch(t){return null}}}),Ce({target:"URL",proto:!0,enumerable:!0},{toJSON:function(){return f(URL.prototype.toString,this)}});var Ug=WeakMap.prototype,Ng={WeakMap:WeakMap,set:b(Ug.set),get:b(Ug.get),has:b(Ug.has),remove:b(Ug.delete)},Cg=Ng.has,_g=function(t){return Cg(t),t},Fg=Ng.get,Bg=Ng.has,Dg=Ng.set;Ce({target:"WeakMap",proto:!0,real:!0,forced:!0},{emplace:function(t,e){var r,n,o=_g(this);return Bg(o,t)?(r=Fg(o,t),"update"in e&&(r=e.update(r,t,o),Dg(o,t,r)),r):(n=e.insert(t,o),Dg(o,t,n),n)}}),Ce({target:"WeakMap",stat:!0,forced:!0},{from:ei(Ng.WeakMap,Ng.set,!0)}),Ce({target:"WeakMap",stat:!0,forced:!0},{of:ri(Ng.WeakMap,Ng.set,!0)});var zg=Ng.remove;Ce({target:"WeakMap",proto:!0,real:!0,forced:!0},{deleteAll:function(){for(var t,e=_g(this),r=!0,n=0,o=arguments.length;n<o;n++)t=zg(e,arguments[n]),r=r&&t;return!!r}}),Ce({target:"WeakMap",proto:!0,real:!0,forced:!0},{upsert:Ii}),To("WeakSet",function(t){return function(){return t(this,arguments.length?arguments[0]:void 0)}},eu);var Wg=WeakSet.prototype,qg={WeakSet:WeakSet,add:b(Wg.add),has:b(Wg.has),remove:b(Wg.delete)},Hg=qg.has,$g=function(t){return Hg(t),t},Kg=qg.add;Ce({target:"WeakSet",proto:!0,real:!0,forced:!0},{addAll:function(){for(var t=$g(this),e=0,r=arguments.length;e<r;e++)Kg(t,arguments[e]);return t}});var Gg=qg.remove;Ce({target:"WeakSet",proto:!0,real:!0,forced:!0},{deleteAll:function(){for(var t,e=$g(this),r=!0,n=0,o=arguments.length;n<o;n++)t=Gg(e,arguments[n]),r=r&&t;return!!r}}),Ce({target:"WeakSet",stat:!0,forced:!0},{from:ei(qg.WeakSet,qg.add,!1)}),Ce({target:"WeakSet",stat:!0,forced:!0},{of:ri(qg.WeakSet,qg.add,!1)});var Vg=Error,Yg=b("".replace),Xg=String(new Vg("zxcasd").stack),Jg=/\n\s*at [^:]*:[^\n]*/,Qg=Jg.test(Xg),Zg=!a(function(){var t=new Error("a");return!("stack"in t)||(Object.defineProperty(t,"stack",d(1,7)),7!==t.stack)}),ty=Error.captureStackTrace,ey=dt("toStringTag"),ry=Error,ny=[].push,oy=function(t,e){var r,n,o,i,a,u=U(iy,this);dn?r=dn(new ry,u?Qr(this):iy):(r=u?this:Ve(iy),_t(r,ey,"Error")),void 0!==e&&_t(r,"message",function(t,e){return void 0===t?arguments.length<2?"":e:Wr(t)}(e)),i=r,a=r.stack,Zg&&(ty?ty(i,oy):_t(i,"stack",function(t,e){if(Qg&&"string"==typeof t&&!Vg.prepareStackTrace)for(;e--;)t=Yg(t,Jg,"");return t}(a,1))),arguments.length>2&&(n=r,M(o=arguments[2])&&"cause"in o&&_t(n,"cause",o.cause));var s=[];return Ao(t,ny,{that:s}),_t(r,"errors",s),r};dn?dn(oy,ry):Ae(oy,ry,{name:!0});var iy=oy.prototype=Ve(ry.prototype,{constructor:d(1,oy),message:d(1,""),name:d(1,"AggregateError")});Ce({global:!0,constructor:!0,arity:2},{AggregateError:oy});var ay,uy,sy,cy,fy=function(t){return _.slice(0,t.length)===t},ly=fy("Bun/")?"BUN":fy("Cloudflare-Workers")?"CLOUDFLARE":fy("Deno/")?"DENO":fy("Node.js/")?"NODE":i.Bun&&"string"==typeof Bun.version?"BUN":i.Deno&&"object"==typeof Deno.version?"DENO":"process"===E(i.process)?"NODE":i.window&&i.document?"BROWSER":"REST",hy="NODE"===ly,py=/(?:ipad|iphone|ipod).*applewebkit/i.test(_),vy=i.setImmediate,dy=i.clearImmediate,gy=i.process,yy=i.Dispatch,my=i.Function,by=i.MessageChannel,wy=i.String,Sy=0,Ey={},Oy="onreadystatechange";a(function(){ay=i.location});var xy=function(t){if(ut(Ey,t)){var e=Ey[t];delete Ey[t],e()}},Ry=function(t){return function(){xy(t)}},Py=function(t){xy(t.data)},Ay=function(t){i.postMessage(wy(t),ay.protocol+"//"+ay.host)};vy&&dy||(vy=function(t){Up(arguments.length,1);var e=T(t)?t:my(t),r=vo(arguments,1);return Ey[++Sy]=function(){Ra(e,void 0,r)},uy(Sy),Sy},dy=function(t){delete Ey[t]},hy?uy=function(t){gy.nextTick(Ry(t))}:yy&&yy.now?uy=function(t){yy.now(Ry(t))}:by&&!py?(cy=(sy=new by).port2,sy.port1.onmessage=Py,uy=ar(cy.postMessage,cy)):i.addEventListener&&T(i.postMessage)&&!i.importScripts&&ay&&"file:"!==ay.protocol&&!a(Ay)?(uy=Ay,i.addEventListener("message",Py,!1)):uy=Oy in Et("script")?function(t){De.appendChild(Et("script"))[Oy]=function(){De.removeChild(this),xy(t)}}:function(t){setTimeout(Ry(t),0)});var jy={set:vy,clear:dy},ky=function(){this.head=null,this.tail=null};ky.prototype={add:function(t){var e={item:t,next:null},r=this.tail;r?r.next=e:this.head=e,this.tail=e},get:function(){var t=this.head;if(t)return null===(this.head=t.next)&&(this.tail=null),t.item}};var Iy,Ty,My,Ly,Uy,Ny=ky,Cy=/ipad|iphone|ipod/i.test(_)&&"undefined"!=typeof Pebble,_y=/web0s(?!.*chrome)/i.test(_),Fy=jy.set,By=i.MutationObserver||i.WebKitMutationObserver,Dy=i.document,zy=i.process,Wy=i.Promise,qy=Ip("queueMicrotask");if(!qy){var Hy=new Ny,$y=function(){var t,e;for(hy&&(t=zy.domain)&&t.exit();e=Hy.get();)try{e()}catch(t){throw Hy.head&&Iy(),t}t&&t.enter()};py||hy||_y||!By||!Dy?!Cy&&Wy&&Wy.resolve?((Ly=Wy.resolve(void 0)).constructor=Wy,Uy=ar(Ly.then,Ly),Iy=function(){Uy($y)}):hy?Iy=function(){zy.nextTick($y)}:(Fy=ar(Fy,i),Iy=function(){Fy($y)}):(Ty=!0,My=Dy.createTextNode(""),new By($y).observe(My,{characterData:!0}),Iy=function(){My.data=Ty=!Ty}),qy=function(t){Hy.head||Iy(),Hy.add(t)}}var Ky,Gy,Vy,Yy=qy,Xy=function(t){try{return{error:!1,value:t()}}catch(t){return{error:!0,value:t}}},Jy=i.Promise,Qy=dt("species"),Zy=!1,tm=T(i.PromiseRejectionEvent),em=Ue("Promise",function(){var t=Kt(Jy),e=t!==String(Jy);if(!e&&66===W)return!0;if(!W||W<51||!/native code/.test(t)){var r=new Jy(function(t){t(1)}),n=function(t){t(function(){},function(){})};if((r.constructor={})[Qy]=n,!(Zy=r.then(function(){})instanceof n))return!0}return!(e||"BROWSER"!==ly&&"DENO"!==ly||tm)}),rm={CONSTRUCTOR:em,REJECTION_EVENT:tm,SUBCLASSING:Zy},nm=TypeError,om=function(t){var e,r;this.promise=new t(function(t,n){if(void 0!==e||void 0!==r)throw new nm("Bad Promise constructor");e=t,r=n}),this.resolve=J(e),this.reject=J(r)},im={f:function(t){return new om(t)}},am=jy.set,um="Promise",sm=rm.CONSTRUCTOR,cm=rm.REJECTION_EVENT,fm=rm.SUBCLASSING,lm=ne.getterFor(um),hm=ne.set,pm=Jy&&Jy.prototype,vm=Jy,dm=pm,gm=i.TypeError,ym=i.document,mm=i.process,bm=im.f,wm=bm,Sm=!!(ym&&ym.createEvent&&i.dispatchEvent),Em="unhandledrejection",Om=function(t){var e;return!(!M(t)||!T(e=t.then))&&e},xm=function(t,e){var r,n,o,i=e.value,a=1===e.state,u=a?t.ok:t.fail,s=t.resolve,c=t.reject,l=t.domain;try{u?(a||(2===e.rejection&&km(e),e.rejection=1),!0===u?r=i:(l&&l.enter(),r=u(i),l&&(l.exit(),o=!0)),r===t.promise?c(new gm("Promise-chain cycle")):(n=Om(r))?f(n,r,s,c):s(r)):c(i)}catch(t){l&&!o&&l.exit(),c(t)}},Rm=function(t,e){t.notified||(t.notified=!0,Yy(function(){for(var r,n=t.reactions;r=n.get();)xm(r,t);t.notified=!1,e&&!t.rejection&&Am(t)}))},Pm=function(t,e,r){var n,o;Sm?((n=ym.createEvent("Event")).promise=e,n.reason=r,n.initEvent(t,!1,!0),i.dispatchEvent(n)):n={promise:e,reason:r},!cm&&(o=i["on"+t])?o(n):t===Em&&function(t,e){try{1===arguments.length?console.error(t):console.error(t,e)}catch(t){}}("Unhandled promise rejection",r)},Am=function(t){f(am,i,function(){var e,r=t.facade,n=t.value;if(jm(t)&&(e=Xy(function(){hy?mm.emit("unhandledRejection",n,r):Pm(Em,r,n)}),t.rejection=hy||jm(t)?2:1,e.error))throw e.value})},jm=function(t){return 1!==t.rejection&&!t.parent},km=function(t){f(am,i,function(){var e=t.facade;hy?mm.emit("rejectionHandled",e):Pm("rejectionhandled",e,t.value)})},Im=function(t,e,r){return function(n){t(e,n,r)}},Tm=function(t,e,r){t.done||(t.done=!0,r&&(t=r),t.value=e,t.state=2,Rm(t,!0))},Mm=function(t,e,r){if(!t.done){t.done=!0,r&&(t=r);try{if(t.facade===e)throw new gm("Promise can't be resolved itself");var n=Om(e);n?Yy(function(){var r={done:!1};try{f(n,e,Im(Mm,r,t),Im(Tm,r,t))}catch(e){Tm(r,e,t)}}):(t.value=e,t.state=1,Rm(t,!1))}catch(e){Tm({done:!1},e,t)}}};if(sm&&(vm=function(t){ko(this,dm),J(t),f(Ky,this);var e=lm(this);try{t(Im(Mm,e),Im(Tm,e))}catch(t){Tm(e,t)}},(Ky=function(t){hm(this,{type:um,done:!1,notified:!1,parent:!1,reactions:new Ny,rejection:!1,state:0,value:null})}).prototype=ie(dm=vm.prototype,"then",function(t,e){var r=lm(this),n=bm(Cc(this,vm));return r.parent=!0,n.ok=!T(t)||t,n.fail=T(e)&&e,n.domain=hy?mm.domain:void 0,0===r.state?r.reactions.add(n):Yy(function(){xm(n,r)}),n.promise}),Gy=function(){var t=new Ky,e=lm(t);this.promise=t,this.resolve=Im(Mm,e),this.reject=Im(Tm,e)},im.f=bm=function(t){return t===vm||void 0===t?new Gy(t):wm(t)},T(Jy)&&pm!==Object.prototype)){Vy=pm.then,fm||ie(pm,"then",function(t,e){var r=this;return new vm(function(t,e){f(Vy,r,t,e)}).then(t,e)},{unsafe:!0});try{delete pm.constructor}catch(t){}dn&&dn(pm,dm)}Ce({global:!0,constructor:!0,wrap:!0,forced:sm},{Promise:vm}),an(vm,um,!1),Uo(um);var Lm=rm.CONSTRUCTOR||!Gn(function(t){Jy.all(t).then(void 0,function(){})});Ce({target:"Promise",stat:!0,forced:Lm},{all:function(t){var e=this,r=im.f(e),n=r.resolve,o=r.reject,i=Xy(function(){var r=J(e.resolve),i=[],a=0,u=1;Ao(t,function(t){var s=a++,c=!1;u++,f(r,e,t).then(function(t){c||(c=!0,i[s]=t,--u||n(i))},o)}),--u||n(i)});return i.error&&o(i.value),r.promise}});var Um=Jy&&Jy.prototype;if(Ce({target:"Promise",proto:!0,forced:rm.CONSTRUCTOR,real:!0},{catch:function(t){return this.then(void 0,t)}}),T(Jy)){var Nm=L("Promise").prototype.catch;Um.catch!==Nm&&ie(Um,"catch",Nm,{unsafe:!0})}Ce({target:"Promise",stat:!0,forced:Lm},{race:function(t){var e=this,r=im.f(e),n=r.reject,o=Xy(function(){var o=J(e.resolve);Ao(t,function(t){f(o,e,t).then(r.resolve,n)})});return o.error&&n(o.value),r.promise}}),Ce({target:"Promise",stat:!0,forced:rm.CONSTRUCTOR},{reject:function(t){var e=im.f(this);return(0,e.reject)(t),e.promise}});var Cm=function(t,e){if(kt(t),M(e)&&e.constructor===t)return e;var r=im.f(t);return(0,r.resolve)(e),r.promise};Ce({target:"Promise",stat:!0,forced:rm.CONSTRUCTOR},{resolve:function(t){return Cm(this,t)}}),Ce({target:"Promise",stat:!0,forced:Lm},{allSettled:function(t){var e=this,r=im.f(e),n=r.resolve,o=r.reject,i=Xy(function(){var r=J(e.resolve),o=[],i=0,a=1;Ao(t,function(t){var u=i++,s=!1;a++,f(r,e,t).then(function(t){s||(s=!0,o[u]={status:"fulfilled",value:t},--a||n(o))},function(t){s||(s=!0,o[u]={status:"rejected",reason:t},--a||n(o))})}),--a||n(o)});return i.error&&o(i.value),r.promise}});var _m="No one promise resolved";Ce({target:"Promise",stat:!0,forced:Lm},{any:function(t){var e=this,r=L("AggregateError"),n=im.f(e),o=n.resolve,i=n.reject,a=Xy(function(){var n=J(e.resolve),a=[],u=0,s=1,c=!1;Ao(t,function(t){var l=u++,h=!1;s++,f(n,e,t).then(function(t){h||c||(c=!0,o(t))},function(t){h||c||(h=!0,a[l]=t,--s||i(new r(a,_m)))})}),--s||i(new r(a,_m))});return a.error&&i(a.value),n.promise}}),Ce({target:"Promise",stat:!0},{withResolvers:function(){var t=im.f(this);return{promise:t.promise,resolve:t.resolve,reject:t.reject}}});var Fm=Jy&&Jy.prototype,Bm=!!Jy&&a(function(){Fm.finally.call({then:function(){}},function(){})});if(Ce({target:"Promise",proto:!0,real:!0,forced:Bm},{finally:function(t){var e=Cc(this,L("Promise")),r=T(t);return this.then(r?function(r){return Cm(e,t()).then(function(){return r})}:t,r?function(r){return Cm(e,t()).then(function(){throw r})}:t)}}),T(Jy)){var Dm=L("Promise").prototype.finally;Fm.finally!==Dm&&ie(Fm,"finally",Dm,{unsafe:!0})}var zm=i.Promise,Wm=!1,qm=!zm||!zm.try||Xy(function(){zm.try(function(t){Wm=8===t},8)}).error||!Wm;Ce({target:"Promise",stat:!0,forced:qm},{try:function(t){var e=arguments.length>1?vo(arguments,1):[],r=im.f(this),n=Xy(function(){return Ra(J(t),void 0,e)});return(n.error?r.reject:r.resolve)(n.value),r.promise}}),Ze("Promise","finally");var Hm="URLSearchParams"in self,$m="Symbol"in self&&"iterator"in Symbol,Km="FileReader"in self&&"Blob"in self&&function(){try{return new Blob,!0}catch(t){return!1}}(),Gm="FormData"in self,Vm="ArrayBuffer"in self;if(Vm)var Ym=["[object Int8Array]","[object Uint8Array]","[object Uint8ClampedArray]","[object Int16Array]","[object Uint16Array]","[object Int32Array]","[object Uint32Array]","[object Float32Array]","[object Float64Array]"],Xm=ArrayBuffer.isView||function(t){return t&&Ym.indexOf(Object.prototype.toString.call(t))>-1};function Jm(t){if("string"!=typeof t&&(t=String(t)),/[^a-z0-9\-#$%&'*+.^_`|~]/i.test(t))throw new TypeError("Invalid character in header field name");return t.toLowerCase()}function Qm(t){return"string"!=typeof t&&(t=String(t)),t}function Zm(t){var e={next:function(){var e=t.shift();return{done:void 0===e,value:e}}};return $m&&(e[Symbol.iterator]=function(){return e}),e}function tb(t){this.map={},t instanceof tb?t.forEach(function(t,e){this.append(e,t)},this):Array.isArray(t)?t.forEach(function(t){this.append(t[0],t[1])},this):t&&Object.getOwnPropertyNames(t).forEach(function(e){this.append(e,t[e])},this)}function eb(t){if(t.bodyUsed)return Promise.reject(new TypeError("Already read"));t.bodyUsed=!0}function rb(t){return new Promise(function(e,r){t.onload=function(){e(t.result)},t.onerror=function(){r(t.error)}})}function nb(t){var e=new FileReader,r=rb(e);return e.readAsArrayBuffer(t),r}function ob(t){if(t.slice)return t.slice(0);var e=new Uint8Array(t.byteLength);return e.set(new Uint8Array(t)),e.buffer}function ib(){return this.bodyUsed=!1,this._initBody=function(t){var e;this._bodyInit=t,t?"string"==typeof t?this._bodyText=t:Km&&Blob.prototype.isPrototypeOf(t)?this._bodyBlob=t:Gm&&FormData.prototype.isPrototypeOf(t)?this._bodyFormData=t:Hm&&URLSearchParams.prototype.isPrototypeOf(t)?this._bodyText=t.toString():Vm&&Km&&(e=t)&&DataView.prototype.isPrototypeOf(e)?(this._bodyArrayBuffer=ob(t.buffer),this._bodyInit=new Blob([this._bodyArrayBuffer])):Vm&&(ArrayBuffer.prototype.isPrototypeOf(t)||Xm(t))?this._bodyArrayBuffer=ob(t):this._bodyText=t=Object.prototype.toString.call(t):this._bodyText="",this.headers.get("content-type")||("string"==typeof t?this.headers.set("content-type","text/plain;charset=UTF-8"):this._bodyBlob&&this._bodyBlob.type?this.headers.set("content-type",this._bodyBlob.type):Hm&&URLSearchParams.prototype.isPrototypeOf(t)&&this.headers.set("content-type","application/x-www-form-urlencoded;charset=UTF-8"))},Km&&(this.blob=function(){var t=eb(this);if(t)return t;if(this._bodyBlob)return Promise.resolve(this._bodyBlob);if(this._bodyArrayBuffer)return Promise.resolve(new Blob([this._bodyArrayBuffer]));if(this._bodyFormData)throw new Error("could not read FormData body as blob");return Promise.resolve(new Blob([this._bodyText]))},this.arrayBuffer=function(){return this._bodyArrayBuffer?eb(this)||Promise.resolve(this._bodyArrayBuffer):this.blob().then(nb)}),this.text=function(){var t=eb(this);if(t)return t;if(this._bodyBlob)return function(t){var e=new FileReader,r=rb(e);return e.readAsText(t),r}(this._bodyBlob);if(this._bodyArrayBuffer)return Promise.resolve(function(t){for(var e=new Uint8Array(t),r=new Array(e.length),n=0;n<e.length;n++)r[n]=String.fromCharCode(e[n]);return r.join("")}(this._bodyArrayBuffer));if(this._bodyFormData)throw new Error("could not read FormData body as text");return Promise.resolve(this._bodyText)},Gm&&(this.formData=function(){return this.text().then(sb)}),this.json=function(){return this.text().then(JSON.parse)},this}tb.prototype.append=function(t,e){t=Jm(t),e=Qm(e);var r=this.map[t];this.map[t]=r?r+", "+e:e},tb.prototype.delete=function(t){delete this.map[Jm(t)]},tb.prototype.get=function(t){return t=Jm(t),this.has(t)?this.map[t]:null},tb.prototype.has=function(t){return this.map.hasOwnProperty(Jm(t))},tb.prototype.set=function(t,e){this.map[Jm(t)]=Qm(e)},tb.prototype.forEach=function(t,e){for(var r in this.map)this.map.hasOwnProperty(r)&&t.call(e,this.map[r],r,this)},tb.prototype.keys=function(){var t=[];return this.forEach(function(e,r){t.push(r)}),Zm(t)},tb.prototype.values=function(){var t=[];return this.forEach(function(e){t.push(e)}),Zm(t)},tb.prototype.entries=function(){var t=[];return this.forEach(function(e,r){t.push([r,e])}),Zm(t)},$m&&(tb.prototype[Symbol.iterator]=tb.prototype.entries);var ab=["DELETE","GET","HEAD","OPTIONS","POST","PUT"];function ub(t,e){var r=(e=e||{}).body;if(t instanceof ub){if(t.bodyUsed)throw new TypeError("Already read");this.url=t.url,this.credentials=t.credentials,e.headers||(this.headers=new tb(t.headers)),this.method=t.method,this.mode=t.mode,this.signal=t.signal,r||null==t._bodyInit||(r=t._bodyInit,t.bodyUsed=!0)}else this.url=String(t);if(this.credentials=e.credentials||this.credentials||"same-origin",!e.headers&&this.headers||(this.headers=new tb(e.headers)),this.method=function(t){var e=t.toUpperCase();return ab.indexOf(e)>-1?e:t}(e.method||this.method||"GET"),this.mode=e.mode||this.mode||null,this.signal=e.signal||this.signal,this.referrer=null,("GET"===this.method||"HEAD"===this.method)&&r)throw new TypeError("Body not allowed for GET or HEAD requests");this._initBody(r)}function sb(t){var e=new FormData;return t.trim().split("&").forEach(function(t){if(t){var r=t.split("="),n=r.shift().replace(/\+/g," "),o=r.join("=").replace(/\+/g," ");e.append(decodeURIComponent(n),decodeURIComponent(o))}}),e}function cb(t,e){e||(e={}),this.type="default",this.status=void 0===e.status?200:e.status,this.ok=this.status>=200&&this.status<300,this.statusText="statusText"in e?e.statusText:"OK",this.headers=new tb(e.headers),this.url=e.url||"",this._initBody(t)}ub.prototype.clone=function(){return new ub(this,{body:this._bodyInit})},ib.call(ub.prototype),ib.call(cb.prototype),cb.prototype.clone=function(){return new cb(this._bodyInit,{status:this.status,statusText:this.statusText,headers:new tb(this.headers),url:this.url})},cb.error=function(){var t=new cb(null,{status:0,statusText:""});return t.type="error",t};var fb=[301,302,303,307,308];cb.redirect=function(t,e){if(-1===fb.indexOf(e))throw new RangeError("Invalid status code");return new cb(null,{status:e,headers:{location:t}})};var lb=self.DOMException;try{new lb}catch(t){(lb=function(t,e){this.message=t,this.name=e;var r=Error(t);this.stack=r.stack}).prototype=Object.create(Error.prototype),lb.prototype.constructor=lb}function hb(t,e){return new Promise(function(r,n){var o=new ub(t,e);if(o.signal&&o.signal.aborted)return n(new lb("Aborted","AbortError"));var i=new XMLHttpRequest;function a(){i.abort()}i.onload=function(){var t,e,n={status:i.status,statusText:i.statusText,headers:(t=i.getAllResponseHeaders()||"",e=new tb,t.replace(/\r?\n[\t ]+/g," ").split(/\r?\n/).forEach(function(t){var r=t.split(":"),n=r.shift().trim();if(n){var o=r.join(":").trim();e.append(n,o)}}),e)};n.url="responseURL"in i?i.responseURL:n.headers.get("X-Request-URL"),r(new cb("response"in i?i.response:i.responseText,n))},i.onerror=function(){n(new TypeError("Network request failed"))},i.ontimeout=function(){n(new TypeError("Network request failed"))},i.onabort=function(){n(new lb("Aborted","AbortError"))},i.open(o.method,o.url,!0),"include"===o.credentials?i.withCredentials=!0:"omit"===o.credentials&&(i.withCredentials=!1),"responseType"in i&&Km&&(i.responseType="blob"),o.headers.forEach(function(t,e){i.setRequestHeader(e,t)}),o.signal&&(o.signal.addEventListener("abort",a),i.onreadystatechange=function(){4===i.readyState&&o.signal.removeEventListener("abort",a)}),i.send(void 0===o._bodyInit?null:o._bodyInit)})}hb.polyfill=!0,self.fetch||(self.fetch=hb,self.Headers=tb,self.Request=ub,self.Response=cb);var pb=Object.getOwnPropertySymbols,vb=Object.prototype.hasOwnProperty,db=Object.prototype.propertyIsEnumerable,gb=function(){try{if(!Object.assign)return!1;var t=new String("abc");if(t[5]="de","5"===Object.getOwnPropertyNames(t)[0])return!1;for(var e={},r=0;r<10;r++)e["_"+String.fromCharCode(r)]=r;if("0123456789"!==Object.getOwnPropertyNames(e).map(function(t){return e[t]}).join(""))return!1;var n={};return"abcdefghijklmnopqrst".split("").forEach(function(t){n[t]=t}),"abcdefghijklmnopqrst"===Object.keys(Object.assign({},n)).join("")}catch(t){return!1}}()?Object.assign:function(t,e){for(var r,n,o=function(t){if(null==t)throw new TypeError("Object.assign cannot be called with null or undefined");return Object(t)}(t),i=1;i<arguments.length;i++){for(var a in r=Object(arguments[i]))vb.call(r,a)&&(o[a]=r[a]);if(pb){n=pb(r);for(var u=0;u<n.length;u++)db.call(r,n[u])&&(o[n[u]]=r[n[u]])}}return o};Object.assign=gb}();

```

## [149] ui/next-runtime/static/development/_buildManifest.js

```js
// FILE: ui/next-runtime/static/development/_buildManifest.js
// FULL: c:\Projetos\teste-banco-c4\ui\next-runtime\static\development\_buildManifest.js
// SIZE: 238 bytes
// MTIME: 2026-04-09T16:46:44.304422
// NOTE: Concatenated snapshot for review
self.__BUILD_MANIFEST = (function(a){return {__rewrites:{afterFiles:[],beforeFiles:[],fallback:[]},__routerFilterStatic:a,__routerFilterDynamic:a,sortedPages:["\u002F_app"]}}(void 0));self.__BUILD_MANIFEST_CB && self.__BUILD_MANIFEST_CB()
```

## [150] ui/next-runtime/static/development/_ssgManifest.js

```js
// FILE: ui/next-runtime/static/development/_ssgManifest.js
// FULL: c:\Projetos\teste-banco-c4\ui\next-runtime\static\development\_ssgManifest.js
// SIZE: 76 bytes
// MTIME: 2026-04-09T16:46:44.277281
// NOTE: Concatenated snapshot for review
self.__SSG_MANIFEST=new Set;self.__SSG_MANIFEST_CB&&self.__SSG_MANIFEST_CB()
```

## [151] ui/next-runtime/types/cache-life.d.ts

````ts
// FILE: ui/next-runtime/types/cache-life.d.ts
// FULL: c:\Projetos\teste-banco-c4\ui\next-runtime\types\cache-life.d.ts
// SIZE: 5863 bytes
// MTIME: 2026-04-09T16:46:44.743296
// NOTE: Concatenated snapshot for review
// Type definitions for Next.js cacheLife configs

declare module 'next/cache' {
  export { unstable_cache } from 'next/dist/server/web/spec-extension/unstable-cache'
  export {
    revalidateTag,
    revalidatePath,
    unstable_expireTag,
    unstable_expirePath,
  } from 'next/dist/server/web/spec-extension/revalidate'
  export { unstable_noStore } from 'next/dist/server/web/spec-extension/unstable-no-store'

  
    /**
     * Cache this `"use cache"` for a timespan defined by the `"default"` profile.
     * ```
     *   stale:      300 seconds (5 minutes)
     *   revalidate: 900 seconds (15 minutes)
     *   expire:     never
     * ```
     * 
     * This cache may be stale on clients for 5 minutes before checking with the server.
     * If the server receives a new request after 15 minutes, start revalidating new values in the background.
     * It lives for the maximum age of the server cache. If this entry has no traffic for a while, it may serve an old value the next request.
     */
    export function unstable_cacheLife(profile: "default"): void
    
    /**
     * Cache this `"use cache"` for a timespan defined by the `"seconds"` profile.
     * ```
     *   stale:      30 seconds
     *   revalidate: 1 seconds
     *   expire:     60 seconds (1 minute)
     * ```
     * 
     * This cache may be stale on clients for 30 seconds before checking with the server.
     * If the server receives a new request after 1 seconds, start revalidating new values in the background.
     * If this entry has no traffic for 1 minute it will expire. The next request will recompute it.
     */
    export function unstable_cacheLife(profile: "seconds"): void
    
    /**
     * Cache this `"use cache"` for a timespan defined by the `"minutes"` profile.
     * ```
     *   stale:      300 seconds (5 minutes)
     *   revalidate: 60 seconds (1 minute)
     *   expire:     3600 seconds (1 hour)
     * ```
     * 
     * This cache may be stale on clients for 5 minutes before checking with the server.
     * If the server receives a new request after 1 minute, start revalidating new values in the background.
     * If this entry has no traffic for 1 hour it will expire. The next request will recompute it.
     */
    export function unstable_cacheLife(profile: "minutes"): void
    
    /**
     * Cache this `"use cache"` for a timespan defined by the `"hours"` profile.
     * ```
     *   stale:      300 seconds (5 minutes)
     *   revalidate: 3600 seconds (1 hour)
     *   expire:     86400 seconds (1 day)
     * ```
     * 
     * This cache may be stale on clients for 5 minutes before checking with the server.
     * If the server receives a new request after 1 hour, start revalidating new values in the background.
     * If this entry has no traffic for 1 day it will expire. The next request will recompute it.
     */
    export function unstable_cacheLife(profile: "hours"): void
    
    /**
     * Cache this `"use cache"` for a timespan defined by the `"days"` profile.
     * ```
     *   stale:      300 seconds (5 minutes)
     *   revalidate: 86400 seconds (1 day)
     *   expire:     604800 seconds (1 week)
     * ```
     * 
     * This cache may be stale on clients for 5 minutes before checking with the server.
     * If the server receives a new request after 1 day, start revalidating new values in the background.
     * If this entry has no traffic for 1 week it will expire. The next request will recompute it.
     */
    export function unstable_cacheLife(profile: "days"): void
    
    /**
     * Cache this `"use cache"` for a timespan defined by the `"weeks"` profile.
     * ```
     *   stale:      300 seconds (5 minutes)
     *   revalidate: 604800 seconds (1 week)
     *   expire:     2592000 seconds (30 days)
     * ```
     * 
     * This cache may be stale on clients for 5 minutes before checking with the server.
     * If the server receives a new request after 1 week, start revalidating new values in the background.
     * If this entry has no traffic for 30 days it will expire. The next request will recompute it.
     */
    export function unstable_cacheLife(profile: "weeks"): void
    
    /**
     * Cache this `"use cache"` for a timespan defined by the `"max"` profile.
     * ```
     *   stale:      300 seconds (5 minutes)
     *   revalidate: 2592000 seconds (30 days)
     *   expire:     never
     * ```
     * 
     * This cache may be stale on clients for 5 minutes before checking with the server.
     * If the server receives a new request after 30 days, start revalidating new values in the background.
     * It lives for the maximum age of the server cache. If this entry has no traffic for a while, it may serve an old value the next request.
     */
    export function unstable_cacheLife(profile: "max"): void
    
    /**
     * Cache this `"use cache"` using a custom timespan.
     * ```
     *   stale: ... // seconds
     *   revalidate: ... // seconds
     *   expire: ... // seconds
     * ```
     *
     * This is similar to Cache-Control: max-age=`stale`,s-max-age=`revalidate`,stale-while-revalidate=`expire-revalidate`
     *
     * If a value is left out, the lowest of other cacheLife() calls or the default, is used instead.
     */
    export function unstable_cacheLife(profile: {
      /**
       * This cache may be stale on clients for ... seconds before checking with the server.
       */
      stale?: number,
      /**
       * If the server receives a new request after ... seconds, start revalidating new values in the background.
       */
      revalidate?: number,
      /**
       * If this entry has no traffic for ... seconds it will expire. The next request will recompute it.
       */
      expire?: number
    }): void
  

  export { cacheTag as unstable_cacheTag } from 'next/dist/server/use-cache/cache-tag'
}

````

## [152] ui/next-runtime/types/routes.d.ts

````ts
// FILE: ui/next-runtime/types/routes.d.ts
// FULL: c:\Projetos\teste-banco-c4\ui\next-runtime\types\routes.d.ts
// SIZE: 1378 bytes
// MTIME: 2026-04-09T16:46:45.115424
// NOTE: Concatenated snapshot for review
// This file is generated automatically by Next.js
// Do not edit this file manually

type AppRoutes = never
type PageRoutes = never
type LayoutRoutes = never
type RedirectRoutes = never
type RewriteRoutes = never
type Routes = AppRoutes | PageRoutes | LayoutRoutes | RedirectRoutes | RewriteRoutes


interface ParamMap {
}


export type ParamsOf<Route extends Routes> = ParamMap[Route]

interface LayoutSlotMap {
}


export type { AppRoutes, PageRoutes, LayoutRoutes, RedirectRoutes, RewriteRoutes, ParamMap }

declare global {
  /**
   * Props for Next.js App Router page components
   * @example
   * ```tsx
   * export default function Page(props: PageProps<'/blog/[slug]'>) {
   *   const { slug } = await props.params
   *   return <div>Blog post: {slug}</div>
   * }
   * ```
   */
  interface PageProps<AppRoute extends AppRoutes> {
    params: Promise<ParamMap[AppRoute]>
    searchParams: Promise<Record<string, string | string[] | undefined>>
  }

  /**
   * Props for Next.js App Router layout components
   * @example
   * ```tsx
   * export default function Layout(props: LayoutProps<'/dashboard'>) {
   *   return <div>{props.children}</div>
   * }
   * ```
   */
  type LayoutProps<LayoutRoute extends LayoutRoutes> = {
    params: Promise<ParamMap[LayoutRoute]>
    children: React.ReactNode
  } & {
    [K in LayoutSlotMap[LayoutRoute]]: React.ReactNode
  }
}

````

## [153] ui/next.config.ts

```ts
// FILE: ui/next.config.ts
// FULL: c:\Projetos\teste-banco-c4\ui\next.config.ts
// SIZE: 213 bytes
// MTIME: 2026-04-09T16:46:26.325109
// NOTE: Concatenated snapshot for review
import path from "node:path";

import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  distDir: "next-runtime",
  outputFileTracingRoot: path.resolve(__dirname),
};

export default nextConfig;

```

## [154] ui/package-lock.json

```json
// FILE: ui/package-lock.json
// FULL: c:\Projetos\teste-banco-c4\ui\package-lock.json
// SIZE: 109305 bytes
// MTIME: 2026-04-09T13:52:35.775064
// NOTE: Concatenated snapshot for review
{
  "name": "teste-banco-c4-ui",
  "version": "0.1.0",
  "lockfileVersion": 3,
  "requires": true,
  "packages": {
    "": {
      "name": "teste-banco-c4-ui",
      "version": "0.1.0",
      "dependencies": {
        "next": "^15.3.2",
        "react": "^19.1.0",
        "react-dom": "^19.1.0"
      },
      "devDependencies": {
        "@testing-library/jest-dom": "^6.6.3",
        "@testing-library/react": "^16.3.0",
        "@types/node": "^22.15.29",
        "@types/react": "^19.1.6",
        "@types/react-dom": "^19.1.5",
        "jsdom": "^26.1.0",
        "typescript": "^5.8.3",
        "vitest": "^3.1.4"
      }
    },
    "node_modules/@adobe/css-tools": {
      "version": "4.4.4",
      "resolved": "https://registry.npmjs.org/@adobe/css-tools/-/css-tools-4.4.4.tgz",
      "integrity": "sha512-Elp+iwUx5rN5+Y8xLt5/GRoG20WGoDCQ/1Fb+1LiGtvwbDavuSk0jhD/eZdckHAuzcDzccnkv+rEjyWfRx18gg==",
      "dev": true,
      "license": "MIT"
    },
    "node_modules/@asamuzakjp/css-color": {
      "version": "3.2.0",
      "resolved": "https://registry.npmjs.org/@asamuzakjp/css-color/-/css-color-3.2.0.tgz",
      "integrity": "sha512-K1A6z8tS3XsmCMM86xoWdn7Fkdn9m6RSVtocUrJYIwZnFVkng/PvkEoWtOWmP+Scc6saYWHWZYbndEEXxl24jw==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@csstools/css-calc": "^2.1.3",
        "@csstools/css-color-parser": "^3.0.9",
        "@csstools/css-parser-algorithms": "^3.0.4",
        "@csstools/css-tokenizer": "^3.0.3",
        "lru-cache": "^10.4.3"
      }
    },
    "node_modules/@babel/code-frame": {
      "version": "7.29.0",
      "resolved": "https://registry.npmjs.org/@babel/code-frame/-/code-frame-7.29.0.tgz",
      "integrity": "sha512-9NhCeYjq9+3uxgdtp20LSiJXJvN0FeCtNGpJxuMFZ1Kv3cWUNb6DOhJwUvcVCzKGR66cw4njwM6hrJLqgOwbcw==",
      "dev": true,
      "license": "MIT",
      "peer": true,
      "dependencies": {
        "@babel/helper-validator-identifier": "^7.28.5",
        "js-tokens": "^4.0.0",
        "picocolors": "^1.1.1"
      },
      "engines": {
        "node": ">=6.9.0"
      }
    },
    "node_modules/@babel/helper-validator-identifier": {
      "version": "7.28.5",
      "resolved": "https://registry.npmjs.org/@babel/helper-validator-identifier/-/helper-validator-identifier-7.28.5.tgz",
      "integrity": "sha512-qSs4ifwzKJSV39ucNjsvc6WVHs6b7S03sOh2OcHF9UHfVPqWWALUsNUVzhSBiItjRZoLHx7nIarVjqKVusUZ1Q==",
      "dev": true,
      "license": "MIT",
      "peer": true,
      "engines": {
        "node": ">=6.9.0"
      }
    },
    "node_modules/@babel/runtime": {
      "version": "7.29.2",
      "resolved": "https://registry.npmjs.org/@babel/runtime/-/runtime-7.29.2.tgz",
      "integrity": "sha512-JiDShH45zKHWyGe4ZNVRrCjBz8Nh9TMmZG1kh4QTK8hCBTWBi8Da+i7s1fJw7/lYpM4ccepSNfqzZ/QvABBi5g==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=6.9.0"
      }
    },
    "node_modules/@csstools/color-helpers": {
      "version": "5.1.0",
      "resolved": "https://registry.npmjs.org/@csstools/color-helpers/-/color-helpers-5.1.0.tgz",
      "integrity": "sha512-S11EXWJyy0Mz5SYvRmY8nJYTFFd1LCNV+7cXyAgQtOOuzb4EsgfqDufL+9esx72/eLhsRdGZwaldu/h+E4t4BA==",
      "dev": true,
      "funding": [
        {
          "type": "github",
          "url": "https://github.com/sponsors/csstools"
        },
        {
          "type": "opencollective",
          "url": "https://opencollective.com/csstools"
        }
      ],
      "license": "MIT-0",
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@csstools/css-calc": {
      "version": "2.1.4",
      "resolved": "https://registry.npmjs.org/@csstools/css-calc/-/css-calc-2.1.4.tgz",
      "integrity": "sha512-3N8oaj+0juUw/1H3YwmDDJXCgTB1gKU6Hc/bB502u9zR0q2vd786XJH9QfrKIEgFlZmhZiq6epXl4rHqhzsIgQ==",
      "dev": true,
      "funding": [
        {
          "type": "github",
          "url": "https://github.com/sponsors/csstools"
        },
        {
          "type": "opencollective",
          "url": "https://opencollective.com/csstools"
        }
      ],
      "license": "MIT",
      "engines": {
        "node": ">=18"
      },
      "peerDependencies": {
        "@csstools/css-parser-algorithms": "^3.0.5",
        "@csstools/css-tokenizer": "^3.0.4"
      }
    },
    "node_modules/@csstools/css-color-parser": {
      "version": "3.1.0",
      "resolved": "https://registry.npmjs.org/@csstools/css-color-parser/-/css-color-parser-3.1.0.tgz",
      "integrity": "sha512-nbtKwh3a6xNVIp/VRuXV64yTKnb1IjTAEEh3irzS+HkKjAOYLTGNb9pmVNntZ8iVBHcWDA2Dof0QtPgFI1BaTA==",
      "dev": true,
      "funding": [
        {
          "type": "github",
          "url": "https://github.com/sponsors/csstools"
        },
        {
          "type": "opencollective",
          "url": "https://opencollective.com/csstools"
        }
      ],
      "license": "MIT",
      "dependencies": {
        "@csstools/color-helpers": "^5.1.0",
        "@csstools/css-calc": "^2.1.4"
      },
      "engines": {
        "node": ">=18"
      },
      "peerDependencies": {
        "@csstools/css-parser-algorithms": "^3.0.5",
        "@csstools/css-tokenizer": "^3.0.4"
      }
    },
    "node_modules/@csstools/css-parser-algorithms": {
      "version": "3.0.5",
      "resolved": "https://registry.npmjs.org/@csstools/css-parser-algorithms/-/css-parser-algorithms-3.0.5.tgz",
      "integrity": "sha512-DaDeUkXZKjdGhgYaHNJTV9pV7Y9B3b644jCLs9Upc3VeNGg6LWARAT6O+Q+/COo+2gg/bM5rhpMAtf70WqfBdQ==",
      "dev": true,
      "funding": [
        {
          "type": "github",
          "url": "https://github.com/sponsors/csstools"
        },
        {
          "type": "opencollective",
          "url": "https://opencollective.com/csstools"
        }
      ],
      "license": "MIT",
      "engines": {
        "node": ">=18"
      },
      "peerDependencies": {
        "@csstools/css-tokenizer": "^3.0.4"
      }
    },
    "node_modules/@csstools/css-tokenizer": {
      "version": "3.0.4",
      "resolved": "https://registry.npmjs.org/@csstools/css-tokenizer/-/css-tokenizer-3.0.4.tgz",
      "integrity": "sha512-Vd/9EVDiu6PPJt9yAh6roZP6El1xHrdvIVGjyBsHR0RYwNHgL7FJPyIIW4fANJNG6FtyZfvlRPpFI4ZM/lubvw==",
      "dev": true,
      "funding": [
        {
          "type": "github",
          "url": "https://github.com/sponsors/csstools"
        },
        {
          "type": "opencollective",
          "url": "https://opencollective.com/csstools"
        }
      ],
      "license": "MIT",
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@emnapi/runtime": {
      "version": "1.9.2",
      "resolved": "https://registry.npmjs.org/@emnapi/runtime/-/runtime-1.9.2.tgz",
      "integrity": "sha512-3U4+MIWHImeyu1wnmVygh5WlgfYDtyf0k8AbLhMFxOipihf6nrWC4syIm/SwEeec0mNSafiiNnMJwbza/Is6Lw==",
      "license": "MIT",
      "optional": true,
      "dependencies": {
        "tslib": "^2.4.0"
      }
    },
    "node_modules/@esbuild/aix-ppc64": {
      "version": "0.25.12",
      "resolved": "https://registry.npmjs.org/@esbuild/aix-ppc64/-/aix-ppc64-0.25.12.tgz",
      "integrity": "sha512-Hhmwd6CInZ3dwpuGTF8fJG6yoWmsToE+vYgD4nytZVxcu1ulHpUQRAB1UJ8+N1Am3Mz4+xOByoQoSZf4D+CpkA==",
      "cpu": [
        "ppc64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "aix"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/android-arm": {
      "version": "0.25.12",
      "resolved": "https://registry.npmjs.org/@esbuild/android-arm/-/android-arm-0.25.12.tgz",
      "integrity": "sha512-VJ+sKvNA/GE7Ccacc9Cha7bpS8nyzVv0jdVgwNDaR4gDMC/2TTRc33Ip8qrNYUcpkOHUT5OZ0bUcNNVZQ9RLlg==",
      "cpu": [
        "arm"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "android"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/android-arm64": {
      "version": "0.25.12",
      "resolved": "https://registry.npmjs.org/@esbuild/android-arm64/-/android-arm64-0.25.12.tgz",
      "integrity": "sha512-6AAmLG7zwD1Z159jCKPvAxZd4y/VTO0VkprYy+3N2FtJ8+BQWFXU+OxARIwA46c5tdD9SsKGZ/1ocqBS/gAKHg==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "android"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/android-x64": {
      "version": "0.25.12",
      "resolved": "https://registry.npmjs.org/@esbuild/android-x64/-/android-x64-0.25.12.tgz",
      "integrity": "sha512-5jbb+2hhDHx5phYR2By8GTWEzn6I9UqR11Kwf22iKbNpYrsmRB18aX/9ivc5cabcUiAT/wM+YIZ6SG9QO6a8kg==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "android"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/darwin-arm64": {
      "version": "0.25.12",
      "resolved": "https://registry.npmjs.org/@esbuild/darwin-arm64/-/darwin-arm64-0.25.12.tgz",
      "integrity": "sha512-N3zl+lxHCifgIlcMUP5016ESkeQjLj/959RxxNYIthIg+CQHInujFuXeWbWMgnTo4cp5XVHqFPmpyu9J65C1Yg==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "darwin"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/darwin-x64": {
      "version": "0.25.12",
      "resolved": "https://registry.npmjs.org/@esbuild/darwin-x64/-/darwin-x64-0.25.12.tgz",
      "integrity": "sha512-HQ9ka4Kx21qHXwtlTUVbKJOAnmG1ipXhdWTmNXiPzPfWKpXqASVcWdnf2bnL73wgjNrFXAa3yYvBSd9pzfEIpA==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "darwin"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/freebsd-arm64": {
      "version": "0.25.12",
      "resolved": "https://registry.npmjs.org/@esbuild/freebsd-arm64/-/freebsd-arm64-0.25.12.tgz",
      "integrity": "sha512-gA0Bx759+7Jve03K1S0vkOu5Lg/85dou3EseOGUes8flVOGxbhDDh/iZaoek11Y8mtyKPGF3vP8XhnkDEAmzeg==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "freebsd"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/freebsd-x64": {
      "version": "0.25.12",
      "resolved": "https://registry.npmjs.org/@esbuild/freebsd-x64/-/freebsd-x64-0.25.12.tgz",
      "integrity": "sha512-TGbO26Yw2xsHzxtbVFGEXBFH0FRAP7gtcPE7P5yP7wGy7cXK2oO7RyOhL5NLiqTlBh47XhmIUXuGciXEqYFfBQ==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "freebsd"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/linux-arm": {
      "version": "0.25.12",
      "resolved": "https://registry.npmjs.org/@esbuild/linux-arm/-/linux-arm-0.25.12.tgz",
      "integrity": "sha512-lPDGyC1JPDou8kGcywY0YILzWlhhnRjdof3UlcoqYmS9El818LLfJJc3PXXgZHrHCAKs/Z2SeZtDJr5MrkxtOw==",
      "cpu": [
        "arm"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/linux-arm64": {
      "version": "0.25.12",
      "resolved": "https://registry.npmjs.org/@esbuild/linux-arm64/-/linux-arm64-0.25.12.tgz",
      "integrity": "sha512-8bwX7a8FghIgrupcxb4aUmYDLp8pX06rGh5HqDT7bB+8Rdells6mHvrFHHW2JAOPZUbnjUpKTLg6ECyzvas2AQ==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/linux-ia32": {
      "version": "0.25.12",
      "resolved": "https://registry.npmjs.org/@esbuild/linux-ia32/-/linux-ia32-0.25.12.tgz",
      "integrity": "sha512-0y9KrdVnbMM2/vG8KfU0byhUN+EFCny9+8g202gYqSSVMonbsCfLjUO+rCci7pM0WBEtz+oK/PIwHkzxkyharA==",
      "cpu": [
        "ia32"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/linux-loong64": {
      "version": "0.25.12",
      "resolved": "https://registry.npmjs.org/@esbuild/linux-loong64/-/linux-loong64-0.25.12.tgz",
      "integrity": "sha512-h///Lr5a9rib/v1GGqXVGzjL4TMvVTv+s1DPoxQdz7l/AYv6LDSxdIwzxkrPW438oUXiDtwM10o9PmwS/6Z0Ng==",
      "cpu": [
        "loong64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/linux-mips64el": {
      "version": "0.25.12",
      "resolved": "https://registry.npmjs.org/@esbuild/linux-mips64el/-/linux-mips64el-0.25.12.tgz",
      "integrity": "sha512-iyRrM1Pzy9GFMDLsXn1iHUm18nhKnNMWscjmp4+hpafcZjrr2WbT//d20xaGljXDBYHqRcl8HnxbX6uaA/eGVw==",
      "cpu": [
        "mips64el"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/linux-ppc64": {
      "version": "0.25.12",
      "resolved": "https://registry.npmjs.org/@esbuild/linux-ppc64/-/linux-ppc64-0.25.12.tgz",
      "integrity": "sha512-9meM/lRXxMi5PSUqEXRCtVjEZBGwB7P/D4yT8UG/mwIdze2aV4Vo6U5gD3+RsoHXKkHCfSxZKzmDssVlRj1QQA==",
      "cpu": [
        "ppc64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/linux-riscv64": {
      "version": "0.25.12",
      "resolved": "https://registry.npmjs.org/@esbuild/linux-riscv64/-/linux-riscv64-0.25.12.tgz",
      "integrity": "sha512-Zr7KR4hgKUpWAwb1f3o5ygT04MzqVrGEGXGLnj15YQDJErYu/BGg+wmFlIDOdJp0PmB0lLvxFIOXZgFRrdjR0w==",
      "cpu": [
        "riscv64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/linux-s390x": {
      "version": "0.25.12",
      "resolved": "https://registry.npmjs.org/@esbuild/linux-s390x/-/linux-s390x-0.25.12.tgz",
      "integrity": "sha512-MsKncOcgTNvdtiISc/jZs/Zf8d0cl/t3gYWX8J9ubBnVOwlk65UIEEvgBORTiljloIWnBzLs4qhzPkJcitIzIg==",
      "cpu": [
        "s390x"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/linux-x64": {
      "version": "0.25.12",
      "resolved": "https://registry.npmjs.org/@esbuild/linux-x64/-/linux-x64-0.25.12.tgz",
      "integrity": "sha512-uqZMTLr/zR/ed4jIGnwSLkaHmPjOjJvnm6TVVitAa08SLS9Z0VM8wIRx7gWbJB5/J54YuIMInDquWyYvQLZkgw==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/netbsd-arm64": {
      "version": "0.25.12",
      "resolved": "https://registry.npmjs.org/@esbuild/netbsd-arm64/-/netbsd-arm64-0.25.12.tgz",
      "integrity": "sha512-xXwcTq4GhRM7J9A8Gv5boanHhRa/Q9KLVmcyXHCTaM4wKfIpWkdXiMog/KsnxzJ0A1+nD+zoecuzqPmCRyBGjg==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "netbsd"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/netbsd-x64": {
      "version": "0.25.12",
      "resolved": "https://registry.npmjs.org/@esbuild/netbsd-x64/-/netbsd-x64-0.25.12.tgz",
      "integrity": "sha512-Ld5pTlzPy3YwGec4OuHh1aCVCRvOXdH8DgRjfDy/oumVovmuSzWfnSJg+VtakB9Cm0gxNO9BzWkj6mtO1FMXkQ==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "netbsd"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/openbsd-arm64": {
      "version": "0.25.12",
      "resolved": "https://registry.npmjs.org/@esbuild/openbsd-arm64/-/openbsd-arm64-0.25.12.tgz",
      "integrity": "sha512-fF96T6KsBo/pkQI950FARU9apGNTSlZGsv1jZBAlcLL1MLjLNIWPBkj5NlSz8aAzYKg+eNqknrUJ24QBybeR5A==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "openbsd"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/openbsd-x64": {
      "version": "0.25.12",
      "resolved": "https://registry.npmjs.org/@esbuild/openbsd-x64/-/openbsd-x64-0.25.12.tgz",
      "integrity": "sha512-MZyXUkZHjQxUvzK7rN8DJ3SRmrVrke8ZyRusHlP+kuwqTcfWLyqMOE3sScPPyeIXN/mDJIfGXvcMqCgYKekoQw==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "openbsd"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/openharmony-arm64": {
      "version": "0.25.12",
      "resolved": "https://registry.npmjs.org/@esbuild/openharmony-arm64/-/openharmony-arm64-0.25.12.tgz",
      "integrity": "sha512-rm0YWsqUSRrjncSXGA7Zv78Nbnw4XL6/dzr20cyrQf7ZmRcsovpcRBdhD43Nuk3y7XIoW2OxMVvwuRvk9XdASg==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "openharmony"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/sunos-x64": {
      "version": "0.25.12",
      "resolved": "https://registry.npmjs.org/@esbuild/sunos-x64/-/sunos-x64-0.25.12.tgz",
      "integrity": "sha512-3wGSCDyuTHQUzt0nV7bocDy72r2lI33QL3gkDNGkod22EsYl04sMf0qLb8luNKTOmgF/eDEDP5BFNwoBKH441w==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "sunos"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/win32-arm64": {
      "version": "0.25.12",
      "resolved": "https://registry.npmjs.org/@esbuild/win32-arm64/-/win32-arm64-0.25.12.tgz",
      "integrity": "sha512-rMmLrur64A7+DKlnSuwqUdRKyd3UE7oPJZmnljqEptesKM8wx9J8gx5u0+9Pq0fQQW8vqeKebwNXdfOyP+8Bsg==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "win32"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/win32-ia32": {
      "version": "0.25.12",
      "resolved": "https://registry.npmjs.org/@esbuild/win32-ia32/-/win32-ia32-0.25.12.tgz",
      "integrity": "sha512-HkqnmmBoCbCwxUKKNPBixiWDGCpQGVsrQfJoVGYLPT41XWF8lHuE5N6WhVia2n4o5QK5M4tYr21827fNhi4byQ==",
      "cpu": [
        "ia32"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "win32"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/win32-x64": {
      "version": "0.25.12",
      "resolved": "https://registry.npmjs.org/@esbuild/win32-x64/-/win32-x64-0.25.12.tgz",
      "integrity": "sha512-alJC0uCZpTFrSL0CCDjcgleBXPnCrEAhTBILpeAp7M/OFgoqtAetfBzX0xM00MUsVVPpVjlPuMbREqnZCXaTnA==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "win32"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@img/colour": {
      "version": "1.1.0",
      "resolved": "https://registry.npmjs.org/@img/colour/-/colour-1.1.0.tgz",
      "integrity": "sha512-Td76q7j57o/tLVdgS746cYARfSyxk8iEfRxewL9h4OMzYhbW4TAcppl0mT4eyqXddh6L/jwoM75mo7ixa/pCeQ==",
      "license": "MIT",
      "optional": true,
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@img/sharp-darwin-arm64": {
      "version": "0.34.5",
      "resolved": "https://registry.npmjs.org/@img/sharp-darwin-arm64/-/sharp-darwin-arm64-0.34.5.tgz",
      "integrity": "sha512-imtQ3WMJXbMY4fxb/Ndp6HBTNVtWCUI0WdobyheGf5+ad6xX8VIDO8u2xE4qc/fr08CKG/7dDseFtn6M6g/r3w==",
      "cpu": [
        "arm64"
      ],
      "license": "Apache-2.0",
      "optional": true,
      "os": [
        "darwin"
      ],
      "engines": {
        "node": "^18.17.0 || ^20.3.0 || >=21.0.0"
      },
      "funding": {
        "url": "https://opencollective.com/libvips"
      },
      "optionalDependencies": {
        "@img/sharp-libvips-darwin-arm64": "1.2.4"
      }
    },
    "node_modules/@img/sharp-darwin-x64": {
      "version": "0.34.5",
      "resolved": "https://registry.npmjs.org/@img/sharp-darwin-x64/-/sharp-darwin-x64-0.34.5.tgz",
      "integrity": "sha512-YNEFAF/4KQ/PeW0N+r+aVVsoIY0/qxxikF2SWdp+NRkmMB7y9LBZAVqQ4yhGCm/H3H270OSykqmQMKLBhBJDEw==",
      "cpu": [
        "x64"
      ],
      "license": "Apache-2.0",
      "optional": true,
      "os": [
        "darwin"
      ],
      "engines": {
        "node": "^18.17.0 || ^20.3.0 || >=21.0.0"
      },
      "funding": {
        "url": "https://opencollective.com/libvips"
      },
      "optionalDependencies": {
        "@img/sharp-libvips-darwin-x64": "1.2.4"
      }
    },
    "node_modules/@img/sharp-libvips-darwin-arm64": {
      "version": "1.2.4",
      "resolved": "https://registry.npmjs.org/@img/sharp-libvips-darwin-arm64/-/sharp-libvips-darwin-arm64-1.2.4.tgz",
      "integrity": "sha512-zqjjo7RatFfFoP0MkQ51jfuFZBnVE2pRiaydKJ1G/rHZvnsrHAOcQALIi9sA5co5xenQdTugCvtb1cuf78Vf4g==",
      "cpu": [
        "arm64"
      ],
      "license": "LGPL-3.0-or-later",
      "optional": true,
      "os": [
        "darwin"
      ],
      "funding": {
        "url": "https://opencollective.com/libvips"
      }
    },
    "node_modules/@img/sharp-libvips-darwin-x64": {
      "version": "1.2.4",
      "resolved": "https://registry.npmjs.org/@img/sharp-libvips-darwin-x64/-/sharp-libvips-darwin-x64-1.2.4.tgz",
      "integrity": "sha512-1IOd5xfVhlGwX+zXv2N93k0yMONvUlANylbJw1eTah8K/Jtpi15KC+WSiaX/nBmbm2HxRM1gZ0nSdjSsrZbGKg==",
      "cpu": [
        "x64"
      ],
      "license": "LGPL-3.0-or-later",
      "optional": true,
      "os": [
        "darwin"
      ],
      "funding": {
        "url": "https://opencollective.com/libvips"
      }
    },
    "node_modules/@img/sharp-libvips-linux-arm": {
      "version": "1.2.4",
      "resolved": "https://registry.npmjs.org/@img/sharp-libvips-linux-arm/-/sharp-libvips-linux-arm-1.2.4.tgz",
      "integrity": "sha512-bFI7xcKFELdiNCVov8e44Ia4u2byA+l3XtsAj+Q8tfCwO6BQ8iDojYdvoPMqsKDkuoOo+X6HZA0s0q11ANMQ8A==",
      "cpu": [
        "arm"
      ],
      "license": "LGPL-3.0-or-later",
      "optional": true,
      "os": [
        "linux"
      ],
      "funding": {
        "url": "https://opencollective.com/libvips"
      }
    },
    "node_modules/@img/sharp-libvips-linux-arm64": {
      "version": "1.2.4",
      "resolved": "https://registry.npmjs.org/@img/sharp-libvips-linux-arm64/-/sharp-libvips-linux-arm64-1.2.4.tgz",
      "integrity": "sha512-excjX8DfsIcJ10x1Kzr4RcWe1edC9PquDRRPx3YVCvQv+U5p7Yin2s32ftzikXojb1PIFc/9Mt28/y+iRklkrw==",
      "cpu": [
        "arm64"
      ],
      "license": "LGPL-3.0-or-later",
      "optional": true,
      "os": [
        "linux"
      ],
      "funding": {
        "url": "https://opencollective.com/libvips"
      }
    },
    "node_modules/@img/sharp-libvips-linux-ppc64": {
      "version": "1.2.4",
      "resolved": "https://registry.npmjs.org/@img/sharp-libvips-linux-ppc64/-/sharp-libvips-linux-ppc64-1.2.4.tgz",
      "integrity": "sha512-FMuvGijLDYG6lW+b/UvyilUWu5Ayu+3r2d1S8notiGCIyYU/76eig1UfMmkZ7vwgOrzKzlQbFSuQfgm7GYUPpA==",
      "cpu": [
        "ppc64"
      ],
      "license": "LGPL-3.0-or-later",
      "optional": true,
      "os": [
        "linux"
      ],
      "funding": {
        "url": "https://opencollective.com/libvips"
      }
    },
    "node_modules/@img/sharp-libvips-linux-riscv64": {
      "version": "1.2.4",
      "resolved": "https://registry.npmjs.org/@img/sharp-libvips-linux-riscv64/-/sharp-libvips-linux-riscv64-1.2.4.tgz",
      "integrity": "sha512-oVDbcR4zUC0ce82teubSm+x6ETixtKZBh/qbREIOcI3cULzDyb18Sr/Wcyx7NRQeQzOiHTNbZFF1UwPS2scyGA==",
      "cpu": [
        "riscv64"
      ],
      "license": "LGPL-3.0-or-later",
      "optional": true,
      "os": [
        "linux"
      ],
      "funding": {
        "url": "https://opencollective.com/libvips"
      }
    },
    "node_modules/@img/sharp-libvips-linux-s390x": {
      "version": "1.2.4",
      "resolved": "https://registry.npmjs.org/@img/sharp-libvips-linux-s390x/-/sharp-libvips-linux-s390x-1.2.4.tgz",
      "integrity": "sha512-qmp9VrzgPgMoGZyPvrQHqk02uyjA0/QrTO26Tqk6l4ZV0MPWIW6LTkqOIov+J1yEu7MbFQaDpwdwJKhbJvuRxQ==",
      "cpu": [
        "s390x"
      ],
      "license": "LGPL-3.0-or-later",
      "optional": true,
      "os": [
        "linux"
      ],
      "funding": {
        "url": "https://opencollective.com/libvips"
      }
    },
    "node_modules/@img/sharp-libvips-linux-x64": {
      "version": "1.2.4",
      "resolved": "https://registry.npmjs.org/@img/sharp-libvips-linux-x64/-/sharp-libvips-linux-x64-1.2.4.tgz",
      "integrity": "sha512-tJxiiLsmHc9Ax1bz3oaOYBURTXGIRDODBqhveVHonrHJ9/+k89qbLl0bcJns+e4t4rvaNBxaEZsFtSfAdquPrw==",
      "cpu": [
        "x64"
      ],
      "license": "LGPL-3.0-or-later",
      "optional": true,
      "os": [
        "linux"
      ],
      "funding": {
        "url": "https://opencollective.com/libvips"
      }
    },
    "node_modules/@img/sharp-libvips-linuxmusl-arm64": {
      "version": "1.2.4",
      "resolved": "https://registry.npmjs.org/@img/sharp-libvips-linuxmusl-arm64/-/sharp-libvips-linuxmusl-arm64-1.2.4.tgz",
      "integrity": "sha512-FVQHuwx1IIuNow9QAbYUzJ+En8KcVm9Lk5+uGUQJHaZmMECZmOlix9HnH7n1TRkXMS0pGxIJokIVB9SuqZGGXw==",
      "cpu": [
        "arm64"
      ],
      "license": "LGPL-3.0-or-later",
      "optional": true,
      "os": [
        "linux"
      ],
      "funding": {
        "url": "https://opencollective.com/libvips"
      }
    },
    "node_modules/@img/sharp-libvips-linuxmusl-x64": {
      "version": "1.2.4",
      "resolved": "https://registry.npmjs.org/@img/sharp-libvips-linuxmusl-x64/-/sharp-libvips-linuxmusl-x64-1.2.4.tgz",
      "integrity": "sha512-+LpyBk7L44ZIXwz/VYfglaX/okxezESc6UxDSoyo2Ks6Jxc4Y7sGjpgU9s4PMgqgjj1gZCylTieNamqA1MF7Dg==",
      "cpu": [
        "x64"
      ],
      "license": "LGPL-3.0-or-later",
      "optional": true,
      "os": [
        "linux"
      ],
      "funding": {
        "url": "https://opencollective.com/libvips"
      }
    },
    "node_modules/@img/sharp-linux-arm": {
      "version": "0.34.5",
      "resolved": "https://registry.npmjs.org/@img/sharp-linux-arm/-/sharp-linux-arm-0.34.5.tgz",
      "integrity": "sha512-9dLqsvwtg1uuXBGZKsxem9595+ujv0sJ6Vi8wcTANSFpwV/GONat5eCkzQo/1O6zRIkh0m/8+5BjrRr7jDUSZw==",
      "cpu": [
        "arm"
      ],
      "license": "Apache-2.0",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": "^18.17.0 || ^20.3.0 || >=21.0.0"
      },
      "funding": {
        "url": "https://opencollective.com/libvips"
      },
      "optionalDependencies": {
        "@img/sharp-libvips-linux-arm": "1.2.4"
      }
    },
    "node_modules/@img/sharp-linux-arm64": {
      "version": "0.34.5",
      "resolved": "https://registry.npmjs.org/@img/sharp-linux-arm64/-/sharp-linux-arm64-0.34.5.tgz",
      "integrity": "sha512-bKQzaJRY/bkPOXyKx5EVup7qkaojECG6NLYswgktOZjaXecSAeCWiZwwiFf3/Y+O1HrauiE3FVsGxFg8c24rZg==",
      "cpu": [
        "arm64"
      ],
      "license": "Apache-2.0",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": "^18.17.0 || ^20.3.0 || >=21.0.0"
      },
      "funding": {
        "url": "https://opencollective.com/libvips"
      },
      "optionalDependencies": {
        "@img/sharp-libvips-linux-arm64": "1.2.4"
      }
    },
    "node_modules/@img/sharp-linux-ppc64": {
      "version": "0.34.5",
      "resolved": "https://registry.npmjs.org/@img/sharp-linux-ppc64/-/sharp-linux-ppc64-0.34.5.tgz",
      "integrity": "sha512-7zznwNaqW6YtsfrGGDA6BRkISKAAE1Jo0QdpNYXNMHu2+0dTrPflTLNkpc8l7MUP5M16ZJcUvysVWWrMefZquA==",
      "cpu": [
        "ppc64"
      ],
      "license": "Apache-2.0",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": "^18.17.0 || ^20.3.0 || >=21.0.0"
      },
      "funding": {
        "url": "https://opencollective.com/libvips"
      },
      "optionalDependencies": {
        "@img/sharp-libvips-linux-ppc64": "1.2.4"
      }
    },
    "node_modules/@img/sharp-linux-riscv64": {
      "version": "0.34.5",
      "resolved": "https://registry.npmjs.org/@img/sharp-linux-riscv64/-/sharp-linux-riscv64-0.34.5.tgz",
      "integrity": "sha512-51gJuLPTKa7piYPaVs8GmByo7/U7/7TZOq+cnXJIHZKavIRHAP77e3N2HEl3dgiqdD/w0yUfiJnII77PuDDFdw==",
      "cpu": [
        "riscv64"
      ],
      "license": "Apache-2.0",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": "^18.17.0 || ^20.3.0 || >=21.0.0"
      },
      "funding": {
        "url": "https://opencollective.com/libvips"
      },
      "optionalDependencies": {
        "@img/sharp-libvips-linux-riscv64": "1.2.4"
      }
    },
    "node_modules/@img/sharp-linux-s390x": {
      "version": "0.34.5",
      "resolved": "https://registry.npmjs.org/@img/sharp-linux-s390x/-/sharp-linux-s390x-0.34.5.tgz",
      "integrity": "sha512-nQtCk0PdKfho3eC5MrbQoigJ2gd1CgddUMkabUj+rBevs8tZ2cULOx46E7oyX+04WGfABgIwmMC0VqieTiR4jg==",
      "cpu": [
        "s390x"
      ],
      "license": "Apache-2.0",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": "^18.17.0 || ^20.3.0 || >=21.0.0"
      },
      "funding": {
        "url": "https://opencollective.com/libvips"
      },
      "optionalDependencies": {
        "@img/sharp-libvips-linux-s390x": "1.2.4"
      }
    },
    "node_modules/@img/sharp-linux-x64": {
      "version": "0.34.5",
      "resolved": "https://registry.npmjs.org/@img/sharp-linux-x64/-/sharp-linux-x64-0.34.5.tgz",
      "integrity": "sha512-MEzd8HPKxVxVenwAa+JRPwEC7QFjoPWuS5NZnBt6B3pu7EG2Ge0id1oLHZpPJdn3OQK+BQDiw9zStiHBTJQQQQ==",
      "cpu": [
        "x64"
      ],
      "license": "Apache-2.0",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": "^18.17.0 || ^20.3.0 || >=21.0.0"
      },
      "funding": {
        "url": "https://opencollective.com/libvips"
      },
      "optionalDependencies": {
        "@img/sharp-libvips-linux-x64": "1.2.4"
      }
    },
    "node_modules/@img/sharp-linuxmusl-arm64": {
      "version": "0.34.5",
      "resolved": "https://registry.npmjs.org/@img/sharp-linuxmusl-arm64/-/sharp-linuxmusl-arm64-0.34.5.tgz",
      "integrity": "sha512-fprJR6GtRsMt6Kyfq44IsChVZeGN97gTD331weR1ex1c1rypDEABN6Tm2xa1wE6lYb5DdEnk03NZPqA7Id21yg==",
      "cpu": [
        "arm64"
      ],
      "license": "Apache-2.0",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": "^18.17.0 || ^20.3.0 || >=21.0.0"
      },
      "funding": {
        "url": "https://opencollective.com/libvips"
      },
      "optionalDependencies": {
        "@img/sharp-libvips-linuxmusl-arm64": "1.2.4"
      }
    },
    "node_modules/@img/sharp-linuxmusl-x64": {
      "version": "0.34.5",
      "resolved": "https://registry.npmjs.org/@img/sharp-linuxmusl-x64/-/sharp-linuxmusl-x64-0.34.5.tgz",
      "integrity": "sha512-Jg8wNT1MUzIvhBFxViqrEhWDGzqymo3sV7z7ZsaWbZNDLXRJZoRGrjulp60YYtV4wfY8VIKcWidjojlLcWrd8Q==",
      "cpu": [
        "x64"
      ],
      "license": "Apache-2.0",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": "^18.17.0 || ^20.3.0 || >=21.0.0"
      },
      "funding": {
        "url": "https://opencollective.com/libvips"
      },
      "optionalDependencies": {
        "@img/sharp-libvips-linuxmusl-x64": "1.2.4"
      }
    },
    "node_modules/@img/sharp-wasm32": {
      "version": "0.34.5",
      "resolved": "https://registry.npmjs.org/@img/sharp-wasm32/-/sharp-wasm32-0.34.5.tgz",
      "integrity": "sha512-OdWTEiVkY2PHwqkbBI8frFxQQFekHaSSkUIJkwzclWZe64O1X4UlUjqqqLaPbUpMOQk6FBu/HtlGXNblIs0huw==",
      "cpu": [
        "wasm32"
      ],
      "license": "Apache-2.0 AND LGPL-3.0-or-later AND MIT",
      "optional": true,
      "dependencies": {
        "@emnapi/runtime": "^1.7.0"
      },
      "engines": {
        "node": "^18.17.0 || ^20.3.0 || >=21.0.0"
      },
      "funding": {
        "url": "https://opencollective.com/libvips"
      }
    },
    "node_modules/@img/sharp-win32-arm64": {
      "version": "0.34.5",
      "resolved": "https://registry.npmjs.org/@img/sharp-win32-arm64/-/sharp-win32-arm64-0.34.5.tgz",
      "integrity": "sha512-WQ3AgWCWYSb2yt+IG8mnC6Jdk9Whs7O0gxphblsLvdhSpSTtmu69ZG1Gkb6NuvxsNACwiPV6cNSZNzt0KPsw7g==",
      "cpu": [
        "arm64"
      ],
      "license": "Apache-2.0 AND LGPL-3.0-or-later",
      "optional": true,
      "os": [
        "win32"
      ],
      "engines": {
        "node": "^18.17.0 || ^20.3.0 || >=21.0.0"
      },
      "funding": {
        "url": "https://opencollective.com/libvips"
      }
    },
    "node_modules/@img/sharp-win32-ia32": {
      "version": "0.34.5",
      "resolved": "https://registry.npmjs.org/@img/sharp-win32-ia32/-/sharp-win32-ia32-0.34.5.tgz",
      "integrity": "sha512-FV9m/7NmeCmSHDD5j4+4pNI8Cp3aW+JvLoXcTUo0IqyjSfAZJ8dIUmijx1qaJsIiU+Hosw6xM5KijAWRJCSgNg==",
      "cpu": [
        "ia32"
      ],
      "license": "Apache-2.0 AND LGPL-3.0-or-later",
      "optional": true,
      "os": [
        "win32"
      ],
      "engines": {
        "node": "^18.17.0 || ^20.3.0 || >=21.0.0"
      },
      "funding": {
        "url": "https://opencollective.com/libvips"
      }
    },
    "node_modules/@img/sharp-win32-x64": {
      "version": "0.34.5",
      "resolved": "https://registry.npmjs.org/@img/sharp-win32-x64/-/sharp-win32-x64-0.34.5.tgz",
      "integrity": "sha512-+29YMsqY2/9eFEiW93eqWnuLcWcufowXewwSNIT6UwZdUUCrM3oFjMWH/Z6/TMmb4hlFenmfAVbpWeup2jryCw==",
      "cpu": [
        "x64"
      ],
      "license": "Apache-2.0 AND LGPL-3.0-or-later",
      "optional": true,
      "os": [
        "win32"
      ],
      "engines": {
        "node": "^18.17.0 || ^20.3.0 || >=21.0.0"
      },
      "funding": {
        "url": "https://opencollective.com/libvips"
      }
    },
    "node_modules/@jridgewell/sourcemap-codec": {
      "version": "1.5.5",
      "resolved": "https://registry.npmjs.org/@jridgewell/sourcemap-codec/-/sourcemap-codec-1.5.5.tgz",
      "integrity": "sha512-cYQ9310grqxueWbl+WuIUIaiUaDcj7WOq5fVhEljNVgRfOUhY9fy2zTvfoqWsnebh8Sl70VScFbICvJnLKB0Og==",
      "dev": true,
      "license": "MIT"
    },
    "node_modules/@next/env": {
      "version": "15.5.15",
      "resolved": "https://registry.npmjs.org/@next/env/-/env-15.5.15.tgz",
      "integrity": "sha512-vcmyu5/MyFzN7CdqRHO3uHO44p/QPCZkuTUXroeUmhNP8bL5PHFEhik22JUazt+CDDoD6EpBYRCaS2pISL+/hg==",
      "license": "MIT"
    },
    "node_modules/@next/swc-darwin-arm64": {
      "version": "15.5.15",
      "resolved": "https://registry.npmjs.org/@next/swc-darwin-arm64/-/swc-darwin-arm64-15.5.15.tgz",
      "integrity": "sha512-6PvFO2Tzt10GFK2Ro9tAVEtacMqRmTarYMFKAnV2vYMdwWc73xzmDQyAV7SwEdMhzmiRoo7+m88DuiXlJlGeaw==",
      "cpu": [
        "arm64"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "darwin"
      ],
      "engines": {
        "node": ">= 10"
      }
    },
    "node_modules/@next/swc-darwin-x64": {
      "version": "15.5.15",
      "resolved": "https://registry.npmjs.org/@next/swc-darwin-x64/-/swc-darwin-x64-15.5.15.tgz",
      "integrity": "sha512-G+YNV+z6FDZTp/+IdGyIMFqalBTaQSnvAA+X/hrt+eaTRFSznRMz9K7rTmzvM6tDmKegNtyzgufZW0HwVzEqaQ==",
      "cpu": [
        "x64"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "darwin"
      ],
      "engines": {
        "node": ">= 10"
      }
    },
    "node_modules/@next/swc-linux-arm64-gnu": {
      "version": "15.5.15",
      "resolved": "https://registry.npmjs.org/@next/swc-linux-arm64-gnu/-/swc-linux-arm64-gnu-15.5.15.tgz",
      "integrity": "sha512-eVkrMcVIBqGfXB+QUC7jjZ94Z6uX/dNStbQFabewAnk13Uy18Igd1YZ/GtPRzdhtm7QwC0e6o7zOQecul4iC1w==",
      "cpu": [
        "arm64"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">= 10"
      }
    },
    "node_modules/@next/swc-linux-arm64-musl": {
      "version": "15.5.15",
      "resolved": "https://registry.npmjs.org/@next/swc-linux-arm64-musl/-/swc-linux-arm64-musl-15.5.15.tgz",
      "integrity": "sha512-RwSHKMQ7InLy5GfkY2/n5PcFycKA08qI1VST78n09nN36nUPqCvGSMiLXlfUmzmpQpF6XeBYP2KRWHi0UW3uNg==",
      "cpu": [
        "arm64"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">= 10"
      }
    },
    "node_modules/@next/swc-linux-x64-gnu": {
      "version": "15.5.15",
      "resolved": "https://registry.npmjs.org/@next/swc-linux-x64-gnu/-/swc-linux-x64-gnu-15.5.15.tgz",
      "integrity": "sha512-nplqvY86LakS+eeiuWsNWvfmK8pFcOEW7ZtVRt4QH70lL+0x6LG/m1OpJ/tvrbwjmR8HH9/fH2jzW1GlL03TIg==",
      "cpu": [
        "x64"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">= 10"
      }
    },
    "node_modules/@next/swc-linux-x64-musl": {
      "version": "15.5.15",
      "resolved": "https://registry.npmjs.org/@next/swc-linux-x64-musl/-/swc-linux-x64-musl-15.5.15.tgz",
      "integrity": "sha512-eAgl9NKQ84/sww0v81DQINl/vL2IBxD7sMybd0cWRw6wqgouVI53brVRBrggqBRP/NWeIAE1dm5cbKYoiMlqDQ==",
      "cpu": [
        "x64"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">= 10"
      }
    },
    "node_modules/@next/swc-win32-arm64-msvc": {
      "version": "15.5.15",
      "resolved": "https://registry.npmjs.org/@next/swc-win32-arm64-msvc/-/swc-win32-arm64-msvc-15.5.15.tgz",
      "integrity": "sha512-GJVZC86lzSquh0MtvZT+L7G8+jMnJcldloOjA8Kf3wXvBrvb6OGe2MzPuALxFshSm/IpwUtD2mIoof39ymf52A==",
      "cpu": [
        "arm64"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "win32"
      ],
      "engines": {
        "node": ">= 10"
      }
    },
    "node_modules/@next/swc-win32-x64-msvc": {
      "version": "15.5.15",
      "resolved": "https://registry.npmjs.org/@next/swc-win32-x64-msvc/-/swc-win32-x64-msvc-15.5.15.tgz",
      "integrity": "sha512-nFucjVdwlFqxh/JG3hWSJ4p8+YJV7Ii8aPDuBQULB6DzUF4UNZETXLfEUk+oI2zEznWWULPt7MeuTE6xtK1HSA==",
      "cpu": [
        "x64"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "win32"
      ],
      "engines": {
        "node": ">= 10"
      }
    },
    "node_modules/@rollup/rollup-android-arm-eabi": {
      "version": "4.60.1",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-android-arm-eabi/-/rollup-android-arm-eabi-4.60.1.tgz",
      "integrity": "sha512-d6FinEBLdIiK+1uACUttJKfgZREXrF0Qc2SmLII7W2AD8FfiZ9Wjd+rD/iRuf5s5dWrr1GgwXCvPqOuDquOowA==",
      "cpu": [
        "arm"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "android"
      ]
    },
    "node_modules/@rollup/rollup-android-arm64": {
      "version": "4.60.1",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-android-arm64/-/rollup-android-arm64-4.60.1.tgz",
      "integrity": "sha512-YjG/EwIDvvYI1YvYbHvDz/BYHtkY4ygUIXHnTdLhG+hKIQFBiosfWiACWortsKPKU/+dUwQQCKQM3qrDe8c9BA==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "android"
      ]
    },
    "node_modules/@rollup/rollup-darwin-arm64": {
      "version": "4.60.1",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-darwin-arm64/-/rollup-darwin-arm64-4.60.1.tgz",
      "integrity": "sha512-mjCpF7GmkRtSJwon+Rq1N8+pI+8l7w5g9Z3vWj4T7abguC4Czwi3Yu/pFaLvA3TTeMVjnu3ctigusqWUfjZzvw==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "darwin"
      ]
    },
    "node_modules/@rollup/rollup-darwin-x64": {
      "version": "4.60.1",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-darwin-x64/-/rollup-darwin-x64-4.60.1.tgz",
      "integrity": "sha512-haZ7hJ1JT4e9hqkoT9R/19XW2QKqjfJVv+i5AGg57S+nLk9lQnJ1F/eZloRO3o9Scy9CM3wQ9l+dkXtcBgN5Ew==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "darwin"
      ]
    },
    "node_modules/@rollup/rollup-freebsd-arm64": {
      "version": "4.60.1",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-freebsd-arm64/-/rollup-freebsd-arm64-4.60.1.tgz",
      "integrity": "sha512-czw90wpQq3ZsAVBlinZjAYTKduOjTywlG7fEeWKUA7oCmpA8xdTkxZZlwNJKWqILlq0wehoZcJYfBvOyhPTQ6w==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "freebsd"
      ]
    },
    "node_modules/@rollup/rollup-freebsd-x64": {
      "version": "4.60.1",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-freebsd-x64/-/rollup-freebsd-x64-4.60.1.tgz",
      "integrity": "sha512-KVB2rqsxTHuBtfOeySEyzEOB7ltlB/ux38iu2rBQzkjbwRVlkhAGIEDiiYnO2kFOkJp+Z7pUXKyrRRFuFUKt+g==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "freebsd"
      ]
    },
    "node_modules/@rollup/rollup-linux-arm-gnueabihf": {
      "version": "4.60.1",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-arm-gnueabihf/-/rollup-linux-arm-gnueabihf-4.60.1.tgz",
      "integrity": "sha512-L+34Qqil+v5uC0zEubW7uByo78WOCIrBvci69E7sFASRl0X7b/MB6Cqd1lky/CtcSVTydWa2WZwFuWexjS5o6g==",
      "cpu": [
        "arm"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-arm-musleabihf": {
      "version": "4.60.1",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-arm-musleabihf/-/rollup-linux-arm-musleabihf-4.60.1.tgz",
      "integrity": "sha512-n83O8rt4v34hgFzlkb1ycniJh7IR5RCIqt6mz1VRJD6pmhRi0CXdmfnLu9dIUS6buzh60IvACM842Ffb3xd6Gg==",
      "cpu": [
        "arm"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-arm64-gnu": {
      "version": "4.60.1",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-arm64-gnu/-/rollup-linux-arm64-gnu-4.60.1.tgz",
      "integrity": "sha512-Nql7sTeAzhTAja3QXeAI48+/+GjBJ+QmAH13snn0AJSNL50JsDqotyudHyMbO2RbJkskbMbFJfIJKWA6R1LCJQ==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-arm64-musl": {
      "version": "4.60.1",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-arm64-musl/-/rollup-linux-arm64-musl-4.60.1.tgz",
      "integrity": "sha512-+pUymDhd0ys9GcKZPPWlFiZ67sTWV5UU6zOJat02M1+PiuSGDziyRuI/pPue3hoUwm2uGfxdL+trT6Z9rxnlMA==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-loong64-gnu": {
      "version": "4.60.1",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-loong64-gnu/-/rollup-linux-loong64-gnu-4.60.1.tgz",
      "integrity": "sha512-VSvgvQeIcsEvY4bKDHEDWcpW4Yw7BtlKG1GUT4FzBUlEKQK0rWHYBqQt6Fm2taXS+1bXvJT6kICu5ZwqKCnvlQ==",
      "cpu": [
        "loong64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-loong64-musl": {
      "version": "4.60.1",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-loong64-musl/-/rollup-linux-loong64-musl-4.60.1.tgz",
      "integrity": "sha512-4LqhUomJqwe641gsPp6xLfhqWMbQV04KtPp7/dIp0nzPxAkNY1AbwL5W0MQpcalLYk07vaW9Kp1PBhdpZYYcEw==",
      "cpu": [
        "loong64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-ppc64-gnu": {
      "version": "4.60.1",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-ppc64-gnu/-/rollup-linux-ppc64-gnu-4.60.1.tgz",
      "integrity": "sha512-tLQQ9aPvkBxOc/EUT6j3pyeMD6Hb8QF2BTBnCQWP/uu1lhc9AIrIjKnLYMEroIz/JvtGYgI9dF3AxHZNaEH0rw==",
      "cpu": [
        "ppc64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-ppc64-musl": {
      "version": "4.60.1",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-ppc64-musl/-/rollup-linux-ppc64-musl-4.60.1.tgz",
      "integrity": "sha512-RMxFhJwc9fSXP6PqmAz4cbv3kAyvD1etJFjTx4ONqFP9DkTkXsAMU4v3Vyc5BgzC+anz7nS/9tp4obsKfqkDHg==",
      "cpu": [
        "ppc64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-riscv64-gnu": {
      "version": "4.60.1",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-riscv64-gnu/-/rollup-linux-riscv64-gnu-4.60.1.tgz",
      "integrity": "sha512-QKgFl+Yc1eEk6MmOBfRHYF6lTxiiiV3/z/BRrbSiW2I7AFTXoBFvdMEyglohPj//2mZS4hDOqeB0H1ACh3sBbg==",
      "cpu": [
        "riscv64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-riscv64-musl": {
      "version": "4.60.1",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-riscv64-musl/-/rollup-linux-riscv64-musl-4.60.1.tgz",
      "integrity": "sha512-RAjXjP/8c6ZtzatZcA1RaQr6O1TRhzC+adn8YZDnChliZHviqIjmvFwHcxi4JKPSDAt6Uhf/7vqcBzQJy0PDJg==",
      "cpu": [
        "riscv64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-s390x-gnu": {
      "version": "4.60.1",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-s390x-gnu/-/rollup-linux-s390x-gnu-4.60.1.tgz",
      "integrity": "sha512-wcuocpaOlaL1COBYiA89O6yfjlp3RwKDeTIA0hM7OpmhR1Bjo9j31G1uQVpDlTvwxGn2nQs65fBFL5UFd76FcQ==",
      "cpu": [
        "s390x"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-x64-gnu": {
      "version": "4.60.1",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-x64-gnu/-/rollup-linux-x64-gnu-4.60.1.tgz",
      "integrity": "sha512-77PpsFQUCOiZR9+LQEFg9GClyfkNXj1MP6wRnzYs0EeWbPcHs02AXu4xuUbM1zhwn3wqaizle3AEYg5aeoohhg==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-x64-musl": {
      "version": "4.60.1",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-x64-musl/-/rollup-linux-x64-musl-4.60.1.tgz",
      "integrity": "sha512-5cIATbk5vynAjqqmyBjlciMJl1+R/CwX9oLk/EyiFXDWd95KpHdrOJT//rnUl4cUcskrd0jCCw3wpZnhIHdD9w==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-openbsd-x64": {
      "version": "4.60.1",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-openbsd-x64/-/rollup-openbsd-x64-4.60.1.tgz",
      "integrity": "sha512-cl0w09WsCi17mcmWqqglez9Gk8isgeWvoUZ3WiJFYSR3zjBQc2J5/ihSjpl+VLjPqjQ/1hJRcqBfLjssREQILw==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "openbsd"
      ]
    },
    "node_modules/@rollup/rollup-openharmony-arm64": {
      "version": "4.60.1",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-openharmony-arm64/-/rollup-openharmony-arm64-4.60.1.tgz",
      "integrity": "sha512-4Cv23ZrONRbNtbZa37mLSueXUCtN7MXccChtKpUnQNgF010rjrjfHx3QxkS2PI7LqGT5xXyYs1a7LbzAwT0iCA==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "openharmony"
      ]
    },
    "node_modules/@rollup/rollup-win32-arm64-msvc": {
      "version": "4.60.1",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-win32-arm64-msvc/-/rollup-win32-arm64-msvc-4.60.1.tgz",
      "integrity": "sha512-i1okWYkA4FJICtr7KpYzFpRTHgy5jdDbZiWfvny21iIKky5YExiDXP+zbXzm3dUcFpkEeYNHgQ5fuG236JPq0g==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "win32"
      ]
    },
    "node_modules/@rollup/rollup-win32-ia32-msvc": {
      "version": "4.60.1",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-win32-ia32-msvc/-/rollup-win32-ia32-msvc-4.60.1.tgz",
      "integrity": "sha512-u09m3CuwLzShA0EYKMNiFgcjjzwqtUMLmuCJLeZWjjOYA3IT2Di09KaxGBTP9xVztWyIWjVdsB2E9goMjZvTQg==",
      "cpu": [
        "ia32"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "win32"
      ]
    },
    "node_modules/@rollup/rollup-win32-x64-gnu": {
      "version": "4.60.1",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-win32-x64-gnu/-/rollup-win32-x64-gnu-4.60.1.tgz",
      "integrity": "sha512-k+600V9Zl1CM7eZxJgMyTUzmrmhB/0XZnF4pRypKAlAgxmedUA+1v9R+XOFv56W4SlHEzfeMtzujLJD22Uz5zg==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "win32"
      ]
    },
    "node_modules/@rollup/rollup-win32-x64-msvc": {
      "version": "4.60.1",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-win32-x64-msvc/-/rollup-win32-x64-msvc-4.60.1.tgz",
      "integrity": "sha512-lWMnixq/QzxyhTV6NjQJ4SFo1J6PvOX8vUx5Wb4bBPsEb+8xZ89Bz6kOXpfXj9ak9AHTQVQzlgzBEc1SyM27xQ==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "win32"
      ]
    },
    "node_modules/@swc/helpers": {
      "version": "0.5.15",
      "resolved": "https://registry.npmjs.org/@swc/helpers/-/helpers-0.5.15.tgz",
      "integrity": "sha512-JQ5TuMi45Owi4/BIMAJBoSQoOJu12oOk/gADqlcUL9JEdHB8vyjUSsxqeNXnmXHjYKMi2WcYtezGEEhqUI/E2g==",
      "license": "Apache-2.0",
      "dependencies": {
        "tslib": "^2.8.0"
      }
    },
    "node_modules/@testing-library/dom": {
      "version": "10.4.1",
      "resolved": "https://registry.npmjs.org/@testing-library/dom/-/dom-10.4.1.tgz",
      "integrity": "sha512-o4PXJQidqJl82ckFaXUeoAW+XysPLauYI43Abki5hABd853iMhitooc6znOnczgbTYmEP6U6/y1ZyKAIsvMKGg==",
      "dev": true,
      "license": "MIT",
      "peer": true,
      "dependencies": {
        "@babel/code-frame": "^7.10.4",
        "@babel/runtime": "^7.12.5",
        "@types/aria-query": "^5.0.1",
        "aria-query": "5.3.0",
        "dom-accessibility-api": "^0.5.9",
        "lz-string": "^1.5.0",
        "picocolors": "1.1.1",
        "pretty-format": "^27.0.2"
      },
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@testing-library/jest-dom": {
      "version": "6.9.1",
      "resolved": "https://registry.npmjs.org/@testing-library/jest-dom/-/jest-dom-6.9.1.tgz",
      "integrity": "sha512-zIcONa+hVtVSSep9UT3jZ5rizo2BsxgyDYU7WFD5eICBE7no3881HGeb/QkGfsJs6JTkY1aQhT7rIPC7e+0nnA==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@adobe/css-tools": "^4.4.0",
        "aria-query": "^5.0.0",
        "css.escape": "^1.5.1",
        "dom-accessibility-api": "^0.6.3",
        "picocolors": "^1.1.1",
        "redent": "^3.0.0"
      },
      "engines": {
        "node": ">=14",
        "npm": ">=6",
        "yarn": ">=1"
      }
    },
    "node_modules/@testing-library/jest-dom/node_modules/dom-accessibility-api": {
      "version": "0.6.3",
      "resolved": "https://registry.npmjs.org/dom-accessibility-api/-/dom-accessibility-api-0.6.3.tgz",
      "integrity": "sha512-7ZgogeTnjuHbo+ct10G9Ffp0mif17idi0IyWNVA/wcwcm7NPOD/WEHVP3n7n3MhXqxoIYm8d6MuZohYWIZ4T3w==",
      "dev": true,
      "license": "MIT"
    },
    "node_modules/@testing-library/react": {
      "version": "16.3.2",
      "resolved": "https://registry.npmjs.org/@testing-library/react/-/react-16.3.2.tgz",
      "integrity": "sha512-XU5/SytQM+ykqMnAnvB2umaJNIOsLF3PVv//1Ew4CTcpz0/BRyy/af40qqrt7SjKpDdT1saBMc42CUok5gaw+g==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@babel/runtime": "^7.12.5"
      },
      "engines": {
        "node": ">=18"
      },
      "peerDependencies": {
        "@testing-library/dom": "^10.0.0",
        "@types/react": "^18.0.0 || ^19.0.0",
        "@types/react-dom": "^18.0.0 || ^19.0.0",
        "react": "^18.0.0 || ^19.0.0",
        "react-dom": "^18.0.0 || ^19.0.0"
      },
      "peerDependenciesMeta": {
        "@types/react": {
          "optional": true
        },
        "@types/react-dom": {
          "optional": true
        }
      }
    },
    "node_modules/@types/aria-query": {
      "version": "5.0.4",
      "resolved": "https://registry.npmjs.org/@types/aria-query/-/aria-query-5.0.4.tgz",
      "integrity": "sha512-rfT93uj5s0PRL7EzccGMs3brplhcrghnDoV26NqKhCAS1hVo+WdNsPvE/yb6ilfr5hi2MEk6d5EWJTKdxg8jVw==",
      "dev": true,
      "license": "MIT",
      "peer": true
    },
    "node_modules/@types/chai": {
      "version": "5.2.3",
      "resolved": "https://registry.npmjs.org/@types/chai/-/chai-5.2.3.tgz",
      "integrity": "sha512-Mw558oeA9fFbv65/y4mHtXDs9bPnFMZAL/jxdPFUpOHHIXX91mcgEHbS5Lahr+pwZFR8A7GQleRWeI6cGFC2UA==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@types/deep-eql": "*",
        "assertion-error": "^2.0.1"
      }
    },
    "node_modules/@types/deep-eql": {
      "version": "4.0.2",
      "resolved": "https://registry.npmjs.org/@types/deep-eql/-/deep-eql-4.0.2.tgz",
      "integrity": "sha512-c9h9dVVMigMPc4bwTvC5dxqtqJZwQPePsWjPlpSOnojbor6pGqdk541lfA7AqFQr5pB1BRdq0juY9db81BwyFw==",
      "dev": true,
      "license": "MIT"
    },
    "node_modules/@types/estree": {
      "version": "1.0.8",
      "resolved": "https://registry.npmjs.org/@types/estree/-/estree-1.0.8.tgz",
      "integrity": "sha512-dWHzHa2WqEXI/O1E9OjrocMTKJl2mSrEolh1Iomrv6U+JuNwaHXsXx9bLu5gG7BUWFIN0skIQJQ/L1rIex4X6w==",
      "dev": true,
      "license": "MIT"
    },
    "node_modules/@types/node": {
      "version": "22.19.17",
      "resolved": "https://registry.npmjs.org/@types/node/-/node-22.19.17.tgz",
      "integrity": "sha512-wGdMcf+vPYM6jikpS/qhg6WiqSV/OhG+jeeHT/KlVqxYfD40iYJf9/AE1uQxVWFvU7MipKRkRv8NSHiCGgPr8Q==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "undici-types": "~6.21.0"
      }
    },
    "node_modules/@types/react": {
      "version": "19.2.14",
      "resolved": "https://registry.npmjs.org/@types/react/-/react-19.2.14.tgz",
      "integrity": "sha512-ilcTH/UniCkMdtexkoCN0bI7pMcJDvmQFPvuPvmEaYA/NSfFTAgdUSLAoVjaRJm7+6PvcM+q1zYOwS4wTYMF9w==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "csstype": "^3.2.2"
      }
    },
    "node_modules/@types/react-dom": {
      "version": "19.2.3",
      "resolved": "https://registry.npmjs.org/@types/react-dom/-/react-dom-19.2.3.tgz",
      "integrity": "sha512-jp2L/eY6fn+KgVVQAOqYItbF0VY/YApe5Mz2F0aykSO8gx31bYCZyvSeYxCHKvzHG5eZjc+zyaS5BrBWya2+kQ==",
      "dev": true,
      "license": "MIT",
      "peerDependencies": {
        "@types/react": "^19.2.0"
      }
    },
    "node_modules/@vitest/expect": {
      "version": "3.2.4",
      "resolved": "https://registry.npmjs.org/@vitest/expect/-/expect-3.2.4.tgz",
      "integrity": "sha512-Io0yyORnB6sikFlt8QW5K7slY4OjqNX9jmJQ02QDda8lyM6B5oNgVWoSoKPac8/kgnCUzuHQKrSLtu/uOqqrig==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@types/chai": "^5.2.2",
        "@vitest/spy": "3.2.4",
        "@vitest/utils": "3.2.4",
        "chai": "^5.2.0",
        "tinyrainbow": "^2.0.0"
      },
      "funding": {
        "url": "https://opencollective.com/vitest"
      }
    },
    "node_modules/@vitest/mocker": {
      "version": "3.2.4",
      "resolved": "https://registry.npmjs.org/@vitest/mocker/-/mocker-3.2.4.tgz",
      "integrity": "sha512-46ryTE9RZO/rfDd7pEqFl7etuyzekzEhUbTW3BvmeO/BcCMEgq59BKhek3dXDWgAj4oMK6OZi+vRr1wPW6qjEQ==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@vitest/spy": "3.2.4",
        "estree-walker": "^3.0.3",
        "magic-string": "^0.30.17"
      },
      "funding": {
        "url": "https://opencollective.com/vitest"
      },
      "peerDependencies": {
        "msw": "^2.4.9",
        "vite": "^5.0.0 || ^6.0.0 || ^7.0.0-0"
      },
      "peerDependenciesMeta": {
        "msw": {
          "optional": true
        },
        "vite": {
          "optional": true
        }
      }
    },
    "node_modules/@vitest/pretty-format": {
      "version": "3.2.4",
      "resolved": "https://registry.npmjs.org/@vitest/pretty-format/-/pretty-format-3.2.4.tgz",
      "integrity": "sha512-IVNZik8IVRJRTr9fxlitMKeJeXFFFN0JaB9PHPGQ8NKQbGpfjlTx9zO4RefN8gp7eqjNy8nyK3NZmBzOPeIxtA==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "tinyrainbow": "^2.0.0"
      },
      "funding": {
        "url": "https://opencollective.com/vitest"
      }
    },
    "node_modules/@vitest/runner": {
      "version": "3.2.4",
      "resolved": "https://registry.npmjs.org/@vitest/runner/-/runner-3.2.4.tgz",
      "integrity": "sha512-oukfKT9Mk41LreEW09vt45f8wx7DordoWUZMYdY/cyAk7w5TWkTRCNZYF7sX7n2wB7jyGAl74OxgwhPgKaqDMQ==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@vitest/utils": "3.2.4",
        "pathe": "^2.0.3",
        "strip-literal": "^3.0.0"
      },
      "funding": {
        "url": "https://opencollective.com/vitest"
      }
    },
    "node_modules/@vitest/snapshot": {
      "version": "3.2.4",
      "resolved": "https://registry.npmjs.org/@vitest/snapshot/-/snapshot-3.2.4.tgz",
      "integrity": "sha512-dEYtS7qQP2CjU27QBC5oUOxLE/v5eLkGqPE0ZKEIDGMs4vKWe7IjgLOeauHsR0D5YuuycGRO5oSRXnwnmA78fQ==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@vitest/pretty-format": "3.2.4",
        "magic-string": "^0.30.17",
        "pathe": "^2.0.3"
      },
      "funding": {
        "url": "https://opencollective.com/vitest"
      }
    },
    "node_modules/@vitest/spy": {
      "version": "3.2.4",
      "resolved": "https://registry.npmjs.org/@vitest/spy/-/spy-3.2.4.tgz",
      "integrity": "sha512-vAfasCOe6AIK70iP5UD11Ac4siNUNJ9i/9PZ3NKx07sG6sUxeag1LWdNrMWeKKYBLlzuK+Gn65Yd5nyL6ds+nw==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "tinyspy": "^4.0.3"
      },
      "funding": {
        "url": "https://opencollective.com/vitest"
      }
    },
    "node_modules/@vitest/utils": {
      "version": "3.2.4",
      "resolved": "https://registry.npmjs.org/@vitest/utils/-/utils-3.2.4.tgz",
      "integrity": "sha512-fB2V0JFrQSMsCo9HiSq3Ezpdv4iYaXRG1Sx8edX3MwxfyNn83mKiGzOcH+Fkxt4MHxr3y42fQi1oeAInqgX2QA==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@vitest/pretty-format": "3.2.4",
        "loupe": "^3.1.4",
        "tinyrainbow": "^2.0.0"
      },
      "funding": {
        "url": "https://opencollective.com/vitest"
      }
    },
    "node_modules/agent-base": {
      "version": "7.1.4",
      "resolved": "https://registry.npmjs.org/agent-base/-/agent-base-7.1.4.tgz",
      "integrity": "sha512-MnA+YT8fwfJPgBx3m60MNqakm30XOkyIoH1y6huTQvC0PwZG7ki8NacLBcrPbNoo8vEZy7Jpuk7+jMO+CUovTQ==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">= 14"
      }
    },
    "node_modules/ansi-regex": {
      "version": "5.0.1",
      "resolved": "https://registry.npmjs.org/ansi-regex/-/ansi-regex-5.0.1.tgz",
      "integrity": "sha512-quJQXlTSUGL2LH9SUXo8VwsY4soanhgo6LNSm84E1LBcE8s3O0wpdiRzyR9z/ZZJMlMWv37qOOb9pdJlMUEKFQ==",
      "dev": true,
      "license": "MIT",
      "peer": true,
      "engines": {
        "node": ">=8"
      }
    },
    "node_modules/ansi-styles": {
      "version": "5.2.0",
      "resolved": "https://registry.npmjs.org/ansi-styles/-/ansi-styles-5.2.0.tgz",
      "integrity": "sha512-Cxwpt2SfTzTtXcfOlzGEee8O+c+MmUgGrNiBcXnuWxuFJHe6a5Hz7qwhwe5OgaSYI0IJvkLqWX1ASG+cJOkEiA==",
      "dev": true,
      "license": "MIT",
      "peer": true,
      "engines": {
        "node": ">=10"
      },
      "funding": {
        "url": "https://github.com/chalk/ansi-styles?sponsor=1"
      }
    },
    "node_modules/aria-query": {
      "version": "5.3.0",
      "resolved": "https://registry.npmjs.org/aria-query/-/aria-query-5.3.0.tgz",
      "integrity": "sha512-b0P0sZPKtyu8HkeRAfCq0IfURZK+SuwMjY1UXGBU27wpAiTwQAIlq56IbIO+ytk/JjS1fMR14ee5WBBfKi5J6A==",
      "dev": true,
      "license": "Apache-2.0",
      "dependencies": {
        "dequal": "^2.0.3"
      }
    },
    "node_modules/assertion-error": {
      "version": "2.0.1",
      "resolved": "https://registry.npmjs.org/assertion-error/-/assertion-error-2.0.1.tgz",
      "integrity": "sha512-Izi8RQcffqCeNVgFigKli1ssklIbpHnCYc6AknXGYoB6grJqyeby7jv12JUQgmTAnIDnbck1uxksT4dzN3PWBA==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/cac": {
      "version": "6.7.14",
      "resolved": "https://registry.npmjs.org/cac/-/cac-6.7.14.tgz",
      "integrity": "sha512-b6Ilus+c3RrdDk+JhLKUAQfzzgLEPy6wcXqS7f/xe1EETvsDP6GORG7SFuOs6cID5YkqchW/LXZbX5bc8j7ZcQ==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=8"
      }
    },
    "node_modules/caniuse-lite": {
      "version": "1.0.30001787",
      "resolved": "https://registry.npmjs.org/caniuse-lite/-/caniuse-lite-1.0.30001787.tgz",
      "integrity": "sha512-mNcrMN9KeI68u7muanUpEejSLghOKlVhRqS/Za2IeyGllJ9I9otGpR9g3nsw7n4W378TE/LyIteA0+/FOZm4Kg==",
      "funding": [
        {
          "type": "opencollective",
          "url": "https://opencollective.com/browserslist"
        },
        {
          "type": "tidelift",
          "url": "https://tidelift.com/funding/github/npm/caniuse-lite"
        },
        {
          "type": "github",
          "url": "https://github.com/sponsors/ai"
        }
      ],
      "license": "CC-BY-4.0"
    },
    "node_modules/chai": {
      "version": "5.3.3",
      "resolved": "https://registry.npmjs.org/chai/-/chai-5.3.3.tgz",
      "integrity": "sha512-4zNhdJD/iOjSH0A05ea+Ke6MU5mmpQcbQsSOkgdaUMJ9zTlDTD/GYlwohmIE2u0gaxHYiVHEn1Fw9mZ/ktJWgw==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "assertion-error": "^2.0.1",
        "check-error": "^2.1.1",
        "deep-eql": "^5.0.1",
        "loupe": "^3.1.0",
        "pathval": "^2.0.0"
      },
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/check-error": {
      "version": "2.1.3",
      "resolved": "https://registry.npmjs.org/check-error/-/check-error-2.1.3.tgz",
      "integrity": "sha512-PAJdDJusoxnwm1VwW07VWwUN1sl7smmC3OKggvndJFadxxDRyFJBX/ggnu/KE4kQAB7a3Dp8f/YXC1FlUprWmA==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">= 16"
      }
    },
    "node_modules/client-only": {
      "version": "0.0.1",
      "resolved": "https://registry.npmjs.org/client-only/-/client-only-0.0.1.tgz",
      "integrity": "sha512-IV3Ou0jSMzZrd3pZ48nLkT9DA7Ag1pnPzaiQhpW7c3RbcqqzvzzVu+L8gfqMp/8IM2MQtSiqaCxrrcfu8I8rMA==",
      "license": "MIT"
    },
    "node_modules/css.escape": {
      "version": "1.5.1",
      "resolved": "https://registry.npmjs.org/css.escape/-/css.escape-1.5.1.tgz",
      "integrity": "sha512-YUifsXXuknHlUsmlgyY0PKzgPOr7/FjCePfHNt0jxm83wHZi44VDMQ7/fGNkjY3/jV1MC+1CmZbaHzugyeRtpg==",
      "dev": true,
      "license": "MIT"
    },
    "node_modules/cssstyle": {
      "version": "4.6.0",
      "resolved": "https://registry.npmjs.org/cssstyle/-/cssstyle-4.6.0.tgz",
      "integrity": "sha512-2z+rWdzbbSZv6/rhtvzvqeZQHrBaqgogqt85sqFNbabZOuFbCVFb8kPeEtZjiKkbrm395irpNKiYeFeLiQnFPg==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@asamuzakjp/css-color": "^3.2.0",
        "rrweb-cssom": "^0.8.0"
      },
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/csstype": {
      "version": "3.2.3",
      "resolved": "https://registry.npmjs.org/csstype/-/csstype-3.2.3.tgz",
      "integrity": "sha512-z1HGKcYy2xA8AGQfwrn0PAy+PB7X/GSj3UVJW9qKyn43xWa+gl5nXmU4qqLMRzWVLFC8KusUX8T/0kCiOYpAIQ==",
      "dev": true,
      "license": "MIT"
    },
    "node_modules/data-urls": {
      "version": "5.0.0",
      "resolved": "https://registry.npmjs.org/data-urls/-/data-urls-5.0.0.tgz",
      "integrity": "sha512-ZYP5VBHshaDAiVZxjbRVcFJpc+4xGgT0bK3vzy1HLN8jTO975HEbuYzZJcHoQEY5K1a0z8YayJkyVETa08eNTg==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "whatwg-mimetype": "^4.0.0",
        "whatwg-url": "^14.0.0"
      },
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/debug": {
      "version": "4.4.3",
      "resolved": "https://registry.npmjs.org/debug/-/debug-4.4.3.tgz",
      "integrity": "sha512-RGwwWnwQvkVfavKVt22FGLw+xYSdzARwm0ru6DhTVA3umU5hZc28V3kO4stgYryrTlLpuvgI9GiijltAjNbcqA==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "ms": "^2.1.3"
      },
      "engines": {
        "node": ">=6.0"
      },
      "peerDependenciesMeta": {
        "supports-color": {
          "optional": true
        }
      }
    },
    "node_modules/decimal.js": {
      "version": "10.6.0",
      "resolved": "https://registry.npmjs.org/decimal.js/-/decimal.js-10.6.0.tgz",
      "integrity": "sha512-YpgQiITW3JXGntzdUmyUR1V812Hn8T1YVXhCu+wO3OpS4eU9l4YdD3qjyiKdV6mvV29zapkMeD390UVEf2lkUg==",
      "dev": true,
      "license": "MIT"
    },
    "node_modules/deep-eql": {
      "version": "5.0.2",
      "resolved": "https://registry.npmjs.org/deep-eql/-/deep-eql-5.0.2.tgz",
      "integrity": "sha512-h5k/5U50IJJFpzfL6nO9jaaumfjO/f2NjK/oYB2Djzm4p9L+3T9qWpZqZ2hAbLPuuYq9wrU08WQyBTL5GbPk5Q==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=6"
      }
    },
    "node_modules/dequal": {
      "version": "2.0.3",
      "resolved": "https://registry.npmjs.org/dequal/-/dequal-2.0.3.tgz",
      "integrity": "sha512-0je+qPKHEMohvfRTCEo3CrPG6cAzAYgmzKyxRiYSSDkS6eGJdyVJm7WaYA5ECaAD9wLB2T4EEeymA5aFVcYXCA==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=6"
      }
    },
    "node_modules/detect-libc": {
      "version": "2.1.2",
      "resolved": "https://registry.npmjs.org/detect-libc/-/detect-libc-2.1.2.tgz",
      "integrity": "sha512-Btj2BOOO83o3WyH59e8MgXsxEQVcarkUOpEYrubB0urwnN10yQ364rsiByU11nZlqWYZm05i/of7io4mzihBtQ==",
      "license": "Apache-2.0",
      "optional": true,
      "engines": {
        "node": ">=8"
      }
    },
    "node_modules/dom-accessibility-api": {
      "version": "0.5.16",
      "resolved": "https://registry.npmjs.org/dom-accessibility-api/-/dom-accessibility-api-0.5.16.tgz",
      "integrity": "sha512-X7BJ2yElsnOJ30pZF4uIIDfBEVgF4XEBxL9Bxhy6dnrm5hkzqmsWHGTiHqRiITNhMyFLyAiWndIJP7Z1NTteDg==",
      "dev": true,
      "license": "MIT",
      "peer": true
    },
    "node_modules/entities": {
      "version": "6.0.1",
      "resolved": "https://registry.npmjs.org/entities/-/entities-6.0.1.tgz",
      "integrity": "sha512-aN97NXWF6AWBTahfVOIrB/NShkzi5H7F9r1s9mD3cDj4Ko5f2qhhVoYMibXF7GlLveb/D2ioWay8lxI97Ven3g==",
      "dev": true,
      "license": "BSD-2-Clause",
      "engines": {
        "node": ">=0.12"
      },
      "funding": {
        "url": "https://github.com/fb55/entities?sponsor=1"
      }
    },
    "node_modules/es-module-lexer": {
      "version": "1.7.0",
      "resolved": "https://registry.npmjs.org/es-module-lexer/-/es-module-lexer-1.7.0.tgz",
      "integrity": "sha512-jEQoCwk8hyb2AZziIOLhDqpm5+2ww5uIE6lkO/6jcOCusfk6LhMHpXXfBLXTZ7Ydyt0j4VoUQv6uGNYbdW+kBA==",
      "dev": true,
      "license": "MIT"
    },
    "node_modules/esbuild": {
      "version": "0.25.12",
      "resolved": "https://registry.npmjs.org/esbuild/-/esbuild-0.25.12.tgz",
      "integrity": "sha512-bbPBYYrtZbkt6Os6FiTLCTFxvq4tt3JKall1vRwshA3fdVztsLAatFaZobhkBC8/BrPetoa0oksYoKXoG4ryJg==",
      "dev": true,
      "hasInstallScript": true,
      "license": "MIT",
      "bin": {
        "esbuild": "bin/esbuild"
      },
      "engines": {
        "node": ">=18"
      },
      "optionalDependencies": {
        "@esbuild/aix-ppc64": "0.25.12",
        "@esbuild/android-arm": "0.25.12",
        "@esbuild/android-arm64": "0.25.12",
        "@esbuild/android-x64": "0.25.12",
        "@esbuild/darwin-arm64": "0.25.12",
        "@esbuild/darwin-x64": "0.25.12",
        "@esbuild/freebsd-arm64": "0.25.12",
        "@esbuild/freebsd-x64": "0.25.12",
        "@esbuild/linux-arm": "0.25.12",
        "@esbuild/linux-arm64": "0.25.12",
        "@esbuild/linux-ia32": "0.25.12",
        "@esbuild/linux-loong64": "0.25.12",
        "@esbuild/linux-mips64el": "0.25.12",
        "@esbuild/linux-ppc64": "0.25.12",
        "@esbuild/linux-riscv64": "0.25.12",
        "@esbuild/linux-s390x": "0.25.12",
        "@esbuild/linux-x64": "0.25.12",
        "@esbuild/netbsd-arm64": "0.25.12",
        "@esbuild/netbsd-x64": "0.25.12",
        "@esbuild/openbsd-arm64": "0.25.12",
        "@esbuild/openbsd-x64": "0.25.12",
        "@esbuild/openharmony-arm64": "0.25.12",
        "@esbuild/sunos-x64": "0.25.12",
        "@esbuild/win32-arm64": "0.25.12",
        "@esbuild/win32-ia32": "0.25.12",
        "@esbuild/win32-x64": "0.25.12"
      }
    },
    "node_modules/estree-walker": {
      "version": "3.0.3",
      "resolved": "https://registry.npmjs.org/estree-walker/-/estree-walker-3.0.3.tgz",
      "integrity": "sha512-7RUKfXgSMMkzt6ZuXmqapOurLGPPfgj6l9uRZ7lRGolvk0y2yocc35LdcxKC5PQZdn2DMqioAQ2NoWcrTKmm6g==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@types/estree": "^1.0.0"
      }
    },
    "node_modules/expect-type": {
      "version": "1.3.0",
      "resolved": "https://registry.npmjs.org/expect-type/-/expect-type-1.3.0.tgz",
      "integrity": "sha512-knvyeauYhqjOYvQ66MznSMs83wmHrCycNEN6Ao+2AeYEfxUIkuiVxdEa1qlGEPK+We3n0THiDciYSsCcgW/DoA==",
      "dev": true,
      "license": "Apache-2.0",
      "engines": {
        "node": ">=12.0.0"
      }
    },
    "node_modules/fdir": {
      "version": "6.5.0",
      "resolved": "https://registry.npmjs.org/fdir/-/fdir-6.5.0.tgz",
      "integrity": "sha512-tIbYtZbucOs0BRGqPJkshJUYdL+SDH7dVM8gjy+ERp3WAUjLEFJE+02kanyHtwjWOnwrKYBiwAmM0p4kLJAnXg==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=12.0.0"
      },
      "peerDependencies": {
        "picomatch": "^3 || ^4"
      },
      "peerDependenciesMeta": {
        "picomatch": {
          "optional": true
        }
      }
    },
    "node_modules/fsevents": {
      "version": "2.3.3",
      "resolved": "https://registry.npmjs.org/fsevents/-/fsevents-2.3.3.tgz",
      "integrity": "sha512-5xoDfX+fL7faATnagmWPpbFtwh/R77WmMMqqHGS65C3vvB0YHrgF+B1YmZ3441tMj5n63k0212XNoJwzlhffQw==",
      "dev": true,
      "hasInstallScript": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "darwin"
      ],
      "engines": {
        "node": "^8.16.0 || ^10.6.0 || >=11.0.0"
      }
    },
    "node_modules/html-encoding-sniffer": {
      "version": "4.0.0",
      "resolved": "https://registry.npmjs.org/html-encoding-sniffer/-/html-encoding-sniffer-4.0.0.tgz",
      "integrity": "sha512-Y22oTqIU4uuPgEemfz7NDJz6OeKf12Lsu+QC+s3BVpda64lTiMYCyGwg5ki4vFxkMwQdeZDl2adZoqUgdFuTgQ==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "whatwg-encoding": "^3.1.1"
      },
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/http-proxy-agent": {
      "version": "7.0.2",
      "resolved": "https://registry.npmjs.org/http-proxy-agent/-/http-proxy-agent-7.0.2.tgz",
      "integrity": "sha512-T1gkAiYYDWYx3V5Bmyu7HcfcvL7mUrTWiM6yOfa3PIphViJ/gFPbvidQ+veqSOHci/PxBcDabeUNCzpOODJZig==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "agent-base": "^7.1.0",
        "debug": "^4.3.4"
      },
      "engines": {
        "node": ">= 14"
      }
    },
    "node_modules/https-proxy-agent": {
      "version": "7.0.6",
      "resolved": "https://registry.npmjs.org/https-proxy-agent/-/https-proxy-agent-7.0.6.tgz",
      "integrity": "sha512-vK9P5/iUfdl95AI+JVyUuIcVtd4ofvtrOr3HNtM2yxC9bnMbEdp3x01OhQNnjb8IJYi38VlTE3mBXwcfvywuSw==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "agent-base": "^7.1.2",
        "debug": "4"
      },
      "engines": {
        "node": ">= 14"
      }
    },
    "node_modules/iconv-lite": {
      "version": "0.6.3",
      "resolved": "https://registry.npmjs.org/iconv-lite/-/iconv-lite-0.6.3.tgz",
      "integrity": "sha512-4fCk79wshMdzMp2rH06qWrJE4iolqLhCUH+OiuIgU++RB0+94NlDL81atO7GX55uUKueo0txHNtvEyI6D7WdMw==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "safer-buffer": ">= 2.1.2 < 3.0.0"
      },
      "engines": {
        "node": ">=0.10.0"
      }
    },
    "node_modules/indent-string": {
      "version": "4.0.0",
      "resolved": "https://registry.npmjs.org/indent-string/-/indent-string-4.0.0.tgz",
      "integrity": "sha512-EdDDZu4A2OyIK7Lr/2zG+w5jmbuk1DVBnEwREQvBzspBJkCEbRa8GxU1lghYcaGJCnRWibjDXlq779X1/y5xwg==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=8"
      }
    },
    "node_modules/is-potential-custom-element-name": {
      "version": "1.0.1",
      "resolved": "https://registry.npmjs.org/is-potential-custom-element-name/-/is-potential-custom-element-name-1.0.1.tgz",
      "integrity": "sha512-bCYeRA2rVibKZd+s2625gGnGF/t7DSqDs4dP7CrLA1m7jKWz6pps0LpYLJN8Q64HtmPKJ1hrN3nzPNKFEKOUiQ==",
      "dev": true,
      "license": "MIT"
    },
    "node_modules/js-tokens": {
      "version": "4.0.0",
      "resolved": "https://registry.npmjs.org/js-tokens/-/js-tokens-4.0.0.tgz",
      "integrity": "sha512-RdJUflcE3cUzKiMqQgsCu06FPu9UdIJO0beYbPhHN4k6apgJtifcoCtT9bcxOpYBtpD2kCM6Sbzg4CausW/PKQ==",
      "dev": true,
      "license": "MIT",
      "peer": true
    },
    "node_modules/jsdom": {
      "version": "26.1.0",
      "resolved": "https://registry.npmjs.org/jsdom/-/jsdom-26.1.0.tgz",
      "integrity": "sha512-Cvc9WUhxSMEo4McES3P7oK3QaXldCfNWp7pl2NNeiIFlCoLr3kfq9kb1fxftiwk1FLV7CvpvDfonxtzUDeSOPg==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "cssstyle": "^4.2.1",
        "data-urls": "^5.0.0",
        "decimal.js": "^10.5.0",
        "html-encoding-sniffer": "^4.0.0",
        "http-proxy-agent": "^7.0.2",
        "https-proxy-agent": "^7.0.6",
        "is-potential-custom-element-name": "^1.0.1",
        "nwsapi": "^2.2.16",
        "parse5": "^7.2.1",
        "rrweb-cssom": "^0.8.0",
        "saxes": "^6.0.0",
        "symbol-tree": "^3.2.4",
        "tough-cookie": "^5.1.1",
        "w3c-xmlserializer": "^5.0.0",
        "webidl-conversions": "^7.0.0",
        "whatwg-encoding": "^3.1.1",
        "whatwg-mimetype": "^4.0.0",
        "whatwg-url": "^14.1.1",
        "ws": "^8.18.0",
        "xml-name-validator": "^5.0.0"
      },
      "engines": {
        "node": ">=18"
      },
      "peerDependencies": {
        "canvas": "^3.0.0"
      },
      "peerDependenciesMeta": {
        "canvas": {
          "optional": true
        }
      }
    },
    "node_modules/loupe": {
      "version": "3.2.1",
      "resolved": "https://registry.npmjs.org/loupe/-/loupe-3.2.1.tgz",
      "integrity": "sha512-CdzqowRJCeLU72bHvWqwRBBlLcMEtIvGrlvef74kMnV2AolS9Y8xUv1I0U/MNAWMhBlKIoyuEgoJ0t/bbwHbLQ==",
      "dev": true,
      "license": "MIT"
    },
    "node_modules/lru-cache": {
      "version": "10.4.3",
      "resolved": "https://registry.npmjs.org/lru-cache/-/lru-cache-10.4.3.tgz",
      "integrity": "sha512-JNAzZcXrCt42VGLuYz0zfAzDfAvJWW6AfYlDBQyDV5DClI2m5sAmK+OIO7s59XfsRsWHp02jAJrRadPRGTt6SQ==",
      "dev": true,
      "license": "ISC"
    },
    "node_modules/lz-string": {
      "version": "1.5.0",
      "resolved": "https://registry.npmjs.org/lz-string/-/lz-string-1.5.0.tgz",
      "integrity": "sha512-h5bgJWpxJNswbU7qCrV0tIKQCaS3blPDrqKWx+QxzuzL1zGUzij9XCWLrSLsJPu5t+eWA/ycetzYAO5IOMcWAQ==",
      "dev": true,
      "license": "MIT",
      "peer": true,
      "bin": {
        "lz-string": "bin/bin.js"
      }
    },
    "node_modules/magic-string": {
      "version": "0.30.21",
      "resolved": "https://registry.npmjs.org/magic-string/-/magic-string-0.30.21.tgz",
      "integrity": "sha512-vd2F4YUyEXKGcLHoq+TEyCjxueSeHnFxyyjNp80yg0XV4vUhnDer/lvvlqM/arB5bXQN5K2/3oinyCRyx8T2CQ==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@jridgewell/sourcemap-codec": "^1.5.5"
      }
    },
    "node_modules/min-indent": {
      "version": "1.0.1",
      "resolved": "https://registry.npmjs.org/min-indent/-/min-indent-1.0.1.tgz",
      "integrity": "sha512-I9jwMn07Sy/IwOj3zVkVik2JTvgpaykDZEigL6Rx6N9LbMywwUSMtxET+7lVoDLLd3O3IXwJwvuuns8UB/HeAg==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=4"
      }
    },
    "node_modules/ms": {
      "version": "2.1.3",
      "resolved": "https://registry.npmjs.org/ms/-/ms-2.1.3.tgz",
      "integrity": "sha512-6FlzubTLZG3J2a/NVCAleEhjzq5oxgHyaCU9yYXvcLsvoVaHJq/s5xXI6/XXP6tz7R9xAOtHnSO/tXtF3WRTlA==",
      "dev": true,
      "license": "MIT"
    },
    "node_modules/nanoid": {
      "version": "3.3.11",
      "resolved": "https://registry.npmjs.org/nanoid/-/nanoid-3.3.11.tgz",
      "integrity": "sha512-N8SpfPUnUp1bK+PMYW8qSWdl9U+wwNWI4QKxOYDy9JAro3WMX7p2OeVRF9v+347pnakNevPmiHhNmZ2HbFA76w==",
      "funding": [
        {
          "type": "github",
          "url": "https://github.com/sponsors/ai"
        }
      ],
      "license": "MIT",
      "bin": {
        "nanoid": "bin/nanoid.cjs"
      },
      "engines": {
        "node": "^10 || ^12 || ^13.7 || ^14 || >=15.0.1"
      }
    },
    "node_modules/next": {
      "version": "15.5.15",
      "resolved": "https://registry.npmjs.org/next/-/next-15.5.15.tgz",
      "integrity": "sha512-VSqCrJwtLVGwAVE0Sb/yikrQfkwkZW9p+lL/J4+xe+G3ZA+QnWPqgcfH1tDUEuk9y+pthzzVFp4L/U8JerMfMQ==",
      "license": "MIT",
      "dependencies": {
        "@next/env": "15.5.15",
        "@swc/helpers": "0.5.15",
        "caniuse-lite": "^1.0.30001579",
        "postcss": "8.4.31",
        "styled-jsx": "5.1.6"
      },
      "bin": {
        "next": "dist/bin/next"
      },
      "engines": {
        "node": "^18.18.0 || ^19.8.0 || >= 20.0.0"
      },
      "optionalDependencies": {
        "@next/swc-darwin-arm64": "15.5.15",
        "@next/swc-darwin-x64": "15.5.15",
        "@next/swc-linux-arm64-gnu": "15.5.15",
        "@next/swc-linux-arm64-musl": "15.5.15",
        "@next/swc-linux-x64-gnu": "15.5.15",
        "@next/swc-linux-x64-musl": "15.5.15",
        "@next/swc-win32-arm64-msvc": "15.5.15",
        "@next/swc-win32-x64-msvc": "15.5.15",
        "sharp": "^0.34.3"
      },
      "peerDependencies": {
        "@opentelemetry/api": "^1.1.0",
        "@playwright/test": "^1.51.1",
        "babel-plugin-react-compiler": "*",
        "react": "^18.2.0 || 19.0.0-rc-de68d2f4-20241204 || ^19.0.0",
        "react-dom": "^18.2.0 || 19.0.0-rc-de68d2f4-20241204 || ^19.0.0",
        "sass": "^1.3.0"
      },
      "peerDependenciesMeta": {
        "@opentelemetry/api": {
          "optional": true
        },
        "@playwright/test": {
          "optional": true
        },
        "babel-plugin-react-compiler": {
          "optional": true
        },
        "sass": {
          "optional": true
        }
      }
    },
    "node_modules/nwsapi": {
      "version": "2.2.23",
      "resolved": "https://registry.npmjs.org/nwsapi/-/nwsapi-2.2.23.tgz",
      "integrity": "sha512-7wfH4sLbt4M0gCDzGE6vzQBo0bfTKjU7Sfpqy/7gs1qBfYz2vEJH6vXcBKpO3+6Yu1telwd0t9HpyOoLEQQbIQ==",
      "dev": true,
      "license": "MIT"
    },
    "node_modules/parse5": {
      "version": "7.3.0",
      "resolved": "https://registry.npmjs.org/parse5/-/parse5-7.3.0.tgz",
      "integrity": "sha512-IInvU7fabl34qmi9gY8XOVxhYyMyuH2xUNpb2q8/Y+7552KlejkRvqvD19nMoUW/uQGGbqNpA6Tufu5FL5BZgw==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "entities": "^6.0.0"
      },
      "funding": {
        "url": "https://github.com/inikulin/parse5?sponsor=1"
      }
    },
    "node_modules/pathe": {
      "version": "2.0.3",
      "resolved": "https://registry.npmjs.org/pathe/-/pathe-2.0.3.tgz",
      "integrity": "sha512-WUjGcAqP1gQacoQe+OBJsFA7Ld4DyXuUIjZ5cc75cLHvJ7dtNsTugphxIADwspS+AraAUePCKrSVtPLFj/F88w==",
      "dev": true,
      "license": "MIT"
    },
    "node_modules/pathval": {
      "version": "2.0.1",
      "resolved": "https://registry.npmjs.org/pathval/-/pathval-2.0.1.tgz",
      "integrity": "sha512-//nshmD55c46FuFw26xV/xFAaB5HF9Xdap7HJBBnrKdAd6/GxDBaNA1870O79+9ueg61cZLSVc+OaFlfmObYVQ==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">= 14.16"
      }
    },
    "node_modules/picocolors": {
      "version": "1.1.1",
      "resolved": "https://registry.npmjs.org/picocolors/-/picocolors-1.1.1.tgz",
      "integrity": "sha512-xceH2snhtb5M9liqDsmEw56le376mTZkEX/jEb/RxNFyegNul7eNslCXP9FDj/Lcu0X8KEyMceP2ntpaHrDEVA==",
      "license": "ISC"
    },
    "node_modules/picomatch": {
      "version": "4.0.4",
      "resolved": "https://registry.npmjs.org/picomatch/-/picomatch-4.0.4.tgz",
      "integrity": "sha512-QP88BAKvMam/3NxH6vj2o21R6MjxZUAd6nlwAS/pnGvN9IVLocLHxGYIzFhg6fUQ+5th6P4dv4eW9jX3DSIj7A==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=12"
      },
      "funding": {
        "url": "https://github.com/sponsors/jonschlinkert"
      }
    },
    "node_modules/postcss": {
      "version": "8.4.31",
      "resolved": "https://registry.npmjs.org/postcss/-/postcss-8.4.31.tgz",
      "integrity": "sha512-PS08Iboia9mts/2ygV3eLpY5ghnUcfLV/EXTOW1E2qYxJKGGBUtNjN76FYHnMs36RmARn41bC0AZmn+rR0OVpQ==",
      "funding": [
        {
          "type": "opencollective",
          "url": "https://opencollective.com/postcss/"
        },
        {
          "type": "tidelift",
          "url": "https://tidelift.com/funding/github/npm/postcss"
        },
        {
          "type": "github",
          "url": "https://github.com/sponsors/ai"
        }
      ],
      "license": "MIT",
      "dependencies": {
        "nanoid": "^3.3.6",
        "picocolors": "^1.0.0",
        "source-map-js": "^1.0.2"
      },
      "engines": {
        "node": "^10 || ^12 || >=14"
      }
    },
    "node_modules/pretty-format": {
      "version": "27.5.1",
      "resolved": "https://registry.npmjs.org/pretty-format/-/pretty-format-27.5.1.tgz",
      "integrity": "sha512-Qb1gy5OrP5+zDf2Bvnzdl3jsTf1qXVMazbvCoKhtKqVs4/YK4ozX4gKQJJVyNe+cajNPn0KoC0MC3FUmaHWEmQ==",
      "dev": true,
      "license": "MIT",
      "peer": true,
      "dependencies": {
        "ansi-regex": "^5.0.1",
        "ansi-styles": "^5.0.0",
        "react-is": "^17.0.1"
      },
      "engines": {
        "node": "^10.13.0 || ^12.13.0 || ^14.15.0 || >=15.0.0"
      }
    },
    "node_modules/punycode": {
      "version": "2.3.1",
      "resolved": "https://registry.npmjs.org/punycode/-/punycode-2.3.1.tgz",
      "integrity": "sha512-vYt7UD1U9Wg6138shLtLOvdAu+8DsC/ilFtEVHcH+wydcSpNE20AfSOduf6MkRFahL5FY7X1oU7nKVZFtfq8Fg==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=6"
      }
    },
    "node_modules/react": {
      "version": "19.2.5",
      "resolved": "https://registry.npmjs.org/react/-/react-19.2.5.tgz",
      "integrity": "sha512-llUJLzz1zTUBrskt2pwZgLq59AemifIftw4aB7JxOqf1HY2FDaGDxgwpAPVzHU1kdWabH7FauP4i1oEeer2WCA==",
      "license": "MIT",
      "engines": {
        "node": ">=0.10.0"
      }
    },
    "node_modules/react-dom": {
      "version": "19.2.5",
      "resolved": "https://registry.npmjs.org/react-dom/-/react-dom-19.2.5.tgz",
      "integrity": "sha512-J5bAZz+DXMMwW/wV3xzKke59Af6CHY7G4uYLN1OvBcKEsWOs4pQExj86BBKamxl/Ik5bx9whOrvBlSDfWzgSag==",
      "license": "MIT",
      "dependencies": {
        "scheduler": "^0.27.0"
      },
      "peerDependencies": {
        "react": "^19.2.5"
      }
    },
    "node_modules/react-is": {
      "version": "17.0.2",
      "resolved": "https://registry.npmjs.org/react-is/-/react-is-17.0.2.tgz",
      "integrity": "sha512-w2GsyukL62IJnlaff/nRegPQR94C/XXamvMWmSHRJ4y7Ts/4ocGRmTHvOs8PSE6pB3dWOrD/nueuU5sduBsQ4w==",
      "dev": true,
      "license": "MIT",
      "peer": true
    },
    "node_modules/redent": {
      "version": "3.0.0",
      "resolved": "https://registry.npmjs.org/redent/-/redent-3.0.0.tgz",
      "integrity": "sha512-6tDA8g98We0zd0GvVeMT9arEOnTw9qM03L9cJXaCjrip1OO764RDBLBfrB4cwzNGDj5OA5ioymC9GkizgWJDUg==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "indent-string": "^4.0.0",
        "strip-indent": "^3.0.0"
      },
      "engines": {
        "node": ">=8"
      }
    },
    "node_modules/rollup": {
      "version": "4.60.1",
      "resolved": "https://registry.npmjs.org/rollup/-/rollup-4.60.1.tgz",
      "integrity": "sha512-VmtB2rFU/GroZ4oL8+ZqXgSA38O6GR8KSIvWmEFv63pQ0G6KaBH9s07PO8XTXP4vI+3UJUEypOfjkGfmSBBR0w==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@types/estree": "1.0.8"
      },
      "bin": {
        "rollup": "dist/bin/rollup"
      },
      "engines": {
        "node": ">=18.0.0",
        "npm": ">=8.0.0"
      },
      "optionalDependencies": {
        "@rollup/rollup-android-arm-eabi": "4.60.1",
        "@rollup/rollup-android-arm64": "4.60.1",
        "@rollup/rollup-darwin-arm64": "4.60.1",
        "@rollup/rollup-darwin-x64": "4.60.1",
        "@rollup/rollup-freebsd-arm64": "4.60.1",
        "@rollup/rollup-freebsd-x64": "4.60.1",
        "@rollup/rollup-linux-arm-gnueabihf": "4.60.1",
        "@rollup/rollup-linux-arm-musleabihf": "4.60.1",
        "@rollup/rollup-linux-arm64-gnu": "4.60.1",
        "@rollup/rollup-linux-arm64-musl": "4.60.1",
        "@rollup/rollup-linux-loong64-gnu": "4.60.1",
        "@rollup/rollup-linux-loong64-musl": "4.60.1",
        "@rollup/rollup-linux-ppc64-gnu": "4.60.1",
        "@rollup/rollup-linux-ppc64-musl": "4.60.1",
        "@rollup/rollup-linux-riscv64-gnu": "4.60.1",
        "@rollup/rollup-linux-riscv64-musl": "4.60.1",
        "@rollup/rollup-linux-s390x-gnu": "4.60.1",
        "@rollup/rollup-linux-x64-gnu": "4.60.1",
        "@rollup/rollup-linux-x64-musl": "4.60.1",
        "@rollup/rollup-openbsd-x64": "4.60.1",
        "@rollup/rollup-openharmony-arm64": "4.60.1",
        "@rollup/rollup-win32-arm64-msvc": "4.60.1",
        "@rollup/rollup-win32-ia32-msvc": "4.60.1",
        "@rollup/rollup-win32-x64-gnu": "4.60.1",
        "@rollup/rollup-win32-x64-msvc": "4.60.1",
        "fsevents": "~2.3.2"
      }
    },
    "node_modules/rrweb-cssom": {
      "version": "0.8.0",
      "resolved": "https://registry.npmjs.org/rrweb-cssom/-/rrweb-cssom-0.8.0.tgz",
      "integrity": "sha512-guoltQEx+9aMf2gDZ0s62EcV8lsXR+0w8915TC3ITdn2YueuNjdAYh/levpU9nFaoChh9RUS5ZdQMrKfVEN9tw==",
      "dev": true,
      "license": "MIT"
    },
    "node_modules/safer-buffer": {
      "version": "2.1.2",
      "resolved": "https://registry.npmjs.org/safer-buffer/-/safer-buffer-2.1.2.tgz",
      "integrity": "sha512-YZo3K82SD7Riyi0E1EQPojLz7kpepnSQI9IyPbHHg1XXXevb5dJI7tpyN2ADxGcQbHG7vcyRHk0cbwqcQriUtg==",
      "dev": true,
      "license": "MIT"
    },
    "node_modules/saxes": {
      "version": "6.0.0",
      "resolved": "https://registry.npmjs.org/saxes/-/saxes-6.0.0.tgz",
      "integrity": "sha512-xAg7SOnEhrm5zI3puOOKyy1OMcMlIJZYNJY7xLBwSze0UjhPLnWfj2GF2EpT0jmzaJKIWKHLsaSSajf35bcYnA==",
      "dev": true,
      "license": "ISC",
      "dependencies": {
        "xmlchars": "^2.2.0"
      },
      "engines": {
        "node": ">=v12.22.7"
      }
    },
    "node_modules/scheduler": {
      "version": "0.27.0",
      "resolved": "https://registry.npmjs.org/scheduler/-/scheduler-0.27.0.tgz",
      "integrity": "sha512-eNv+WrVbKu1f3vbYJT/xtiF5syA5HPIMtf9IgY/nKg0sWqzAUEvqY/xm7OcZc/qafLx/iO9FgOmeSAp4v5ti/Q==",
      "license": "MIT"
    },
    "node_modules/semver": {
      "version": "7.7.4",
      "resolved": "https://registry.npmjs.org/semver/-/semver-7.7.4.tgz",
      "integrity": "sha512-vFKC2IEtQnVhpT78h1Yp8wzwrf8CM+MzKMHGJZfBtzhZNycRFnXsHk6E5TxIkkMsgNS7mdX3AGB7x2QM2di4lA==",
      "license": "ISC",
      "optional": true,
      "bin": {
        "semver": "bin/semver.js"
      },
      "engines": {
        "node": ">=10"
      }
    },
    "node_modules/sharp": {
      "version": "0.34.5",
      "resolved": "https://registry.npmjs.org/sharp/-/sharp-0.34.5.tgz",
      "integrity": "sha512-Ou9I5Ft9WNcCbXrU9cMgPBcCK8LiwLqcbywW3t4oDV37n1pzpuNLsYiAV8eODnjbtQlSDwZ2cUEeQz4E54Hltg==",
      "hasInstallScript": true,
      "license": "Apache-2.0",
      "optional": true,
      "dependencies": {
        "@img/colour": "^1.0.0",
        "detect-libc": "^2.1.2",
        "semver": "^7.7.3"
      },
      "engines": {
        "node": "^18.17.0 || ^20.3.0 || >=21.0.0"
      },
      "funding": {
        "url": "https://opencollective.com/libvips"
      },
      "optionalDependencies": {
        "@img/sharp-darwin-arm64": "0.34.5",
        "@img/sharp-darwin-x64": "0.34.5",
        "@img/sharp-libvips-darwin-arm64": "1.2.4",
        "@img/sharp-libvips-darwin-x64": "1.2.4",
        "@img/sharp-libvips-linux-arm": "1.2.4",
        "@img/sharp-libvips-linux-arm64": "1.2.4",
        "@img/sharp-libvips-linux-ppc64": "1.2.4",
        "@img/sharp-libvips-linux-riscv64": "1.2.4",
        "@img/sharp-libvips-linux-s390x": "1.2.4",
        "@img/sharp-libvips-linux-x64": "1.2.4",
        "@img/sharp-libvips-linuxmusl-arm64": "1.2.4",
        "@img/sharp-libvips-linuxmusl-x64": "1.2.4",
        "@img/sharp-linux-arm": "0.34.5",
        "@img/sharp-linux-arm64": "0.34.5",
        "@img/sharp-linux-ppc64": "0.34.5",
        "@img/sharp-linux-riscv64": "0.34.5",
        "@img/sharp-linux-s390x": "0.34.5",
        "@img/sharp-linux-x64": "0.34.5",
        "@img/sharp-linuxmusl-arm64": "0.34.5",
        "@img/sharp-linuxmusl-x64": "0.34.5",
        "@img/sharp-wasm32": "0.34.5",
        "@img/sharp-win32-arm64": "0.34.5",
        "@img/sharp-win32-ia32": "0.34.5",
        "@img/sharp-win32-x64": "0.34.5"
      }
    },
    "node_modules/siginfo": {
      "version": "2.0.0",
      "resolved": "https://registry.npmjs.org/siginfo/-/siginfo-2.0.0.tgz",
      "integrity": "sha512-ybx0WO1/8bSBLEWXZvEd7gMW3Sn3JFlW3TvX1nREbDLRNQNaeNN8WK0meBwPdAaOI7TtRRRJn/Es1zhrrCHu7g==",
      "dev": true,
      "license": "ISC"
    },
    "node_modules/source-map-js": {
      "version": "1.2.1",
      "resolved": "https://registry.npmjs.org/source-map-js/-/source-map-js-1.2.1.tgz",
      "integrity": "sha512-UXWMKhLOwVKb728IUtQPXxfYU+usdybtUrK/8uGE8CQMvrhOpwvzDBwj0QhSL7MQc7vIsISBG8VQ8+IDQxpfQA==",
      "license": "BSD-3-Clause",
      "engines": {
        "node": ">=0.10.0"
      }
    },
    "node_modules/stackback": {
      "version": "0.0.2",
      "resolved": "https://registry.npmjs.org/stackback/-/stackback-0.0.2.tgz",
      "integrity": "sha512-1XMJE5fQo1jGH6Y/7ebnwPOBEkIEnT4QF32d5R1+VXdXveM0IBMJt8zfaxX1P3QhVwrYe+576+jkANtSS2mBbw==",
      "dev": true,
      "license": "MIT"
    },
    "node_modules/std-env": {
      "version": "3.10.0",
      "resolved": "https://registry.npmjs.org/std-env/-/std-env-3.10.0.tgz",
      "integrity": "sha512-5GS12FdOZNliM5mAOxFRg7Ir0pWz8MdpYm6AY6VPkGpbA7ZzmbzNcBJQ0GPvvyWgcY7QAhCgf9Uy89I03faLkg==",
      "dev": true,
      "license": "MIT"
    },
    "node_modules/strip-indent": {
      "version": "3.0.0",
      "resolved": "https://registry.npmjs.org/strip-indent/-/strip-indent-3.0.0.tgz",
      "integrity": "sha512-laJTa3Jb+VQpaC6DseHhF7dXVqHTfJPCRDaEbid/drOhgitgYku/letMUqOXFoWV0zIIUbjpdH2t+tYj4bQMRQ==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "min-indent": "^1.0.0"
      },
      "engines": {
        "node": ">=8"
      }
    },
    "node_modules/strip-literal": {
      "version": "3.1.0",
      "resolved": "https://registry.npmjs.org/strip-literal/-/strip-literal-3.1.0.tgz",
      "integrity": "sha512-8r3mkIM/2+PpjHoOtiAW8Rg3jJLHaV7xPwG+YRGrv6FP0wwk/toTpATxWYOW0BKdWwl82VT2tFYi5DlROa0Mxg==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "js-tokens": "^9.0.1"
      },
      "funding": {
        "url": "https://github.com/sponsors/antfu"
      }
    },
    "node_modules/strip-literal/node_modules/js-tokens": {
      "version": "9.0.1",
      "resolved": "https://registry.npmjs.org/js-tokens/-/js-tokens-9.0.1.tgz",
      "integrity": "sha512-mxa9E9ITFOt0ban3j6L5MpjwegGz6lBQmM1IJkWeBZGcMxto50+eWdjC/52xDbS2vy0k7vIMK0Fe2wfL9OQSpQ==",
      "dev": true,
      "license": "MIT"
    },
    "node_modules/styled-jsx": {
      "version": "5.1.6",
      "resolved": "https://registry.npmjs.org/styled-jsx/-/styled-jsx-5.1.6.tgz",
      "integrity": "sha512-qSVyDTeMotdvQYoHWLNGwRFJHC+i+ZvdBRYosOFgC+Wg1vx4frN2/RG/NA7SYqqvKNLf39P2LSRA2pu6n0XYZA==",
      "license": "MIT",
      "dependencies": {
        "client-only": "0.0.1"
      },
      "engines": {
        "node": ">= 12.0.0"
      },
      "peerDependencies": {
        "react": ">= 16.8.0 || 17.x.x || ^18.0.0-0 || ^19.0.0-0"
      },
      "peerDependenciesMeta": {
        "@babel/core": {
          "optional": true
        },
        "babel-plugin-macros": {
          "optional": true
        }
      }
    },
    "node_modules/symbol-tree": {
      "version": "3.2.4",
      "resolved": "https://registry.npmjs.org/symbol-tree/-/symbol-tree-3.2.4.tgz",
      "integrity": "sha512-9QNk5KwDF+Bvz+PyObkmSYjI5ksVUYtjW7AU22r2NKcfLJcXp96hkDWU3+XndOsUb+AQ9QhfzfCT2O+CNWT5Tw==",
      "dev": true,
      "license": "MIT"
    },
    "node_modules/tinybench": {
      "version": "2.9.0",
      "resolved": "https://registry.npmjs.org/tinybench/-/tinybench-2.9.0.tgz",
      "integrity": "sha512-0+DUvqWMValLmha6lr4kD8iAMK1HzV0/aKnCtWb9v9641TnP/MFb7Pc2bxoxQjTXAErryXVgUOfv2YqNllqGeg==",
      "dev": true,
      "license": "MIT"
    },
    "node_modules/tinyexec": {
      "version": "0.3.2",
      "resolved": "https://registry.npmjs.org/tinyexec/-/tinyexec-0.3.2.tgz",
      "integrity": "sha512-KQQR9yN7R5+OSwaK0XQoj22pwHoTlgYqmUscPYoknOoWCWfj/5/ABTMRi69FrKU5ffPVh5QcFikpWJI/P1ocHA==",
      "dev": true,
      "license": "MIT"
    },
    "node_modules/tinyglobby": {
      "version": "0.2.16",
      "resolved": "https://registry.npmjs.org/tinyglobby/-/tinyglobby-0.2.16.tgz",
      "integrity": "sha512-pn99VhoACYR8nFHhxqix+uvsbXineAasWm5ojXoN8xEwK5Kd3/TrhNn1wByuD52UxWRLy8pu+kRMniEi6Eq9Zg==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "fdir": "^6.5.0",
        "picomatch": "^4.0.4"
      },
      "engines": {
        "node": ">=12.0.0"
      },
      "funding": {
        "url": "https://github.com/sponsors/SuperchupuDev"
      }
    },
    "node_modules/tinypool": {
      "version": "1.1.1",
      "resolved": "https://registry.npmjs.org/tinypool/-/tinypool-1.1.1.tgz",
      "integrity": "sha512-Zba82s87IFq9A9XmjiX5uZA/ARWDrB03OHlq+Vw1fSdt0I+4/Kutwy8BP4Y/y/aORMo61FQ0vIb5j44vSo5Pkg==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": "^18.0.0 || >=20.0.0"
      }
    },
    "node_modules/tinyrainbow": {
      "version": "2.0.0",
      "resolved": "https://registry.npmjs.org/tinyrainbow/-/tinyrainbow-2.0.0.tgz",
      "integrity": "sha512-op4nsTR47R6p0vMUUoYl/a+ljLFVtlfaXkLQmqfLR1qHma1h/ysYk4hEXZ880bf2CYgTskvTa/e196Vd5dDQXw==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=14.0.0"
      }
    },
    "node_modules/tinyspy": {
      "version": "4.0.4",
      "resolved": "https://registry.npmjs.org/tinyspy/-/tinyspy-4.0.4.tgz",
      "integrity": "sha512-azl+t0z7pw/z958Gy9svOTuzqIk6xq+NSheJzn5MMWtWTFywIacg2wUlzKFGtt3cthx0r2SxMK0yzJOR0IES7Q==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=14.0.0"
      }
    },
    "node_modules/tldts": {
      "version": "6.1.86",
      "resolved": "https://registry.npmjs.org/tldts/-/tldts-6.1.86.tgz",
      "integrity": "sha512-WMi/OQ2axVTf/ykqCQgXiIct+mSQDFdH2fkwhPwgEwvJ1kSzZRiinb0zF2Xb8u4+OqPChmyI6MEu4EezNJz+FQ==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "tldts-core": "^6.1.86"
      },
      "bin": {
        "tldts": "bin/cli.js"
      }
    },
    "node_modules/tldts-core": {
      "version": "6.1.86",
      "resolved": "https://registry.npmjs.org/tldts-core/-/tldts-core-6.1.86.tgz",
      "integrity": "sha512-Je6p7pkk+KMzMv2XXKmAE3McmolOQFdxkKw0R8EYNr7sELW46JqnNeTX8ybPiQgvg1ymCoF8LXs5fzFaZvJPTA==",
      "dev": true,
      "license": "MIT"
    },
    "node_modules/tough-cookie": {
      "version": "5.1.2",
      "resolved": "https://registry.npmjs.org/tough-cookie/-/tough-cookie-5.1.2.tgz",
      "integrity": "sha512-FVDYdxtnj0G6Qm/DhNPSb8Ju59ULcup3tuJxkFb5K8Bv2pUXILbf0xZWU8PX8Ov19OXljbUyveOFwRMwkXzO+A==",
      "dev": true,
      "license": "BSD-3-Clause",
      "dependencies": {
        "tldts": "^6.1.32"
      },
      "engines": {
        "node": ">=16"
      }
    },
    "node_modules/tr46": {
      "version": "5.1.1",
      "resolved": "https://registry.npmjs.org/tr46/-/tr46-5.1.1.tgz",
      "integrity": "sha512-hdF5ZgjTqgAntKkklYw0R03MG2x/bSzTtkxmIRw/sTNV8YXsCJ1tfLAX23lhxhHJlEf3CRCOCGGWw3vI3GaSPw==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "punycode": "^2.3.1"
      },
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/tslib": {
      "version": "2.8.1",
      "resolved": "https://registry.npmjs.org/tslib/-/tslib-2.8.1.tgz",
      "integrity": "sha512-oJFu94HQb+KVduSUQL7wnpmqnfmLsOA/nAh6b6EH0wCEoK0/mPeXU6c3wKDV83MkOuHPRHtSXKKU99IBazS/2w==",
      "license": "0BSD"
    },
    "node_modules/typescript": {
      "version": "5.9.3",
      "resolved": "https://registry.npmjs.org/typescript/-/typescript-5.9.3.tgz",
      "integrity": "sha512-jl1vZzPDinLr9eUt3J/t7V6FgNEw9QjvBPdysz9KfQDD41fQrC2Y4vKQdiaUpFT4bXlb1RHhLpp8wtm6M5TgSw==",
      "dev": true,
      "license": "Apache-2.0",
      "bin": {
        "tsc": "bin/tsc",
        "tsserver": "bin/tsserver"
      },
      "engines": {
        "node": ">=14.17"
      }
    },
    "node_modules/undici-types": {
      "version": "6.21.0",
      "resolved": "https://registry.npmjs.org/undici-types/-/undici-types-6.21.0.tgz",
      "integrity": "sha512-iwDZqg0QAGrg9Rav5H4n0M64c3mkR59cJ6wQp+7C4nI0gsmExaedaYLNO44eT4AtBBwjbTiGPMlt2Md0T9H9JQ==",
      "dev": true,
      "license": "MIT"
    },
    "node_modules/vite": {
      "version": "6.4.2",
      "resolved": "https://registry.npmjs.org/vite/-/vite-6.4.2.tgz",
      "integrity": "sha512-2N/55r4JDJ4gdrCvGgINMy+HH3iRpNIz8K6SFwVsA+JbQScLiC+clmAxBgwiSPgcG9U15QmvqCGWzMbqda5zGQ==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "esbuild": "^0.25.0",
        "fdir": "^6.4.4",
        "picomatch": "^4.0.2",
        "postcss": "^8.5.3",
        "rollup": "^4.34.9",
        "tinyglobby": "^0.2.13"
      },
      "bin": {
        "vite": "bin/vite.js"
      },
      "engines": {
        "node": "^18.0.0 || ^20.0.0 || >=22.0.0"
      },
      "funding": {
        "url": "https://github.com/vitejs/vite?sponsor=1"
      },
      "optionalDependencies": {
        "fsevents": "~2.3.3"
      },
      "peerDependencies": {
        "@types/node": "^18.0.0 || ^20.0.0 || >=22.0.0",
        "jiti": ">=1.21.0",
        "less": "*",
        "lightningcss": "^1.21.0",
        "sass": "*",
        "sass-embedded": "*",
        "stylus": "*",
        "sugarss": "*",
        "terser": "^5.16.0",
        "tsx": "^4.8.1",
        "yaml": "^2.4.2"
      },
      "peerDependenciesMeta": {
        "@types/node": {
          "optional": true
        },
        "jiti": {
          "optional": true
        },
        "less": {
          "optional": true
        },
        "lightningcss": {
          "optional": true
        },
        "sass": {
          "optional": true
        },
        "sass-embedded": {
          "optional": true
        },
        "stylus": {
          "optional": true
        },
        "sugarss": {
          "optional": true
        },
        "terser": {
          "optional": true
        },
        "tsx": {
          "optional": true
        },
        "yaml": {
          "optional": true
        }
      }
    },
    "node_modules/vite-node": {
      "version": "3.2.4",
      "resolved": "https://registry.npmjs.org/vite-node/-/vite-node-3.2.4.tgz",
      "integrity": "sha512-EbKSKh+bh1E1IFxeO0pg1n4dvoOTt0UDiXMd/qn++r98+jPO1xtJilvXldeuQ8giIB5IkpjCgMleHMNEsGH6pg==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "cac": "^6.7.14",
        "debug": "^4.4.1",
        "es-module-lexer": "^1.7.0",
        "pathe": "^2.0.3",
        "vite": "^5.0.0 || ^6.0.0 || ^7.0.0-0"
      },
      "bin": {
        "vite-node": "vite-node.mjs"
      },
      "engines": {
        "node": "^18.0.0 || ^20.0.0 || >=22.0.0"
      },
      "funding": {
        "url": "https://opencollective.com/vitest"
      }
    },
    "node_modules/vite/node_modules/postcss": {
      "version": "8.5.9",
      "resolved": "https://registry.npmjs.org/postcss/-/postcss-8.5.9.tgz",
      "integrity": "sha512-7a70Nsot+EMX9fFU3064K/kdHWZqGVY+BADLyXc8Dfv+mTLLVl6JzJpPaCZ2kQL9gIJvKXSLMHhqdRRjwQeFtw==",
      "dev": true,
      "funding": [
        {
          "type": "opencollective",
          "url": "https://opencollective.com/postcss/"
        },
        {
          "type": "tidelift",
          "url": "https://tidelift.com/funding/github/npm/postcss"
        },
        {
          "type": "github",
          "url": "https://github.com/sponsors/ai"
        }
      ],
      "license": "MIT",
      "dependencies": {
        "nanoid": "^3.3.11",
        "picocolors": "^1.1.1",
        "source-map-js": "^1.2.1"
      },
      "engines": {
        "node": "^10 || ^12 || >=14"
      }
    },
    "node_modules/vitest": {
      "version": "3.2.4",
      "resolved": "https://registry.npmjs.org/vitest/-/vitest-3.2.4.tgz",
      "integrity": "sha512-LUCP5ev3GURDysTWiP47wRRUpLKMOfPh+yKTx3kVIEiu5KOMeqzpnYNsKyOoVrULivR8tLcks4+lga33Whn90A==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@types/chai": "^5.2.2",
        "@vitest/expect": "3.2.4",
        "@vitest/mocker": "3.2.4",
        "@vitest/pretty-format": "^3.2.4",
        "@vitest/runner": "3.2.4",
        "@vitest/snapshot": "3.2.4",
        "@vitest/spy": "3.2.4",
        "@vitest/utils": "3.2.4",
        "chai": "^5.2.0",
        "debug": "^4.4.1",
        "expect-type": "^1.2.1",
        "magic-string": "^0.30.17",
        "pathe": "^2.0.3",
        "picomatch": "^4.0.2",
        "std-env": "^3.9.0",
        "tinybench": "^2.9.0",
        "tinyexec": "^0.3.2",
        "tinyglobby": "^0.2.14",
        "tinypool": "^1.1.1",
        "tinyrainbow": "^2.0.0",
        "vite": "^5.0.0 || ^6.0.0 || ^7.0.0-0",
        "vite-node": "3.2.4",
        "why-is-node-running": "^2.3.0"
      },
      "bin": {
        "vitest": "vitest.mjs"
      },
      "engines": {
        "node": "^18.0.0 || ^20.0.0 || >=22.0.0"
      },
      "funding": {
        "url": "https://opencollective.com/vitest"
      },
      "peerDependencies": {
        "@edge-runtime/vm": "*",
        "@types/debug": "^4.1.12",
        "@types/node": "^18.0.0 || ^20.0.0 || >=22.0.0",
        "@vitest/browser": "3.2.4",
        "@vitest/ui": "3.2.4",
        "happy-dom": "*",
        "jsdom": "*"
      },
      "peerDependenciesMeta": {
        "@edge-runtime/vm": {
          "optional": true
        },
        "@types/debug": {
          "optional": true
        },
        "@types/node": {
          "optional": true
        },
        "@vitest/browser": {
          "optional": true
        },
        "@vitest/ui": {
          "optional": true
        },
        "happy-dom": {
          "optional": true
        },
        "jsdom": {
          "optional": true
        }
      }
    },
    "node_modules/w3c-xmlserializer": {
      "version": "5.0.0",
      "resolved": "https://registry.npmjs.org/w3c-xmlserializer/-/w3c-xmlserializer-5.0.0.tgz",
      "integrity": "sha512-o8qghlI8NZHU1lLPrpi2+Uq7abh4GGPpYANlalzWxyWteJOCsr/P+oPBA49TOLu5FTZO4d3F9MnWJfiMo4BkmA==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "xml-name-validator": "^5.0.0"
      },
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/webidl-conversions": {
      "version": "7.0.0",
      "resolved": "https://registry.npmjs.org/webidl-conversions/-/webidl-conversions-7.0.0.tgz",
      "integrity": "sha512-VwddBukDzu71offAQR975unBIGqfKZpM+8ZX6ySk8nYhVoo5CYaZyzt3YBvYtRtO+aoGlqxPg/B87NGVZ/fu6g==",
      "dev": true,
      "license": "BSD-2-Clause",
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/whatwg-encoding": {
      "version": "3.1.1",
      "resolved": "https://registry.npmjs.org/whatwg-encoding/-/whatwg-encoding-3.1.1.tgz",
      "integrity": "sha512-6qN4hJdMwfYBtE3YBTTHhoeuUrDBPZmbQaxWAqSALV/MeEnR5z1xd8UKud2RAkFoPkmB+hli1TZSnyi84xz1vQ==",
      "deprecated": "Use @exodus/bytes instead for a more spec-conformant and faster implementation",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "iconv-lite": "0.6.3"
      },
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/whatwg-mimetype": {
      "version": "4.0.0",
      "resolved": "https://registry.npmjs.org/whatwg-mimetype/-/whatwg-mimetype-4.0.0.tgz",
      "integrity": "sha512-QaKxh0eNIi2mE9p2vEdzfagOKHCcj1pJ56EEHGQOVxp8r9/iszLUUV7v89x9O1p/T+NlTM5W7jW6+cz4Fq1YVg==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/whatwg-url": {
      "version": "14.2.0",
      "resolved": "https://registry.npmjs.org/whatwg-url/-/whatwg-url-14.2.0.tgz",
      "integrity": "sha512-De72GdQZzNTUBBChsXueQUnPKDkg/5A5zp7pFDuQAj5UFoENpiACU0wlCvzpAGnTkj++ihpKwKyYewn/XNUbKw==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "tr46": "^5.1.0",
        "webidl-conversions": "^7.0.0"
      },
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/why-is-node-running": {
      "version": "2.3.0",
      "resolved": "https://registry.npmjs.org/why-is-node-running/-/why-is-node-running-2.3.0.tgz",
      "integrity": "sha512-hUrmaWBdVDcxvYqnyh09zunKzROWjbZTiNy8dBEjkS7ehEDQibXJ7XvlmtbwuTclUiIyN+CyXQD4Vmko8fNm8w==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "siginfo": "^2.0.0",
        "stackback": "0.0.2"
      },
      "bin": {
        "why-is-node-running": "cli.js"
      },
      "engines": {
        "node": ">=8"
      }
    },
    "node_modules/ws": {
      "version": "8.20.0",
      "resolved": "https://registry.npmjs.org/ws/-/ws-8.20.0.tgz",
      "integrity": "sha512-sAt8BhgNbzCtgGbt2OxmpuryO63ZoDk/sqaB/znQm94T4fCEsy/yV+7CdC1kJhOU9lboAEU7R3kquuycDoibVA==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=10.0.0"
      },
      "peerDependencies": {
        "bufferutil": "^4.0.1",
        "utf-8-validate": ">=5.0.2"
      },
      "peerDependenciesMeta": {
        "bufferutil": {
          "optional": true
        },
        "utf-8-validate": {
          "optional": true
        }
      }
    },
    "node_modules/xml-name-validator": {
      "version": "5.0.0",
      "resolved": "https://registry.npmjs.org/xml-name-validator/-/xml-name-validator-5.0.0.tgz",
      "integrity": "sha512-EvGK8EJ3DhaHfbRlETOWAS5pO9MZITeauHKJyb8wyajUfQUenkIg2MvLDTZ4T/TgIcm3HU0TFBgWWboAZ30UHg==",
      "dev": true,
      "license": "Apache-2.0",
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/xmlchars": {
      "version": "2.2.0",
      "resolved": "https://registry.npmjs.org/xmlchars/-/xmlchars-2.2.0.tgz",
      "integrity": "sha512-JZnDKK8B0RCDw84FNdDAIpZK+JuJw+s7Lz8nksI7SIuU3UXJJslUthsi+uWBUYOwPFwW7W7PRLRfUKpxjtjFCw==",
      "dev": true,
      "license": "MIT"
    }
  }
}

```

## [155] ui/tests/app-shell.test.tsx

```tsx
// FILE: ui/tests/app-shell.test.tsx
// FULL: c:\Projetos\teste-banco-c4\ui\tests\app-shell.test.tsx
// SIZE: 1414 bytes
// MTIME: 2026-04-09T13:53:51.417265
// NOTE: Concatenated snapshot for review
import React from "react";
import { render, screen } from "@testing-library/react";
import { beforeEach, describe, expect, it, vi } from "vitest";

import { AppShell } from "@/components/app-shell";

vi.mock("next/link", () => ({
  default: ({ children, href, ...rest }: React.AnchorHTMLAttributes<HTMLAnchorElement>) => (
    <a href={href} {...rest}>
      {children}
    </a>
  ),
}));

describe("AppShell", () => {
  beforeEach(() => {
    window.localStorage.setItem(
      "teste-banco-c4.session",
      JSON.stringify({
        id: "operador-seed",
        nome: "Operador Seed",
        email: "operador@local",
        perfil: "OPERADOR",
      }),
    );
  });

  it("renderiza layout base com header, menu e conteudo", () => {
    render(
      <AppShell>
        <div data-testid="inner-content">Conteudo</div>
      </AppShell>,
    );

    expect(screen.getByTestId("app-shell")).toBeInTheDocument();
    expect(screen.getByTestId("app-shell-header")).toBeInTheDocument();
    expect(screen.getByTestId("app-shell-nav")).toBeInTheDocument();
    expect(screen.getByTestId("app-shell-content")).toBeInTheDocument();
    expect(screen.getByTestId("nav-dashboard")).toBeInTheDocument();
    expect(screen.getByTestId("nav-lancamentos")).toBeInTheDocument();
    expect(screen.getByTestId("nav-tipos")).toBeInTheDocument();
    expect(screen.getByTestId("inner-content")).toBeInTheDocument();
  });
});

```

## [156] ui/tests/auth-guard.test.tsx

```tsx
// FILE: ui/tests/auth-guard.test.tsx
// FULL: c:\Projetos\teste-banco-c4\ui\tests\auth-guard.test.tsx
// SIZE: 1343 bytes
// MTIME: 2026-04-09T14:38:23.469046
// NOTE: Concatenated snapshot for review
import React from "react";
import { render, screen, waitFor } from "@testing-library/react";
import { beforeEach, describe, expect, it, vi } from "vitest";

import { AuthGuard } from "@/components/auth-guard";

const replaceMock = vi.fn();
const routerMock = {
  push: vi.fn(),
  replace: replaceMock,
};

vi.mock("next/navigation", () => ({
  useRouter: () => routerMock,
}));

describe("AuthGuard", () => {
  beforeEach(() => {
    window.localStorage.clear();
    vi.restoreAllMocks();
    replaceMock.mockReset();
  });

  it("redireciona usuario nao autenticado", async () => {
    render(
      <AuthGuard>
        <div>Conteudo protegido</div>
      </AuthGuard>,
    );

    await waitFor(() => {
      expect(replaceMock).toHaveBeenCalledWith("/login");
    });
    expect(screen.getByTestId("auth-guard-redirecting")).toBeInTheDocument();
  });

  it("renderiza conteudo quando ha sessao", async () => {
    window.localStorage.setItem(
      "teste-banco-c4.session",
      JSON.stringify({
        id: "dono-seed",
        nome: "Dono Seed",
        email: "dono@local",
        perfil: "DONO",
      }),
    );

    render(
      <AuthGuard>
        <div data-testid="protected-content">Conteudo protegido</div>
      </AuthGuard>,
    );

    expect(await screen.findByTestId("protected-content")).toBeInTheDocument();
  });
});

```

## [157] ui/tests/dashboard-screen.test.tsx

```tsx
// FILE: ui/tests/dashboard-screen.test.tsx
// FULL: c:\Projetos\teste-banco-c4\ui\tests\dashboard-screen.test.tsx
// SIZE: 3363 bytes
// MTIME: 2026-04-09T14:20:42.607400
// NOTE: Concatenated snapshot for review
import React from "react";
import { fireEvent, render, screen, waitFor } from "@testing-library/react";
import { beforeEach, describe, expect, it, vi } from "vitest";

import { DashboardScreen } from "@/components/dashboard-screen";

const getDashboardResumoMock = vi.fn();

vi.mock("@/lib/backend", () => ({
  getDashboardResumo: (...args: unknown[]) => getDashboardResumoMock(...args),
}));

describe("DashboardScreen", () => {
  beforeEach(() => {
    window.localStorage.clear();
    window.localStorage.setItem(
      "teste-banco-c4.session",
      JSON.stringify({
        id: "dono-seed",
        nome: "Dono Seed",
        email: "dono@local",
        perfil: "DONO",
      }),
    );
    getDashboardResumoMock.mockReset();
    getDashboardResumoMock.mockResolvedValue({
      total_creditos: 100,
      total_debitos: 40,
      saldo: 60,
      por_filial: [
        {
          filial_id: "filial-centro",
          total_creditos: 0,
          total_debitos: 40,
          saldo: -40,
          quantidade_lancamentos: 1,
        },
        {
          filial_id: "filial-matriz",
          total_creditos: 100,
          total_debitos: 0,
          saldo: 100,
          quantidade_lancamentos: 1,
        },
      ],
    });
  });

  it("renderiza cards de totais", async () => {
    render(<DashboardScreen />);

    expect(await screen.findByTestId("dashboard-card-creditos")).toHaveTextContent("100.00");
    expect(screen.getByTestId("dashboard-card-debitos")).toHaveTextContent("40.00");
    expect(screen.getByTestId("dashboard-card-saldo")).toHaveTextContent("60.00");
  });

  it("renderiza tabela por filial", async () => {
    render(<DashboardScreen />);

    expect(await screen.findByTestId("dashboard-table")).toHaveTextContent("filial-matriz");
    expect(screen.getByTestId("dashboard-table")).toHaveTextContent("filial-centro");
  });

  it("troca o drilldown ao selecionar filial", async () => {
    render(<DashboardScreen />);

    await screen.findByTestId("dashboard-row-filial-centro");
    fireEvent.click(screen.getByTestId("dashboard-row-filial-centro"));

    expect(screen.getByTestId("dashboard-drilldown")).toHaveTextContent("filial-centro");
    expect(screen.getByTestId("dashboard-drilldown")).toHaveTextContent("-40.00");
  });

  it("mostra estado sem dados", async () => {
    getDashboardResumoMock.mockResolvedValueOnce({
      total_creditos: 100,
      total_debitos: 40,
      saldo: 60,
      por_filial: [
        {
          filial_id: "filial-centro",
          total_creditos: 0,
          total_debitos: 40,
          saldo: -40,
          quantidade_lancamentos: 1,
        },
      ],
    });
    getDashboardResumoMock.mockResolvedValueOnce({
      total_creditos: 0,
      total_debitos: 0,
      saldo: 0,
      por_filial: [],
    });
    render(<DashboardScreen />);

    fireEvent.change(screen.getByTestId("dashboard-date"), { target: { value: "2026-04-10" } });
    fireEvent.click(screen.getByTestId("dashboard-refresh"));

    expect(await screen.findByTestId("dashboard-empty")).toBeInTheDocument();
  });

  it("permite refresh manual", async () => {
    render(<DashboardScreen />);

    fireEvent.click(await screen.findByTestId("dashboard-refresh"));

    await waitFor(() => {
      expect(screen.getByTestId("dashboard-table")).toHaveTextContent("filial-matriz");
    });
  });
});

```

## [158] ui/tests/lancamentos-screen.test.tsx

```tsx
// FILE: ui/tests/lancamentos-screen.test.tsx
// FULL: c:\Projetos\teste-banco-c4\ui\tests\lancamentos-screen.test.tsx
// SIZE: 3624 bytes
// MTIME: 2026-04-09T14:20:15.632720
// NOTE: Concatenated snapshot for review
import React from "react";
import { fireEvent, render, screen, waitFor } from "@testing-library/react";
import { beforeEach, describe, expect, it, vi } from "vitest";

import { LancamentosScreen } from "@/components/lancamentos-screen";

const createLancamentoMock = vi.fn();
const listLancamentosMock = vi.fn();
const listTiposMock = vi.fn();

vi.mock("@/lib/backend", () => ({
  createLancamento: (...args: unknown[]) => createLancamentoMock(...args),
  listLancamentos: (...args: unknown[]) => listLancamentosMock(...args),
  listTipos: (...args: unknown[]) => listTiposMock(...args),
}));

describe("LancamentosScreen", () => {
  beforeEach(() => {
    window.localStorage.clear();
    window.localStorage.setItem(
      "teste-banco-c4.session",
      JSON.stringify({
        id: "operador-seed",
        nome: "Operador Seed",
        email: "operador@local",
        perfil: "OPERADOR",
      }),
    );
    createLancamentoMock.mockReset();
    listLancamentosMock.mockReset();
    listTiposMock.mockReset();
    listTiposMock.mockResolvedValue([
      { id: "tipo-credito-venda", nome: "Venda", natureza: "CREDITO", ativo: true },
    ]);
    listLancamentosMock.mockResolvedValue([]);
  });

  it("submete um lancamento valido", async () => {
    createLancamentoMock.mockResolvedValue({
      id: "lanc-1",
      business_date: "2026-04-09",
      tipo_lancamento_id: "tipo-credito-venda",
      valor: "50.00",
      descricao: "Venda teste",
      filial_id: "filial-centro",
      usuario_id: "operador-seed",
    });

    render(<LancamentosScreen />);

    await screen.findByTestId("lancamento-form");
    fireEvent.change(screen.getByTestId("lancamento-valor"), { target: { value: "50.00" } });
    fireEvent.change(screen.getByTestId("lancamento-descricao"), { target: { value: "Venda teste" } });
    fireEvent.click(screen.getByTestId("lancamento-submit"));

    expect(await screen.findByTestId("lancamento-success")).toHaveTextContent(
      "Lancamento salvo com sucesso.",
    );
  });

  it("mostra erro para payload invalido", async () => {
    createLancamentoMock.mockRejectedValue(new Error("Preencha data, tipo e valor."));
    render(<LancamentosScreen />);

    await screen.findByTestId("lancamento-form");
    fireEvent.click(screen.getByTestId("lancamento-submit"));

    expect(await screen.findByTestId("lancamento-error")).toHaveTextContent(
      "Preencha data, tipo e valor.",
    );
  });

  it("renderiza a listagem basica", async () => {
    createLancamentoMock.mockResolvedValue({
      id: "lanc-2",
      business_date: "2026-04-09",
      tipo_lancamento_id: "tipo-credito-venda",
      valor: "70.00",
      descricao: "Venda listada",
      filial_id: "filial-centro",
      usuario_id: "operador-seed",
    });
    listLancamentosMock
      .mockResolvedValueOnce([])
      .mockResolvedValueOnce([
        {
          id: "lanc-2",
          business_date: "2026-04-09",
          tipo_lancamento_id: "tipo-credito-venda",
          valor: "70.00",
          descricao: "Venda listada",
          filial_id: "filial-centro",
          usuario_id: "operador-seed",
        },
      ]);

    render(<LancamentosScreen />);

    await screen.findByTestId("lancamento-form");
    fireEvent.change(screen.getByTestId("lancamento-valor"), { target: { value: "70.00" } });
    fireEvent.change(screen.getByTestId("lancamento-descricao"), { target: { value: "Venda listada" } });
    fireEvent.click(screen.getByTestId("lancamento-submit"));

    await waitFor(() => {
      expect(screen.getByTestId("lancamentos-table")).toHaveTextContent("Venda listada");
    });
  });
});

```

## [159] ui/tests/login-form.test.tsx

```tsx
// FILE: ui/tests/login-form.test.tsx
// FULL: c:\Projetos\teste-banco-c4\ui\tests\login-form.test.tsx
// SIZE: 2072 bytes
// MTIME: 2026-04-09T14:35:42.244205
// NOTE: Concatenated snapshot for review
import React from "react";
import { fireEvent, render, screen, waitFor } from "@testing-library/react";
import { beforeEach, describe, expect, it, vi } from "vitest";

import { LoginForm } from "@/components/login-form";

const loginLocalMock = vi.fn();
const pushMock = vi.fn();

vi.mock("@/lib/mock-auth", () => ({
  loginLocal: (...args: unknown[]) => loginLocalMock(...args),
}));

vi.mock("next/navigation", () => ({
  useRouter: () => ({
    push: pushMock,
    replace: vi.fn(),
  }),
}));

describe("LoginForm", () => {
  beforeEach(() => {
    window.localStorage.clear();
    vi.restoreAllMocks();
    loginLocalMock.mockReset();
    pushMock.mockReset();
  });

  it("renderiza o formulario com data-testids essenciais", () => {
    render(<LoginForm />);

    expect(screen.getByTestId("login-form")).toBeInTheDocument();
    expect(screen.getByTestId("login-email")).toBeInTheDocument();
    expect(screen.getByTestId("login-password")).toBeInTheDocument();
    expect(screen.getByTestId("login-submit")).toBeInTheDocument();
  });

  it("valida campos obrigatorios", async () => {
    render(<LoginForm />);

    fireEvent.click(screen.getByTestId("login-submit"));

    expect(await screen.findByTestId("login-error")).toHaveTextContent("Preencha email e senha.");
  });

  it("faz login local e navega para a area autenticada", async () => {
    loginLocalMock.mockImplementation(async () => {
      window.localStorage.setItem(
        "teste-banco-c4.session",
        JSON.stringify({ email: "operador@local" }),
      );
      return { email: "operador@local" };
    });

    render(<LoginForm />);

    fireEvent.change(screen.getByTestId("login-email"), { target: { value: "operador@local" } });
    fireEvent.change(screen.getByTestId("login-password"), { target: { value: "operador123" } });
    fireEvent.click(screen.getByTestId("login-submit"));

    await waitFor(() => {
      expect(pushMock).toHaveBeenCalledWith("/dashboard");
    });
    expect(window.localStorage.getItem("teste-banco-c4.session")).toContain("operador@local");
  });
});

```

## [160] ui/tests/tipos-screen.test.tsx

```tsx
// FILE: ui/tests/tipos-screen.test.tsx
// FULL: c:\Projetos\teste-banco-c4\ui\tests\tipos-screen.test.tsx
// SIZE: 2224 bytes
// MTIME: 2026-04-09T14:20:29.061112
// NOTE: Concatenated snapshot for review
import React from "react";
import { fireEvent, render, screen, waitFor } from "@testing-library/react";
import { beforeEach, describe, expect, it, vi } from "vitest";

import { TiposScreen } from "@/components/tipos-screen";

const createTipoMock = vi.fn();
const inativarTipoMock = vi.fn();
const listTiposMock = vi.fn();

vi.mock("@/lib/backend", () => ({
  createTipo: (...args: unknown[]) => createTipoMock(...args),
  inativarTipo: (...args: unknown[]) => inativarTipoMock(...args),
  listTipos: (...args: unknown[]) => listTiposMock(...args),
}));

describe("TiposScreen", () => {
  beforeEach(() => {
    window.localStorage.clear();
    createTipoMock.mockReset();
    inativarTipoMock.mockReset();
    listTiposMock.mockReset();
    listTiposMock.mockResolvedValue([
      { id: "tipo-credito-venda", nome: "Venda", natureza: "CREDITO", ativo: true },
      { id: "tipo-debito-fornecedor", nome: "Fornecedor", natureza: "DEBITO", ativo: true },
    ]);
  });

  it("cadastra um tipo valido", async () => {
    createTipoMock.mockResolvedValue({
      id: "tipo-frete",
      nome: "Frete",
      natureza: "DEBITO",
      ativo: true,
    });
    render(<TiposScreen />);

    await screen.findByTestId("tipo-form");
    fireEvent.change(screen.getByTestId("tipo-nome"), { target: { value: "Frete" } });
    fireEvent.change(screen.getByTestId("tipo-natureza"), { target: { value: "DEBITO" } });
    fireEvent.click(screen.getByTestId("tipo-submit"));

    expect(await screen.findByTestId("tipo-success")).toHaveTextContent(
      "Tipo cadastrado com sucesso.",
    );
  });

  it("inativa um tipo existente", async () => {
    inativarTipoMock.mockResolvedValue(undefined);
    listTiposMock
      .mockResolvedValueOnce([
        { id: "tipo-credito-venda", nome: "Venda", natureza: "CREDITO", ativo: true },
      ])
      .mockResolvedValueOnce([
        { id: "tipo-credito-venda", nome: "Venda", natureza: "CREDITO", ativo: false },
      ]);
    render(<TiposScreen />);

    const button = await screen.findByTestId("tipo-inativar-tipo-credito-venda");
    fireEvent.click(button);

    await waitFor(() => {
      expect(screen.getByTestId("tipos-table")).toHaveTextContent("Inativo");
    });
  });
});

```

## [161] ui/tsconfig.json

```json
// FILE: ui/tsconfig.json
// FULL: c:\Projetos\teste-banco-c4\ui\tsconfig.json
// SIZE: 737 bytes
// MTIME: 2026-04-09T16:46:37.570292
// NOTE: Concatenated snapshot for review
{
  "compilerOptions": {
    "target": "ES2022",
    "lib": [
      "dom",
      "dom.iterable",
      "es2022"
    ],
    "allowJs": false,
    "skipLibCheck": true,
    "strict": true,
    "noEmit": true,
    "esModuleInterop": true,
    "module": "esnext",
    "moduleResolution": "bundler",
    "resolveJsonModule": true,
    "isolatedModules": true,
    "jsx": "preserve",
    "incremental": true,
    "plugins": [
      {
        "name": "next"
      }
    ],
    "paths": {
      "@/*": [
        "./*"
      ]
    }
  },
  "include": [
    "**/*.ts",
    "**/*.tsx",
    ".next-runtime/types/**/*.ts",
    ".next/types/**/*.ts",
    "next-env.d.ts",
    "next-runtime/types/**/*.ts"
  ],
  "exclude": [
    "node_modules"
  ]
}

```

## [162] ui/vitest.config.ts

```ts
// FILE: ui/vitest.config.ts
// FULL: c:\Projetos\teste-banco-c4\ui\vitest.config.ts
// SIZE: 265 bytes
// MTIME: 2026-04-09T13:50:15.783752
// NOTE: Concatenated snapshot for review
import { defineConfig } from "vitest/config";
import path from "node:path";

export default defineConfig({
  resolve: {
    alias: {
      "@": path.resolve(__dirname),
    },
  },
  test: {
    environment: "jsdom",
    setupFiles: ["./vitest.setup.ts"],
  },
});

```

## [163] ui/vitest.setup.ts

```ts
// FILE: ui/vitest.setup.ts
// FULL: c:\Projetos\teste-banco-c4\ui\vitest.setup.ts
// SIZE: 165 bytes
// MTIME: 2026-04-09T13:56:27.673518
// NOTE: Concatenated snapshot for review
import "@testing-library/jest-dom/vitest";
import { cleanup } from "@testing-library/react";
import { afterEach } from "vitest";

afterEach(() => {
  cleanup();
});

```
