# Artefatos de evidência E2E (CRP-010A)

Este diretório documenta onde ficam os **artefatos gerados** pela suíte Playwright de evidências operacionais. Os arquivos pesados **não** devem ser versionados no Git.

## O que fica no repositório

- Este `README.md` (instruções e convenção).

## O que é gerado localmente

| Tipo | Local padrão (após `npm run test:evidence` em `e2e/`) |
|------|--------------------------------------------------------|
| Vídeo (Chromium) | `artifacts/playwright-output/<nome-do-teste>/video.webm` |
| Trace | `artifacts/playwright-output/<nome-do-teste>/trace.zip` |
| Screenshots (marcos) | `artifacts/playwright-output/<nome-do-teste>/*.png` |
| Relatório HTML | `playwright-report/` (na pasta `e2e/`) |

Os caminhos exatos incluem sufixos numéricos que o Playwright adiciona por execução; use o relatório HTML ou a pasta `artifacts/playwright-output` para localizar a última rodada.

## Como abrir o trace

Na pasta `e2e/`:

```bash
npx playwright show-trace artifacts/playwright-output/<pasta-do-teste>/trace.zip
```

## Tamanho e retenção

Vídeos e traces podem ocupar dezenas de megabytes por execução. Apague pastas antigas de `artifacts/playwright-output/` quando não precisar mais delas para a banca ou auditoria.

## Referência

Documentação funcional: [docs/EVIDENCIAS-OPERACIONAIS-E2E.md](../../docs/EVIDENCIAS-OPERACIONAIS-E2E.md).
