# CRP-023 — Resiliência com evidência de fila crescendo e drenando

## Branch obrigatória
`crp-023-resiliencia-fila-cresce-e-drena`

## Objetivo
Demonstrar de forma objetiva e auditável que, com o `svc-consolidado` indisponível ou com vazão limitada, a fila do RabbitMQ cresce; e, ao restabelecer o consumidor, a fila drena.

## Contexto
No estado atual, os testes de resiliência já validam continuidade funcional de escrita no `svc-lancamentos`, mas a evidência quantitativa de backlog (crescimento e queda da fila) ainda não está consolidada no relatório.

## Escopo
- Instrumentar experimento de resiliência com medição explícita de backlog de fila.
- Garantir que o cenário de escrita da resiliência gere eventos válidos (com autenticação adequada).
- Coletar séries temporais via Prometheus (`query_range`) para mostrar:
  - crescimento da fila com consumidor indisponível/limitado;
  - drenagem após retorno do consumidor.
- Adicionar controle opcional de vazão no consumidor do consolidado (`APP_CONSUMER_DELAY_MS`).
- Adicionar controle opcional de paralelismo AMQP no consumidor (`APP_CONSUMER_PREFETCH`).
- Coletar também amostras de profundidade via API de management do RabbitMQ (`queue-depth-poll.jsonl`) para não depender exclusivamente de disponibilidade do Prometheus durante `docker compose up`.
- Atualizar documentação operacional e relatório com evidência gráfica/tabelada.

## Métricas obrigatórias
Coletar e registrar, no mínimo:

- `rabbitmq_queue_messages_ready`
- `rabbitmq_queue_messages_unacked`
- `rabbitmq_queue_consumers`
- taxa de publicação/ack (quando disponível no exporter)

## Cenários mínimos

### 1. Queda controlada do consolidado
1. Parar `svc-consolidado`.
2. Executar carga de escrita autenticada por janela fixa (ex.: 3-5 min).
3. Coletar `query_range` das métricas de fila.
4. Subir `svc-consolidado`.
5. Coletar `query_range` até a fila reduzir para patamar próximo de zero.

### 2. Vazão limitada do consumidor (opcional, recomendado)
1. Subir `svc-consolidado` com `APP_CONSUMER_DELAY_MS` alto.
2. Rodar escrita contínua.
3. Mostrar backlog crescente.
4. Reduzir/remover delay.
5. Mostrar backlog drenando.

## Entregáveis
- Ajustes no script de carga/coleta para incluir `query_range` das métricas de fila.
- (Opcional recomendado) suporte de delay no consumidor do consolidado.
- (Opcional recomendado) suporte de `prefetch` configurável no consumidor do consolidado.
- Ajuste operacional no `svc-consolidado` para `/ready` não abrir conexão AMQP a cada healthcheck (evita degradar consumo sob carga).
- Evidências em diretório de artefatos:
  - export JSON de séries temporais de fila;
  - logs de parada/retorno do consolidado;
  - resumo do k6.
- Atualização em:
  - `docs/TESTE-DE-CARGA.md`
  - `docs/RELATORIO-DE-CARGA-E-RESILIENCIA.md`

## Zona proibida
- Não forjar curvas ou números.
- Não substituir evidência temporal por print isolado.
- Não alterar regra de negócio financeira.
- Não introduzir stack de observabilidade além do escopo atual.

## DoD
- Existe evidência temporal clara de fila **subindo** e depois **descendo**.
- O relatório inclui interpretação técnica do backlog e tempo de drenagem.
- O cenário é reproduzível por script único.
- A conclusão de resiliência passa a ser baseada em métricas de fila, não só em status HTTP.

## Prompt para o Cursor
```text
Implemente o CRP-023 na branch `crp-023-resiliencia-fila-cresce-e-drena`. Ajuste a suíte de carga para coletar séries temporais (`query_range`) das métricas do RabbitMQ e comprovar backlog crescendo com `svc-consolidado` parado (ou com consumo limitado) e drenando após retorno do consumidor. Se necessário, adicione controle opcional de vazão no consolidado por variável de ambiente (ex.: `APP_CONSUMER_DELAY_MS`). Atualize `docs/TESTE-DE-CARGA.md` e `docs/RELATORIO-DE-CARGA-E-RESILIENCIA.md` com evidências reais e interpretação objetiva. Não forje dados.
```
