# CONTEXTO — leitura arquitetural readequada do desafio

## Problema de negócio

Um comerciante precisa controlar o fluxo de caixa diário com lançamentos de débito e crédito e visualizar um relatório de saldo diário consolidado.

## Requisitos explícitos do enunciado

- serviço que faça o controle de lançamentos;
- serviço do consolidado diário;
- mapeamento de domínios funcionais e capacidades de negócio;
- refinamento de requisitos funcionais e não funcionais;
- desenho completo da arquitetura alvo;
- justificativa de ferramentas, tecnologias e estilo arquitetural;
- testes;
- README com instruções claras;
- repositório público com documentação de projeto.

## Requisitos não funcionais explícitos

- o serviço de controle de lançamentos **não deve ficar indisponível** se o sistema de consolidado diário cair;
- em dias de pico, o serviço de consolidado diário recebe **50 requisições por segundo**, com **no máximo 5% de perda**.

## Hipóteses arquiteturais assumidas

Estas hipóteses vieram da modelagem assistida por IA e devem ser registradas como hipóteses de projeto, não como fatos do enunciado:

- operação multi-filial;
- cerca de 10 filiais;
- 100+ funcionários realizando lançamentos;
- segregação por perfil: operador, supervisor e dono;
- necessidade de rastreabilidade por usuário, filial, data/hora e origem da operação;
- necessidade de cadastro de tipos de lançamento;
- visão do consolidado geral com drilldown por filial.

## Posição arquitetural adotada

O projeto será apresentado em três camadas de maturidade:

### 1. MVP
Entrega o que prova o desafio de forma clara e executável.

### 2. Arquitetura de Transição
Mostra decisões relevantes que fariam sentido no crescimento do sistema, mas que não precisam ser implementadas agora.

### 3. Evolução Futura
Registra endurecimento de produção, expansão operacional e itens avançados.

## O que não será tratado como centro do MVP

- multi-cloud como objetivo principal;
- offline-first totalmente operacional;
- auth service separado;
- service mesh, mTLS interno, zero trust completo;
- CDC / outbox em produção;
- custos detalhados por provedor.

Esses itens continuam válidos como visão de transição ou evolução, mas não devem competir com o problema central do teste.
