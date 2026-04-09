# CRP-003 — serviço de consolidado diário

## Branch
`crp-003-servico-consolidado`

## Objetivo
Criar o `svc-consolidado` como consumidor assíncrono de eventos de lançamento e expositor de consultas diárias.

## Escopo
- estruturar `services/consolidado`;
- criar consumidor do evento `LancamentoRegistrado`;
- implementar projeção `ConsolidadoDiario`;
- expor consulta geral por data;
- expor consulta por filial;
- adicionar cache de leitura.

## Zona proibida
- não chamar `svc-lancamentos` de forma síncrona para consolidar;
- não implementar dashboards complexos;
- não introduzir outbox nesta etapa.

## Testes unitários obrigatórios
- processamento de evento de crédito;
- processamento de evento de débito;
- idempotência do consumidor;
- projeção geral e por filial;
- invalidação/refresh de cache.

## Preparação para integração/E2E
- documentar tópico/fila e payload esperado;
- garantir endpoint de consulta estável;
- expor health e métricas básicas.

## DoD
- serviço processa eventos localmente;
- endpoints de consulta respondem corretamente;
- cache básico funcionando;
- testes unitários passam.

## Prompt sugerido
Implemente o CRP-003 na branch `crp-003-servico-consolidado`. Crie o `svc-consolidado` para consumir `LancamentoRegistrado`, manter a projeção `ConsolidadoDiario`, responder consultas por data e por filial e usar cache leve de leitura. Escreva testes unitários cobrindo idempotência, crédito, débito e atualização da projeção. Prepare o serviço para integração local sem acoplamento síncrono.

## Execucao atual

### Resumo objetivo
- objetivo: criar o `svc-consolidado` como consumidor assincrono do evento `LancamentoRegistrado`;
- escopo: projecao `ConsolidadoDiario`, consulta geral por data, consulta por filial, listagem por filial, cache leve e metricas basicas;
- zona proibida: sem chamada sincrona ao `svc-lancamentos`, sem dashboards complexos, sem outbox;
- testes obrigatorios: credito, debito, idempotencia, projecao geral/filial e refresh de cache;
- DoD: processamento local de eventos, endpoints corretos de consulta, cache funcionando e testes unitarios passando.

### Evidencias esperadas neste CRP
- servico criado em `services/consolidado`;
- adapter local de consumo em `/api/internal/eventos/lancamentos`;
- endpoints estaveis de consulta e metricas;
- fila/topico previsto documentado como `lancamentos.registrados`.
