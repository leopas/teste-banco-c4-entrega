# Checkpoint — limpeza e publicação (repositório público)

**Repositório:** `teste-banco-c4-entrega`  
**Data do diagnóstico:** 2026-04-10  

**Status (2026-04-10):** a limpeza pública descrita neste plano foi **executada**. Detalhes, decisões e checklist pós-faxina estão em [VALIDACAO-POS-LIMPEZA.md](./VALIDACAO-POS-LIMPEZA.md). As seções abaixo permanecem como registro do diagnóstico original.

---

## Contexto e premissas

- Objetivo da versão pública: **demonstrar solução executável**, documentação de arquitetura/modelagem/transição/testes e ADRs, **sem expor processo interno** (CRPs, prompts de agente, snapshots de repositório).
- Abordagem: **conservadora**. Itens duvidosos entram como **“revisar antes de remover”**.
- O código, `docker-compose.yml`, testes e roteiros documentados de execução local são **prioridade absoluta** sobre redução de tamanho do repositório.

---

## 1. Inventário — o que deve permanecer (preservação obrigatória)

### 1.1 Código e configuração de runtime

| Área | Caminhos (representativos) | Motivo |
|------|---------------------------|--------|
| Serviços Python | `services/lancamentos/`, `services/consolidado/` | Núcleo da solução |
| UI Next.js | `ui/` (exceto artefatos gerados localmente, já no `.gitignore`) | Demonstração ponta a ponta |
| Orquestração local | `docker-compose.yml` | Subida container-first da banca |
| Observabilidade para demo/carga | `monitoring/prometheus/prometheus.yml`, `monitoring/grafana/**` | Referenciados pelo compose; suportam relatórios de carga |
| Integração | `tests/integration/test_services.py` | Prova contrato e desacoplamento entre serviços |

### 1.2 Testes automatizados úteis

| Área | Caminhos | Motivo |
|------|----------|--------|
| Pytest por serviço | `services/lancamentos/tests/`, `services/consolidado/tests/` | Regressão e defensabilidade |
| Testes de UI | `ui/tests/` | Comportamento de shell, login, telas |
| E2E Playwright | `e2e/tests/**`, `e2e/playwright.config.ts`, `e2e/package.json` | Smoke e jornadas multi-perfil |
| Suporte E2E | `e2e/tests/support/**` | Fixtures e URLs dos serviços |
| README de artefatos | `e2e/artifacts/README.md` | Explica pastas ignoradas (manter; texto pode ser neutro depois) |

### 1.3 Scripts e carga (reprodutibilidade)

| Caminho | Motivo |
|---------|--------|
| `scripts/bootstrap_local.py` | Seed / preparação; citado no README |
| `scripts/smoke_local.py` | Fluxo rápido lançamento → consolidado |
| `scripts/run_e2e_evidencias.sh` / `.ps1` | Reprodução de evidências E2E (útil para banca técnica) |
| `load-tests/*.js`, `load-tests/run-*.ps1` | k6 e coleta alinhados a `docs/TESTE-DE-CARGA.md` |

### 1.4 Documentação pública essencial (não-CRP)

Manter, como base para banca e para manutenção:

- **Índice e contexto:** `README.md` (com **ajuste editorial** futuro; ver seção 3), `docs/CONTEXTO.md`
- **Modelagem e arquitetura:** `docs/MODELAGEM-READEQUADA.md`, `docs/ARQUITETURA-ALVO-MVP.md`, `docs/ARQUITETURA-DE-TRANSICAO.md`, `docs/ROADMAP-EVOLUCAO.md`, `docs/UI-MVP.md`, `docs/UI-TRANSICAO-E-EVOLUCAO.md`
- **Validação, segurança, operação:** `docs/VALIDACAO-E-EVIDENCIAS.md`, `docs/SEGURANCA-DE-INTEGRACAO.md`, `docs/MONITORAMENTO-E-OBSERVABILIDADE.md`, `docs/GUIA-DE-AVALIACAO-RAPIDA.md`, `docs/EVIDENCIAS-OPERACIONAIS-E2E.md`
- **Carga e KPIs (entregáveis “de produto”, não de processo):** `docs/TESTE-DE-CARGA.md`, `docs/MONITORAMENTO-CARGA.md`, `docs/METRICAS-EXPOSTAS.md`, `docs/KPIS-E-SLOS.md`, `docs/RELATORIO-DE-CARGA-E-RESILIENCIA.md`, `docs/ESTIMATIVA-DE-CUSTOS.md`
- **ADRs:** `docs/adr/ADR-001` … `ADR-005` (todos os arquivos em `docs/adr/`)

### 1.5 Diagramas (fonte + visualização estável)

| Caminho | Motivo |
|---------|--------|
| `docs/DIAGRAMAS-RASTREAVEIS.md` | Documenta o pacote oficial de diagramas |
| `docs/diagrams/*.mmd` | Fonte editável |
| `docs/diagrams/rendered/*.svg` | Versão estável para Markdown/visualização offline |
| `docs/diagrams/index.html` + `docs/diagrams/viewer.js` | Visualizador local descrito na doc |

### 1.6 Repositório / ambiente

| Caminho | Motivo |
|---------|--------|
| `.gitignore` | Evita commit de `node_modules`, `.next`, artefatos E2E/carga, etc. |
| `ui/package.json`, `package-lock.json`, `e2e/package.json`, locks dos serviços (`pyproject.toml`, etc.) | Reprodutibilidade de build e testes |

---

## 2. Inventário — o que deve sair da versão pública (alinhado aos critérios de remoção)

### 2.1 Remoção direta recomendada (baixo risco funcional)

| Item | Caminho | Observação |
|------|---------|------------|
| Pasta de CRPs | `docs/crp/**` (todos os `CRP-*.md`) | Processo interno; conteúdo já materializado em docs “de produto” e código |
| Prompt de contextualização interna | `docs/PROMPT-CONTEXTO-VIBECODING-INDUSTRIAL.md` | Prompt para agente; não agrega execução |
| Snapshot concatenado do repositório | `repo_concat_all.md` | Artefato massivo; duplica código e doc |
| Script de concatenação | `concat_repo_all_text.py` | Ferramenta de inspeção interna |
| Índice do pacote de CRPs de carga | `docs/PACOTE-CRPS-KPIS-CARGA.md` | Metadocumentação de trilha CRP; redundante com docs já consolidados |

### 2.2 Remoção recomendada com ressalva de links (risco médio — só documentação)

| Item | Caminho | Observação |
|------|---------|------------|
| Governança de CRP | `docs/REPO-GOVERNANCA-CRP.md` | Descreve convenção `docs/crp/`; ao remover CRPs, perde propósito. **Atualizar README** que hoje lista esta árvore |

### 2.3 Revisar antes de remover (duplicidade / processo de render)

| Item | Caminho | Motivo da cautela |
|------|---------|-------------------|
| Galeria “industrial” | `docs/diagrams/rendered-industrial/**` | Duplica `docs/diagrams/rendered/*.svg` + PNGs; `index.md` e `manifest.json` contêm **caminhos absolutos de outra máquina** (`teste-banco-c4`). **Nenhum** doc principal (exceto o snapshot) referencia esta pasta de forma necessária. **Candidato forte à remoção** após confirmar que nenhum link externo (fora do repo) depende dela |
| Menções textuais “CRP-0xx” dentro de docs mantidos | ex.: `docs/TESTE-DE-CARGA.md`, `docs/RELATORIO-DE-CARGA-E-RESILIENCIA.md` | Não quebram build; são **rótulos históricos**. Opcional renomear para “Cenário X” na consolidação editorial |

---

## 3. Inventário — o que precisa ser consolidado / renomeado (sem mudar ainda)

| Ação | Alvo | Detalhe |
|------|------|---------|
| Reescrever índice executivo | `README.md` | Remover ou suavizar: “Vibecoding Industrial”, ordem numerada de CRPs como roteiro principal, árvore com `docs/crp/` e `REPO-GOVERNANCA-CRP.md`. Substituir por: mapa de docs **já entregues**, comandos de subida, links para validação/carga/segurança |
| Remover link para CRP-023 | `README.md` (seção “Mapa da documentação”) | Após remoção de `docs/crp/`, apontar apenas para `docs/RELATORIO-DE-CARGA-E-RESILIENCIA.md` e `docs/TESTE-DE-CARGA.md` para o cenário de fila |
| Neutralizar referências a processo | `README.md`, eventualmente `docs/CONTEXTO.md` | Manter mensagem de aderência ao desafio sem expor metodologia interna |
| Opcional: unificar diagramas | `rendered/` vs `rendered-industrial/` | Se mantiver apenas `rendered/*.svg`, garantir que `DIAGRAMAS-RASTREAVEIS.md` continue a única fonte de verdade |
| Opcional: `e2e/artifacts/README.md` | Texto “CRP-010A” | Trocar por linguagem neutra (“artefatos de evidência E2E”) |

---

## 4. Riscos de quebra por item (se removido ou alterado)

| Item | Tipo de quebra | Severidade | Mitigação |
|------|----------------|------------|-----------|
| `docker-compose.yml` ou `monitoring/**` | Stack não sobe ou métricas/dashboards ausentes | **Alta** | Não remover; só alterar com `docker compose config` + subida local |
| `services/*`, `ui/` | Build/testes falham | **Alta** | Fora do escopo de “faxina documental” |
| `scripts/bootstrap_local.py`, `smoke_local.py` | README e banca sem atalho de demo | **Média** | Manter ou atualizar README com comando equivalente |
| `docs/crp/**` | **Links quebrados** no README e possivelmente em outros `.md` | **Baixa** (só doc) | Busca por `docs/crp/` e `CRP-` antes do merge |
| `repo_concat_all.md`, `concat_repo_all_text.py` | Nenhuma em runtime | **Nula** | Nenhum import no código |
| `docs/PROMPT-CONTEXTO-VIBECODING-INDUSTRIAL.md` | Nenhuma em runtime | **Nula** | — |
| `docs/diagrams/index.html` + `viewer.js` | Visualizador local deixa de funcionar se um dos dois sumir | **Média** (experiência doc) | Manter par completo |
| `docs/diagrams/rendered-industrial/**` | Nenhuma referência no fluxo principal de doc | **Baixa** | Confirmar grep por `rendered-industrial` após remoção |
| `load-tests/**` | Quem seguir `TESTE-DE-CARGA.md` não acha scripts | **Média** | Manter pasta ou atualizar doc |
| Menções “CRP-023” em relatório de carga | Confusão semântica, não quebra CI | **Baixa** | Consolidação editorial opcional |

---

## 5. Proposta de estrutura final do repositório público

```text
repo/
├── README.md
├── docker-compose.yml
├── .gitignore
├── concat_repo_all_text.py          # REMOVER na execução do plano
├── repo_concat_all.md               # REMOVER na execução do plano
├── docs/
│   ├── CHECKPOINT-LIMPEZA-PUBLICA.md  # opcional: manter só até publicação; ou arquivar
│   ├── CONTEXTO.md
│   ├── MODELAGEM-READEQUADA.md
│   ├── ARQUITETURA-ALVO-MVP.md
│   ├── ARQUITETURA-DE-TRANSICAO.md
│   ├── ROADMAP-EVOLUCAO.md
│   ├── UI-MVP.md
│   ├── UI-TRANSICAO-E-EVOLUCAO.md
│   ├── DIAGRAMAS-RASTREAVEIS.md
│   ├── VALIDACAO-E-EVIDENCIAS.md
│   ├── SEGURANCA-DE-INTEGRACAO.md
│   ├── MONITORAMENTO-E-OBSERVABILIDADE.md
│   ├── MONITORAMENTO-CARGA.md
│   ├── METRICAS-EXPOSTAS.md
│   ├── KPIS-E-SLOS.md
│   ├── TESTE-DE-CARGA.md
│   ├── RELATORIO-DE-CARGA-E-RESILIENCIA.md
│   ├── ESTIMATIVA-DE-CUSTOS.md
│   ├── GUIA-DE-AVALIACAO-RAPIDA.md
│   ├── EVIDENCIAS-OPERACIONAIS-E2E.md
│   ├── adr/
│   └── diagrams/
│       ├── *.mmd
│       ├── rendered/*.svg
│       ├── index.html
│       └── viewer.js
├── monitoring/
├── scripts/
├── load-tests/
├── tests/integration/
├── services/
├── ui/
└── e2e/
```

**Não constam na árvore alvo:** `docs/crp/`, `docs/REPO-GOVERNANCA-CRP.md`, `docs/PACOTE-CRPS-KPIS-CARGA.md`, `docs/PROMPT-CONTEXTO-VIBECODING-INDUSTRIAL.md`, `docs/diagrams/rendered-industrial/` (após revisão), snapshot e script de concat na raiz.

---

## 6. Sequência recomendada de alterações (quando a execução for autorizada)

1. **Backup / branch** dedicada à faxina pública (fora do escopo deste checkpoint, mas recomendado).
2. **Grep** global por: `docs/crp/`, `CRP-`, `REPO-GOVERNANCA`, `PROMPT-CONTEXTO`, `concat_repo`, `repo_concat`, `rendered-industrial`, `Vibecoding`.
3. Remover **snapshot e script** na raiz (`repo_concat_all.md`, `concat_repo_all_text.py`).
4. Remover **`docs/crp/**`**, **`docs/PROMPT-CONTEXTO-VIBECODING-INDUSTRIAL.md`**, **`docs/PACOTE-CRPS-KPIS-CARGA.md`**, **`docs/REPO-GOVERNANCA-CRP.md`**.
5. **Decisão explícita** sobre `docs/diagrams/rendered-industrial/` (remover se aprovado na revisão).
6. **Editar `README.md`**: estrutura de pastas, mapa de links, remoção da narrativa centrada em CRP; manter comandos de execução e links para os docs consolidados.
7. **Ajustes pontuais** em `docs/TESTE-DE-CARGA.md` / relatório de carga apenas se quiser eliminar rótulos “CRP-xxx” (opcional).
8. **Revisão final de links** (Markdown) e **validações** da seção 7.

---

## 7. Checklist de validação final (mínimo para “o brinquedo” continuar funcionando)

### 7.1 Infra e serviços

- [ ] `docker compose config` válido (sem erros de YAML ou paths).
- [ ] `docker compose up --build` sobe `svc-lancamentos`, `svc-consolidado`, `ui`, Postgres, RabbitMQ até health/readiness OK.
- [ ] `python scripts/bootstrap_local.py` conclui sem erro (com stack no ar).
- [ ] `python scripts/smoke_local.py` conclui sem erro (com stack no ar).

### 7.2 Testes backend e integração

- [ ] `cd services/lancamentos && pytest` — sucesso.
- [ ] `cd services/consolidado && pytest` — sucesso.
- [ ] `pytest tests/integration/test_services.py` (a partir da raiz, com variáveis/compose conforme doc do projeto) — sucesso.

### 7.3 UI e E2E

- [ ] `cd ui && npm ci && npm test` (Vitest) — sucesso.
- [ ] Com serviços locais: `cd e2e && npm ci && npx playwright test` — smoke principal verde (ajustar `playwright.config` se URLs mudarem).
- [ ] Opcional para banca técnica: `scripts/run_e2e_evidencias` (`.sh` ou `.ps1`) conforme SO.

### 7.4 Carga e observabilidade (se mantidos no escopo público)

- [ ] Prometheus em `:9090` com targets `UP` para serviços e exporters descritos em `docs/MONITORAMENTO-CARGA.md`.
- [ ] Scripts k6 referenciados em `docs/TESTE-DE-CARGA.md` ainda existem e executam (k6 instalado).

### 7.5 Documentação

- [ ] Todos os links internos do `README.md` resolvem para arquivos existentes.
- [ ] `docs/DIAGRAMAS-RASTREAVEIS.md` aponta apenas para arquivos que permaneceram (`.mmd`, `rendered/`, `index.html`).
- [ ] Nenhum caminho órfão para `docs/crp/` após remoção.

---

## Resumo para quem aprova a faxina

- O repositório está **coerente e executável**; o ruído principal para publicação é **documentação de processo (CRPs)**, **prompt interno**, **governança CRP**, **snapshot concatenado** e possivelmente **diagramas duplicados “industrial”**.
- A **maior atenção** pós-faxina é **atualizar o `README.md`** e validar **compose + pytest + integração + UI + Playwright**.
- Nada na lista de remoção recomendada afeta imports Python/TypeScript; riscos são **de navegação documental** e **expectativa da banca** sobre arquivos que sumiram.
