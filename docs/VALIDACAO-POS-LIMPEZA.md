# Validação pós-limpeza (versão pública)

**Data da limpeza:** 2026-04-10  
**Base:** [CHECKPOINT-LIMPEZA-PUBLICA.md](./CHECKPOINT-LIMPEZA-PUBLICA.md)

## O que foi removido

| Item | Motivo |
|------|--------|
| `docs/crp/**` (24 arquivos) | Documentação de processo interno; entregáveis já refletidos em docs consolidados e código |
| `docs/PROMPT-CONTEXTO-VIBECODING-INDUSTRIAL.md` | Prompt interno para assistentes |
| `docs/REPO-GOVERNANCA-CRP.md` | Governança da pasta de CRPs |
| `docs/PACOTE-CRPS-KPIS-CARGA.md` | Índice de trilha de trabalho interna |
| `repo_concat_all.md` | Snapshot concatenado do repositório |
| `concat_repo_all_text.py` | Script de geração do snapshot |
| `docs/diagrams/rendered-industrial/**` | Duplicata de `docs/diagrams/rendered/*.svg` + PNGs; sem referência em docs públicos após busca textual |

## Busca textual — `rendered-industrial`

Antes da remoção, ocorrências relevantes eram:

- `repo_concat_all.md` (removido com a limpeza)
- `docs/CHECKPOINT-LIMPEZA-PUBLICA.md` (referência histórica ao plano)
- `.gitignore` (entrada `docs/diagrams/rendered-industrial/debug/` — removida)
- Arquivos dentro da própria pasta `rendered-industrial/`

**Decisão:** removida a pasta inteira; a fonte oficial de diagramas permanece em `docs/DIAGRAMAS-RASTREAVEIS.md`, `docs/diagrams/*.mmd` e `docs/diagrams/rendered/*.svg`.

## O que foi mantido por cautela

Nada além do escopo original: não havia outros candidatos duvidosos com dependência não mapeada. Conteúdo operacional (`load-tests/`, `monitoring/`, `scripts/`, diagramas principais, código e testes) foi **preservado integralmente**.

## Ajustes documentais feitos nesta faxina

- `README.md` reescrito para banca pública (sem CRPs, sem narrativa de agente).
- `docs/TESTE-DE-CARGA.md` e `docs/RELATORIO-DE-CARGA-E-RESILIENCIA.md` — rótulos “CRP-023” / “CRP-019” neutralizados onde apareciam como nome de cenário ou stack.
- `docs/EVIDENCIAS-OPERACIONAIS-E2E.md` e `e2e/artifacts/README.md` — removido sufixo de rótulo interno no título.
- `.gitignore` — comentário e entrada exclusivas de `rendered-industrial/debug/` ajustados/removidos.
- `docs/CHECKPOINT-LIMPEZA-PUBLICA.md` — nota de status no topo apontando para este arquivo.

## Verificações já executadas nesta faxina (CI local parcial)

- `docker compose config` — **OK** (YAML válido).
- `pytest` em `services/lancamentos` — **19 passed**.
- `pytest` em `services/consolidado` — **8 passed**.

## Checklist de validação funcional (pendente ou complementar)

Reproduzir na máquina de quem publica:

1. `docker compose up --build` — serviços saudáveis.
3. `python scripts/bootstrap_local.py` e `python scripts/smoke_local.py` — sucesso com stack ativa.
4. `pytest` em `services/lancamentos` e `services/consolidado`; `pytest tests/integration/test_services.py` na raiz.
5. `cd ui && npm ci && npm test`
6. `cd e2e && npm ci && npx playwright test` (com URLs conforme ambiente).
7. Opcional: roteiros em `docs/TESTE-DE-CARGA.md` com k6 instalado.

## Riscos residuais

- **Links externos** (fora do repo) que apontavam para `docs/crp/` ou `rendered-industrial/` passam a quebrar.
- **`docs/CHECKPOINT-LIMPEZA-PUBLICA.md`** ainda menciona caminhos removidos no corpo do texto — é documento de arquivo/planejamento; leitores devem usar este arquivo para o estado atual.
- **Stack completa, integração, UI e E2E** não foram exercitados nesta sessão; concluir antes do push público.

---

## Rodada final de publicação (2026-04-10)

| Ação | Detalhe |
|------|---------|
| Removidos (raiz) | `concat_repo_all_text.py`, `repo_concat_all.md` (snapshot tinha voltado ao diretório). |
| `evidencias-carga/` | Política no `.gitignore`: ignorar dumps; versionar `README.md` e `public/*.md` (três resumos). |
| Documentação | `RELATORIO-DE-CARGA-E-RESILIENCIA.md`, `TESTE-DE-CARGA.md`, `README.md`, `CHECKLIST-PUBLICACAO-GITHUB.md` alinhados; criado `RELATORIO-FINAL-PUBLICACAO.md`. |

**Varredura textual:** ocorrências de `concat_repo`, `repo_concat`, `docs/crp/`, `CRP-`, `rendered-industrial`, etc. fora de `CHECKPOINT-LIMPEZA-PUBLICA.md` restringem-se a **menções históricas** em `VALIDACAO-POS-LIMPEZA.md` e ao próprio `RELATORIO-FINAL-PUBLICACAO.md`. O checkpoint permanece como registro do plano original (**motivo:** arquivo de arquivo; não é narrativa principal da banca).

**Validação local desta rodada:** `docker compose config` OK; pytest lancamentos 19 passed; pytest consolidado 8 passed.
