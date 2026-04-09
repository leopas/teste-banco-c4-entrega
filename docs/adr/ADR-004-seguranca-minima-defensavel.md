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
