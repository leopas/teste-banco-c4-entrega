# CRP-009 — dashboard do dono do negócio

## Branch
`crp-009-ui-dashboard-dono`

## Objetivo
Implementar a interface mínima que demonstra o valor do serviço de consolidado para o dono do negócio.

## Escopo
- criar página de dashboard;
- exibir cards de créditos, débitos e saldo do dia;
- exibir tabela por filial;
- permitir drilldown simples da filial selecionada;
- incluir refresh manual.

## Zona proibida
- não criar BI completo;
- não introduzir gráficos complexos;
- não implementar tempo real nesta etapa;
- não misturar dados operacionais detalhados demais na mesma tela.

## Testes unitários obrigatórios
- render dos cards de totais;
- render da tabela por filial;
- troca de filial no drilldown;
- estado de erro/sem dados;
- ação de refresh.

## Preparação para integração/E2E
- alinhar payloads com `svc-consolidado`;
- garantir estabilidade de seletores para Playwright;
- suportar ambiente com dados seed.

## DoD
- dashboard do dono demonstra saldo diário consolidado;
- drilldown por filial funciona;
- estados vazios e de erro ficam claros;
- testes unitários passam.

## Prompt sugerido
Implemente o CRP-009 na branch `crp-009-ui-dashboard-dono`. Crie a página do dashboard do dono do negócio com cards de totais do dia, tabela por filial, drilldown simples e refresh manual. Consuma o `svc-consolidado` por contratos estáveis e escreva testes unitários focados em renderização, drilldown e estados de erro. Não crie BI avançado nem real-time nesta etapa.

## Execucao atual

### Resumo objetivo
- objetivo: implementar a interface minima de valor para o dono do negocio;
- escopo: cards de totais, tabela por filial, drilldown simples e refresh manual;
- zona proibida: sem BI completo, sem graficos complexos e sem tempo real;
- testes obrigatorios: cards, tabela, drilldown, estados vazios/erro e refresh;
- DoD: dashboard demonstra saldo consolidado, drilldown funciona e testes passam.

### Evidencias implementadas
- tela em `ui/components/dashboard-screen.tsx`;
- agregacao mock reutilizando a massa do MVP em `ui/lib/mock-backend.ts`;
- testes unitarios em `ui/tests/dashboard-screen.test.tsx`.
