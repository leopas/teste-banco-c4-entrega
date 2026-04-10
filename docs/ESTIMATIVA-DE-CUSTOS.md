# Estimativa de Custos do MVP

## 1) Premissas

- Estimativa arquitetural para defesa tecnica; nao e proposta comercial fechada.
- Valores mensais aproximados em USD, com referencia de provedores de nuvem comuns.
- Componentes considerados: UI, `svc-lancamentos`, `svc-consolidado`, PostgreSQL, RabbitMQ e observabilidade minima.
- Ambiente de desenvolvimento e validacao local continua sendo parte do processo (Docker Compose, testes e E2E).

## 2) Cenario local/demo

Objetivo: demonstracao funcional e reproducao de testes sem custo direto de cloud.

- Infra: notebook/desktop do avaliador + Docker local.
- Custos diretos de infra cloud: ~USD 0.
- Custos indiretos: tempo de setup, energia e limite de recursos da maquina local.
- Adequado para banca e validacao tecnica rapida.

## 3) Cenario MVP gerenciado (nuvem)

Objetivo: manter o MVP disponivel para demonstracao remota com operacao simples.

Estimativa de ordem de grandeza:

- UI (container/app service pequeno): USD 10-25/mes.
- `svc-lancamentos` (container pequeno): USD 15-35/mes.
- `svc-consolidado` (container pequeno): USD 15-35/mes.
- PostgreSQL gerenciado (instancia basica): USD 30-80/mes.
- RabbitMQ gerenciado basico: USD 20-60/mes.
- Logs/metricas basicos: USD 10-40/mes.

Faixa estimada do cenario MVP gerenciado: **USD 100-275/mes**.

## 4) Cenario de evolucao imediata

Objetivo: elevar confiabilidade operacional sem entrar em arquitetura enterprise completa.

Incrementos comuns sobre o MVP:

- alta disponibilidade basica para banco/fila;
- ambientes separados (`dev`, `staging`, `prod`);
- retencao maior de logs e alertas iniciais;
- capacidade horizontal moderada para servicos.

Impacto de custo esperado: **2x a 4x** sobre o cenario MVP gerenciado, com faixa tipica entre **USD 250-900/mes** conforme disponibilidade e observabilidade escolhidas.

## 5) Custos nao incluidos

- Licencas corporativas de ferramentas de APM/SIEM.
- Equipe dedicada 24x7 de SRE/operacao.
- Custos de compliance/auditoria externa.
- Trafego de rede elevado e picos sazonais fora do perfil MVP.

## 6) Riscos e trade-offs

- Reduzir custo pode comprometer disponibilidade percebida.
- Superdimensionar cedo demais aumenta gasto sem ganho proporcional no MVP.
- Broker e banco gerenciados melhoram operacao, mas elevam custo fixo.
- Observabilidade minima e suficiente para banca, mas nao para operacao madura.

## 7) Nota sobre testes e validacao

A estimativa considera que o processo do projeto inclui execucao de:

- testes unitarios por servico;
- testes de integracao entre servicos;
- smoke E2E e suite de evidencias operacionais.

Esses passos continuam viaveis em local/demo e orientam o dimensionamento inicial do cenario gerenciado.
