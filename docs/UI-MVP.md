# UI MVP

## Objetivo
Demonstrar valor de negócio com o menor volume possível de interface, sem competir com a arquitetura.

## Perfis cobertos

### Operação
- Funcionário: registra lançamentos e consulta os próprios lançamentos.
- Supervisor: consulta lançamentos da própria filial.

### Dono do negócio
- Consulta consolidado diário geral.
- Faz drilldown por filial.
- Visualiza totais de crédito, débito e saldo.

## Telas do MVP

### 1. Login
Campos:
- email ou usuário;
- senha.

Estados:
- carregando;
- autenticado;
- erro de credenciais.

### 2. Lançamentos
Campos:
- data de negócio;
- tipo de lançamento;
- valor;
- descrição;
- filial (somente quando papel permitir).

Elementos:
- botão salvar;
- feedback de sucesso/erro;
- grid com últimos lançamentos visíveis ao usuário.

### 3. Catálogo de tipos
Campos:
- nome;
- natureza: DÉBITO | CRÉDITO;
- ativo/inativo.

Elementos:
- cadastro;
- edição simples;
- inativação.

### 4. Dashboard do dono
Elementos:
- card de créditos do dia;
- card de débitos do dia;
- card de saldo do dia;
- tabela por filial;
- drilldown simples da filial selecionada;
- botão de refresh.

## Não entra no MVP
- design system sofisticado;
- filtros avançados multi-dimensão;
- gráficos complexos;
- tema por perfil;
- offline-first na UI;
- notificações em tempo real.

## Diretrizes técnicas
- UI web única em Next.js ou equivalente dominado pelo candidato;
- consumo via APIs estáveis;
- estados de erro explícitos;
- data-testids obrigatórios para automação E2E.
