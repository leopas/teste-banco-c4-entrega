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
