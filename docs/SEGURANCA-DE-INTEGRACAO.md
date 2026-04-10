# Seguranca de Integracao do MVP

## 1) Escopo de seguranca do MVP

Este guia cobre a seguranca minima defensavel do MVP para consumo das APIs locais: autenticacao JWT simples, RBAC por perfil, praticas basicas de segredos e riscos residuais conhecidos.

## 2) Como autenticar

Fluxo atual:

1. Chamar `POST /api/auth/login` no `svc-lancamentos` com `email` e `senha` seed.
2. Receber `access_token` JWT (`token_type: bearer`) e dados do usuario.
3. Enviar `Authorization: Bearer <token>` nas chamadas protegidas.

Caracteristicas do token:

- algoritmo HS256;
- claims com `sub`, `email`, `perfil` e `filial_id`;
- expiracao curta para contexto de MVP.

## 3) Perfis e autorizacoes (RBAC)

Perfis seed:

- operador
- supervisor
- dono

Regras do MVP:

- operador/supervisor atuam no escopo da propria filial para operacao diaria;
- dono possui visao mais ampla para consolidado geral e por filial;
- validacoes de perfil sao aplicadas no backend de lancamentos e refletidas no uso da UI.

## 4) Regras minimas de consumo das APIs

- Sempre autenticar antes de chamar rotas de negocio.
- Enviar `Content-Type: application/json`.
- Propagar `correlation_id` quando aplicavel para rastreabilidade.
- Nao registrar token bruto em logs de cliente ou scripts.
- Tratar `401/403` como respostas esperadas de seguranca e nao como falha de infraestrutura.

## 5) Tratamento de segredos

- Em local, usar variaveis de ambiente para segredos (`APP_JWT_SECRET`, conexoes de banco e broker).
- Nao commitar `.env` com segredos reais.
- Evitar compartilhar credenciais seed fora do contexto de avaliacao tecnica.
- Em logs, mascarar ou omitir campos sensiveis.

## 6) Riscos e limitacoes residuais do MVP

- JWT assinado com segredo compartilhado simples (sem JWKS).
- Sem federacao de identidade e sem provedor OIDC.
- Sem mTLS entre servicos.
- Politicas de rotacao de segredo ainda simplificadas.
- Parte da segregacao de visualizacao no consolidado para operador/supervisor esta reforcada na UI no fluxo atual de dashboard.

## 7) Evolucao de seguranca (fora do MVP)

- Chaves publicas via JWKS e rotacao formal.
- Integracao com OIDC/OAuth2 para identidade corporativa.
- mTLS interno para trafego service-to-service.
- Politicas de auditoria e trilhas com retencao estendida.
- Controles adicionais de hardening para producao.

## 8) Credenciais seed e uso em testes locais

Exemplos de usuarios seed para E2E local (detalhamento em `docs/EVIDENCIAS-OPERACIONAIS-E2E.md`):

- `operador@local` / `operador123`
- `supervisor@local` / `supervisor123`
- `dono@local` / `dono123`

Essas credenciais existem para demonstracao controlada do MVP e nao devem ser reutilizadas fora desse contexto.

## Referencias

- `services/lancamentos/src/app/api/routes/auth.py`
- `services/lancamentos/src/app/adapters/jwt_auth.py`
- `docs/adr/ADR-004-seguranca-minima-defensavel.md`
- `docs/EVIDENCIAS-OPERACIONAIS-E2E.md`
