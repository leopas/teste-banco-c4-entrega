# Monitoramento e Observabilidade do MVP

## 1) Objetivo operacional

Definir sinais minimos para operar e depurar o MVP em ambiente local e em demonstracoes, com foco em disponibilidade basica, diagnostico rapido e rastreabilidade entre servicos.

## 2) Sinais por componente

- `svc-lancamentos`: `/health`, `/ready`, `/metrics`, logs com `correlation_id`.
- `svc-consolidado`: `/health`, `/ready`, `/metrics`, logs de processamento de eventos.
- PostgreSQL: disponibilidade do container e conectividade na readiness dos servicos.
- RabbitMQ: disponibilidade do container e status de conexao no modo de broker utilizado.
- UI Next.js: disponibilidade do dev server e sucesso de chamadas proxied em `app/api`.

## 3) Endpoints por servico

### `svc-lancamentos`

- `GET /health`: liveness simples.
- `GET /ready`: readiness com checks de dependencias.
- `GET /metrics`: contadores basicos:
  - `total_lancamentos`
  - `total_auditorias`

### `svc-consolidado`

- `GET /health`: liveness simples.
- `GET /ready`: readiness com checks de dependencias.
- `GET /metrics`: sinais de processamento e cache:
  - `eventos_processados`
  - `eventos_duplicados`
  - `cache_hits`
  - `cache_misses`

## 4) Metricas minimas para banca

- Taxa de eventos processados no consolidado.
- Numero de lancamentos registrados no servico transacional.
- Saude dos servicos por `health/ready`.
- Indicadores de efetividade de cache no consolidado.

Esses indicadores sao suficientes para demonstrar operabilidade do MVP sem introduzir stack completa de observabilidade.

## 5) Logs e correlacao

- Uso de `correlation_id` no fluxo de lancamento para permitir rastreio entre registro e consolidacao.
- Logs devem evitar vazamento de segredos e dados sensiveis.
- Em incidentes locais, priorizar trilha: chamada da UI -> API de lancamentos -> evento -> consolidado.

## 6) Como monitorar no ambiente local

1. Subir stack (`docker compose up --build`) ou harness dos testes E2E.
2. Verificar `GET /health` e `GET /ready` dos dois servicos.
3. Consultar `GET /metrics` de ambos para confirmar atividade esperada.
4. Acompanhar logs de containers/processos para erros de conexao com banco/broker.
5. Em falha de E2E/integracao, validar primeiro readiness e depois correlacao de logs.

## 7) Limites do MVP

- Nao ha stack dedicada com Prometheus/Grafana/Tracing distribuido.
- Nao ha alerta automatizado de producao.
- Retencao e consulta de logs seguem abordagem simples de ambiente local/demo.

## 8) Evolucoes futuras

- Dashboards e alertas gerenciados para SLO/SLA.
- Tracing distribuido entre UI, servicos e mensageria.
- Centralizacao de logs com politicas de retencao e auditoria.
- Indicadores de negocio adicionais por filial e por janela temporal.

## Referencias

- `services/lancamentos/src/app/api/routes/health.py`
- `services/consolidado/src/app/api/routes/health.py`
- `services/consolidado/src/app/api/routes/consolidado.py`
- `docker-compose.yml`
- `docs/EVIDENCIAS-OPERACIONAIS-E2E.md`
