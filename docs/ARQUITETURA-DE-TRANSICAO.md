# ARQUITETURA DE TRANSIÇÃO

A arquitetura de transição registra o que faz sentido na evolução imediata do sistema, mas não precisa ser implementado no MVP.

## Itens de transição

### 1. PWA para contingência operacional
- transformar a interface web em PWA;
- permitir lançamento local temporário em indisponibilidade de rede;
- sincronizar quando a conectividade retornar.

### 2. Sync assíncrono de contingência
- fila específica de sincronização;
- política de reenvio;
- reconciliação por `idempotency_key` e `correlation_id`.

### 3. Arquitetura de migração
Se o cenário exigir legado:
- captura gradual de novos lançamentos pelo novo serviço;
- relatório consolidado convivendo com sistema anterior até migração completa.

### 4. Hardening de observabilidade
- tracing distribuído;
- dashboards por fluxo;
- alertas operacionais.

### 5. Endurecimento de segurança
- JWKS;
- rotação de chave;
- trilha de auditoria enriquecida;
- políticas de rate limit mais elaboradas.

## Justificativa

Esses itens aumentam robustez operacional, mas trazem custo cognitivo e de implementação. No contexto do teste, devem ser apresentados como próximos passos e não como requisito do MVP.
