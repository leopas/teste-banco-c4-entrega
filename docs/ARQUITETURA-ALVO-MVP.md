# ARQUITETURA ALVO — MVP

## Visão geral

A arquitetura alvo do MVP possui dois serviços centrais:

- **svc-lancamentos** — sistema transacional responsável por registrar fatos de caixa;
- **svc-consolidado** — sistema analítico responsável por projetar saldo diário.

A comunicação entre eles é **assíncrona**, de forma que a indisponibilidade do consolidado não bloqueie os lançamentos.

## Componentes

### Frontend
- interface web simples para cadastro e consulta;
- autenticação básica por usuário;
- área de consulta do consolidado.

### svc-lancamentos
Responsabilidades:
- autenticar usuário;
- validar RBAC;
- validar tipo de lançamento;
- persistir lançamento;
- registrar auditoria básica;
- publicar evento `LancamentoRegistrado`.

### Broker / fila
Responsabilidades:
- desacoplar disponibilidade;
- absorver picos;
- permitir processamento assíncrono pelo consolidado.

### svc-consolidado
Responsabilidades:
- consumir eventos do broker;
- atualizar projeção de consolidado diário;
- expor consulta por data e por filial;
- usar cache para leitura.

### Persistência
- banco transacional do serviço de lançamentos;
- banco / schema de leitura do consolidado;
- cache simples para consultas mais frequentes.

## Justificativa do estilo arquitetural

### Separação em dois serviços
A exigência central do teste é que o serviço de lançamentos continue disponível mesmo se o consolidado cair. A separação em dois serviços atende esse requisito por desenho.

### Comunicação assíncrona
Evita acoplamento de disponibilidade entre serviços e ajuda a lidar com carga de leitura/processamento do consolidado.

### Hexagonal leve
O domínio fica isolado de detalhes de infraestrutura, facilitando testes e futura troca de adapters locais por implementações reais.

## Observabilidade mínima do MVP

- logs estruturados com `correlation_id`;
- health checks por serviço;
- métricas básicas: total de lançamentos, falhas de processamento, backlog do consumidor, latência de consulta;
- endpoint `/health` e `/ready`.

## Segurança mínima do MVP

- JWT simples para autenticação;
- RBAC por perfil;
- TLS em ambiente real;
- auditoria append-only do lançamento;
- mascaramento de dados sensíveis nos logs.

## Tecnologias defensáveis para demo local

### Backend
- Python + FastAPI
- Pydantic
- pytest

### Mensageria
- RabbitMQ ou broker leve equivalente em docker compose
- adapter in-memory para testes unitários

### Persistência
- PostgreSQL local em docker compose
- SQLite/in-memory apenas em testes

### E2E
- Playwright + Chromium

## Diagrama textual

```text
[Web UI]
   |
   v
[svc-lancamentos] ---> [DB Lançamentos]
      |
      +--> [Auditoria append-only]
      |
      +--> [Broker/Fila] ---> [svc-consolidado] ---> [DB Consolidado]
                                                                                               +--> [Cache de leitura]
```
