# Validacao e Evidencias do MVP

## 1) Objetivo da validacao

Consolidar evidencias objetivas de que o MVP atende ao desafio proposto: registro de lancamentos, consolidacao diaria por filial, desacoplamento entre servicos e capacidade de validacao automatizada.

## 2) Escopo validado

- Servico `svc-lancamentos` com autenticacao, catalogo e registro de lancamentos.
- Servico `svc-consolidado` com consolidacao diaria, visao geral e por filial.
- Integracao entre servicos via evento de lancamento.
- Fluxo ponta a ponta via UI com proxy server-side do Next.
- Suítes unitarias, integracao e smoke E2E.

## 3) Comandos executados/reproduziveis

```bash
cd services/lancamentos && pytest
cd services/consolidado && pytest
cd ..\.. && pytest tests/integration/test_services.py
cd e2e && npx playwright test tests/smoke-ui.spec.ts
```

Evidencias operacionais multi-perfil (video, trace e screenshots):

```bash
cd e2e && npm run test:evidence
```

## 4) Resultado esperado por suite

- Unitarios `svc-lancamentos`: cobertura do dominio, casos de uso e rotas principais.
- Unitarios `svc-consolidado`: cobertura de projecao, consulta e cache de leitura.
- Integracao (`tests/integration/test_services.py`): contrato basico entre registro de lancamento e reflexo no consolidado.
- Smoke UI (`e2e/tests/smoke-ui.spec.ts`): login, operacao principal e consulta de consolidado no fluxo web.
- Evidencias operacionais (`e2e/tests/multirole-operacional.spec.ts`): comportamento por perfil (operador, supervisor, dono).

## 5) Matriz requisito -> evidencia

| Requisito do desafio | Evidencia principal |
|---|---|
| Registrar debitos e creditos | `services/lancamentos` + smoke E2E UI |
| Validar tipos de lancamento | endpoints de tipos + testes unitarios |
| Associar lancamento a usuario/filial | modelo de dominio + fluxo por perfil |
| Consolidar saldo diario | `svc-consolidado` + testes de integracao |
| Drilldown por filial | endpoint por filial + dashboard do dono |
| Desacoplamento entre servicos | contrato de evento `LancamentoRegistrado` e processamento assincrono |
| Testabilidade/reprodutibilidade | comandos documentados no README e nesta validacao |

## 6) Evidencias do desacoplamento

- O registro de lancamento ocorre no `svc-lancamentos` sem dependencia sincrona do consolidado.
- O consolidado processa eventos de lancamento por consumidor/endpoint interno de evento.
- Em E2E local com broker in-memory e processos separados, a entrega e reproduzida por chamada controlada ao endpoint interno do consolidado, mantendo o mesmo contrato de evento (detalhes em `docs/EVIDENCIAS-OPERACIONAIS-E2E.md`).

## 7) Limitacoes conhecidas do MVP

- Nao cobre testes formais de carga, stress ou SLA.
- Segregacao de visao no dashboard de operador/supervisor e reforcada na camada de UI para o consolidado.
- Seguranca permanece no nivel MVP (JWT simples e RBAC basico), sem OIDC/JWKS/mTLS.
- Observabilidade e minima e orientada a operacao local e depuracao.

## 8) O que fica para transicao/evolucao

- Endurecimento de seguranca (federacao de identidade e rotacao formal de chaves).
- Observabilidade gerenciada (dashboards, alertas e tracing distribuido).
- Evolucao da mensageria para operacao compartilhada com broker dedicado.
- Hardening de resiliencia e governanca operacional em escala.

## Referencias

- `README.md`
- `docs/EVIDENCIAS-OPERACIONAIS-E2E.md`
- `docs/ARQUITETURA-ALVO-MVP.md`
- `docs/ARQUITETURA-DE-TRANSICAO.md`
- `docs/ROADMAP-EVOLUCAO.md`
