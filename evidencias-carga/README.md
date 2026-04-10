# Evidências de carga (política do repositório público)

Esta pasta recebe **saída local** dos scripts em `load-tests/` (por exemplo `run-load-tests.ps1` e `run-queue-backlog-evidence.ps1`). Por padrão o Git **ignora** tudo aqui **exceto**:

- este `README.md`;
- arquivos em `public/` (resumos curados para a banca).

## O que não deve ir para o remoto

- Pastas com nomes do tipo `run-*`, `backlog-*`, `baseline-*` e demais dumps (JSON bruto, CSV de `docker stats`, logs completos, `stats/` redundantes).

Esses artefatos são úteis no laboratório, mas poluem a entrega pública e podem ser grandes.

## O que a banca deve usar

1. Roteiros reprodutíveis: [docs/TESTE-DE-CARGA.md](../docs/TESTE-DE-CARGA.md) e scripts em `load-tests/`.
2. Interpretação consolidada: [docs/RELATORIO-DE-CARGA-E-RESILIENCIA.md](../docs/RELATORIO-DE-CARGA-E-RESILIENCIA.md).
3. Resumos numéricos versionados (sem JSON bruto): pasta `public/` neste diretório.

Após executar os testes localmente, você pode gerar novas pastas com timestamp; não faça `git add` delas.
