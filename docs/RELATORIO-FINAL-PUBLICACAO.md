# Relatório final — publicação (FCamara / Banco Carrefour)

**Data:** 2026-04-10  
**Repositório:** entrega pública (`teste-banco-c4-entrega`).

## 1. Resíduos removidos nesta etapa

| Item | Nota |
|------|------|
| `concat_repo_all_text.py` | Script interno de concatenação; removido da raiz. |
| `repo_concat_all.md` | Snapshot massivo do repositório (havia retornado ao diretório); removido — não faz parte da entrega pública. |

Nenhum código de serviço, teste, compose ou `load-tests/` foi alterado por esta etapa.

## 2. Decisão — pasta `evidencias-carga/`

**Política:** o repositório público deve mostrar **evidência consolidada**, não dump de laboratório.

- `.gitignore` atualizado para ignorar **todo** o conteúdo de `evidencias-carga/**`, com exceções explícitas:
  - `evidencias-carga/README.md` (política e orientação);
  - `evidencias-carga/public/**` (até três resumos em Markdown).
- Criados:
  - `evidencias-carga/README.md`
  - `evidencias-carga/public/baseline-resumo.md`
  - `evidencias-carga/public/carga-principal-resumo.md`
  - `evidencias-carga/public/resiliencia-resumo.md`

Pastas do tipo `run-*`, `backlog-*`, `baseline-*` e JSONs brutos **não** devem ser versionados. Nenhum histórico bruto foi mantido no Git nesta cópia (diretório local vazio ou apenas gerado em runtime).

## 3. Ajustes documentais realizados

- `docs/RELATORIO-DE-CARGA-E-RESILIENCIA.md` — removidas referências a caminhos fixos `evidencias-carga/run-*`, `backlog-*`, `baseline-*`; narrativa aponta para `load-tests/`, resumos em `evidencias-carga/public/` e artefatos apenas locais.
- `docs/TESTE-DE-CARGA.md` — alinhado à política de `evidencias-carga/` e resumos públicos.
- `README.md` — tabela de documentação e árvore com `evidencias-carga/` + link para `docs/RELATORIO-FINAL-PUBLICACAO.md`.
- `docs/CHECKLIST-PUBLICACAO-GITHUB.md` — cláusula de `git add` esclarecida para `evidencias-carga/`.
- `docs/VALIDACAO-POS-LIMPEZA.md` — complementado com esta rodada (ver secção adicionada no final desse arquivo).

`docs/EVIDENCIAS-OPERACIONAIS-E2E.md` e `e2e/artifacts/README.md` revisados: já estavam coerentes (sem dependência de dumps de carga).

## 4. Validações executadas (nesta sessão)

| Verificação | Resultado |
|-------------|-----------|
| `docker compose config` | **OK** (YAML válido). |
| Revisão de links no `README.md` | Links para `docs/*`, `evidencias-carga/README.md`, `evidencias-carga/public/` e relatório final conferidos na edição. |
| `pytest` em `services/lancamentos` | **19 passed**. |
| `pytest` em `services/consolidado` | **8 passed**. |

**Não executado nesta sessão:** `docker compose up --build`, testes de integração na raiz, Vitest, Playwright.

## 5. Pendências remanescentes

- Rodar na máquina de submissão: `docker compose up --build`, `bootstrap_local.py`, `smoke_local.py`, `pytest tests/integration/test_services.py`, testes UI/E2E se exigidos pela banca.
- `docs/CHECKPOINT-LIMPEZA-PUBLICA.md` ainda contém vocabulário histórico de planejamento (CRP, concat, etc.): **inevitável** como arquivo de arquivo; não é índice da entrega final.

## 6. Parecer final — pronto para push público?

**Sim, com ressalva operacional:** a árvore está alinhada a uma entrega técnica madura (sem script de concat, sem snapshot, sem protagonismo de dumps). A **ressalva** é completar a validação de runtime na máquina que fará o push (compose integral, integração, E2E se necessário).

**Critério atendido:** a banca consegue entender arquitetura, execução, validação e limites via `README.md`, `docs/` e `evidencias-carga/public/` sem tropeçar em rastros de laboratório versionados.
