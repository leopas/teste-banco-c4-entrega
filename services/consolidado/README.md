# svc-consolidado

Servico analitico do MVP responsavel por consumir eventos `LancamentoRegistrado`, manter o read model `ConsolidadoDiario` e expor consultas por data e por filial.

## Escopo atual

- `GET /health`
- `POST /api/internal/eventos/lancamentos`
- `GET /api/consolidado`
- `GET /api/consolidado/filiais/{filial_id}`
- `GET /api/consolidado/filiais`
- `GET /api/metrics`
- consumidor idempotente
- cache de leitura in-memory
- metricas basicas de processamento e cache

## Fila e payload esperados

- fila/topico previsto: `lancamentos.registrados`
- payload esperado: contrato `LancamentoRegistrado` originado no `svc-lancamentos`
- neste CRP o consumo esta exposto por adapter local em `POST /api/internal/eventos/lancamentos`

## Como rodar

```bash
pip install -e .[dev]
uvicorn app.main:app --reload --port 8001
```

## Como testar

```bash
pytest
```
