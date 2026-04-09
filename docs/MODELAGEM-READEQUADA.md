# MODELAGEM READEQUADA

## Domínios funcionais

### 1. Gestão de Lançamentos
Responsável por registrar, validar e persistir débitos e créditos.

### 2. Consolidado Diário
Responsável por projetar os lançamentos em uma visão analítica diária para consulta.

### 3. Catálogo de Tipos
Responsável por cadastrar e gerenciar tipos de débito e crédito.

### 4. Identidade e Acesso
Responsável por autenticação e autorização por perfil.

### 5. Auditoria
Responsável por registrar fatos operacionais relevantes do lançamento.

## Capacidades de negócio

### Gestão de Lançamentos
- registrar lançamento;
- validar tipo de lançamento;
- vincular lançamento a usuário e filial;
- persistir lançamento;
- emitir evento de lançamento confirmado.

### Consolidado Diário
- consolidar saldo diário geral;
- consolidar por filial;
- responder consulta com cache de leitura;
- recalcular projeções quando receber novos eventos.

### Catálogo de Tipos
- cadastrar tipo de crédito;
- cadastrar tipo de débito;
- ativar e inativar tipo;
- listar tipos válidos.

### Identidade e Acesso
- autenticar usuário;
- autorizar por papel;
- filtrar visualização conforme escopo do perfil.

### Auditoria
- registrar quem lançou;
- registrar filial;
- registrar timestamp;
- registrar correlação da operação.

## Agregados e modelos

### Entidade central — Lancamento
- `id`
- `business_date`
- `tipo_lancamento_id`
- `natureza` (`DEBITO` | `CREDITO`)
- `valor`
- `descricao`
- `filial_id`
- `usuario_id`
- `status` (`REGISTRADO` | `PROCESSADO` | `FALHA_PROCESSAMENTO`)
- `idempotency_key`
- `correlation_id`
- `created_at`

### Entidade de suporte — TipoLancamento
- `id`
- `nome`
- `natureza`
- `ativo`
- `created_at`

### Entidade de suporte — Filial
- `id`
- `nome`
- `codigo`
- `ativo`

### Entidade de suporte — Usuario
- `id`
- `nome`
- `email`
- `perfil` (`OPERADOR` | `SUPERVISOR` | `DONO`)
- `filial_id`
- `ativo`

### Evento de auditoria — AuditoriaLancamento
- `id`
- `lancamento_id`
- `acao`
- `usuario_id`
- `filial_id`
- `timestamp`
- `correlation_id`
- `ip_origem` (opcional no MVP)

### Read model — ConsolidadoDiario
> Tratar como projeção materializada, não como agregado transacional.

- `business_date`
- `filial_id` (nulo para visão geral)
- `total_creditos`
- `total_debitos`
- `saldo`
- `quantidade_lancamentos`
- `updated_at`

## RBAC simplificado e defensável

| Capacidade | Operador | Supervisor | Dono |
|---|---:|---:|---:|
| Registrar lançamento | ✅ | ✅ | ✅ |
| Ver próprios lançamentos | ✅ | ✅ | ✅ |
| Ver lançamentos da filial | ❌ | ✅ | ✅ |
| Ver consolidado por filial | ❌ | ✅ | ✅ |
| Ver consolidado geral | ❌ | ❌ | ✅ |
| Gerenciar tipos de lançamento | ❌ | ❌ | ✅ |

## Deliberação importante

O modo offline, sync local, política de reconciliação e autenticação offline **não fazem parte do núcleo do MVP**. Esses itens ficam registrados em arquitetura de transição.
