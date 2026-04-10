# Checklist — publicação no GitHub (repositório público)

Use este roteiro após validar localmente o que consta no [README.md](../README.md) e no [RELATORIO-FINAL-PUBLICACAO.md](./RELATORIO-FINAL-PUBLICACAO.md).

## Antes do primeiro push

1. **Validação local** — `docker compose config` e `docker compose up --build`; `python scripts/bootstrap_local.py` e `smoke_local.py`; `pytest` nos serviços e `tests/integration/`; opcionalmente UI (Vitest) e E2E (Playwright).
2. **Segredos** — confirmar que não há `.env` com credenciais reais versionado (o `.gitignore` já ignora `.env` e `.env.*`).
3. **Artefatos pesados** — não usar `git add -f` em dumps: `e2e/artifacts/playwright-output/`, `load-tests/artifacts/`, nem pastas com timestamp dentro de `evidencias-carga/` (apenas `evidencias-carga/README.md` e `evidencias-carga/public/**` são versionados por padrão).
4. **README** — abrir no GitHub em preview e testar links relativos para `docs/`.
5. **Licença** — se a banca ou o desafio exigir, adicionar arquivo `LICENSE` na raiz (não incluído nesta entrega).

## Criação do repositório remoto

1. No GitHub: **New repository** → público → sem README inicial (se já existir README local).
2. Na pasta do projeto:

   ```bash
   git remote add origin https://github.com/<usuario>/<nome-do-repo>.git
   git branch -M main
   git push -u origin main
   ```

   (Ajuste URL se usar SSH.)

## Após o push

1. **About** — descrição curta e link para `docs/GUIA-DE-AVALIACAO-RAPIDA.md` se fizer sentido.
2. **Topics** — sugestões: `fastapi`, `nextjs`, `rabbitmq`, `postgresql`, `docker`, `playwright`.
3. **Default branch** — `main` (ou padrão da organização).
4. **Releases** — opcional: tag semântica após validação estável (ex.: `v1.0.0-mvp`).

## Documentação obrigatória para quem clona

Garantir que o README cubra:

- `docker compose up --build`
- `python scripts/bootstrap_local.py` e `smoke_local.py`
- Comandos de teste principais
- Links para validação, segurança, custos, carga e diagramas

## Se algo falhar no clone limpo

1. Clonar em diretório novo e repetir apenas compose + bootstrap + smoke.
2. Conferir versões de Docker, Python e Node conforme expectativa do projeto.
3. Registrar o erro e o comando exato em issue local ou nota de entrega.
