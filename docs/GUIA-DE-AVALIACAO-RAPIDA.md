# Guia de Avaliacao Rapida

## 1) O que o projeto resolve

MVP de fluxo de caixa multi-filial com dois servicos desacoplados:

- `svc-lancamentos`: registra debitos e creditos com autenticacao e RBAC.
- `svc-consolidado`: consolida saldo diario e permite visao geral e por filial.
- `ui` (Next.js): experiencia web para operacao e consulta.

## 2) Como subir (passos curtos)

1. Na raiz do repo, execute `docker compose up --build`.
2. (Opcional) rode `python scripts/bootstrap_local.py` para seed rapido.
3. Abra a UI no endpoint exposto pelo compose.
4. Faça login com uma credencial seed.
5. Registre lancamentos e consulte dashboard/consolidado.

## 3) Credenciais seed (local)

- Operador: `operador@local` / `operador123`
- Supervisor: `supervisor@local` / `supervisor123`
- Dono: `dono@local` / `dono123`

Referencias completas de perfis: `docs/EVIDENCIAS-OPERACIONAIS-E2E.md`.

## 4) Fluxo sugerido de avaliacao (max 5 passos)

1. Login como operador e criar lancamentos (credito/debito).
2. Verificar listagem de lancamentos no escopo da filial.
3. Login como supervisor e validar visao restrita da filial.
4. Login como dono e validar consolidado geral + drilldown por filial.
5. Conferir evidencias automatizadas (smoke e suite operacional).

## 5) Onde olhar no codigo

- `services/lancamentos/src/app/api/routes`
- `services/consolidado/src/app/api/routes`
- `ui/app`
- `e2e/tests`

## 6) Onde olhar na documentacao

- `README.md`
- `docs/VALIDACAO-E-EVIDENCIAS.md`
- `docs/EVIDENCIAS-OPERACIONAIS-E2E.md`
- `docs/ARQUITETURA-ALVO-MVP.md`
- `docs/ARQUITETURA-DE-TRANSICAO.md`

## 7) O que e MVP, transicao e evolucao

- MVP: prova funcional do problema central com simplicidade e rastreabilidade.
- Transicao: melhorias de robustez sem inflar a entrega inicial.
- Evolucao: hardening de seguranca, operacao e escala para ambiente produtivo amplo.

## 8) Proximos passos naturais

- Endurecer seguranca de integracao (OIDC/JWKS/mTLS).
- Ampliar observabilidade gerenciada com alertas.
- Evoluir mensageria e resiliencia para cenarios de maior escala.
