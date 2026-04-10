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
- `operadornorte@local` / `operador123` (filial `filial-norte`)
- `supervisornorte@local` / `supervisor123` (filial `filial-norte`)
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
