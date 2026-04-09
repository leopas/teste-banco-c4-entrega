# ADR-005 — container-first no MVP, serverless como evolução

## Status
Aceita

## Contexto
O desafio pede uma solução com dois serviços centrais, testes, README com instruções claras para rodar localmente e documentação arquitetural completa. Também pede justificativa explícita do tipo de arquitetura e das tecnologias escolhidas.

Ao mesmo tempo, a solução já prevê UI web simples, broker/fila, serviço transacional e serviço analítico. A banca precisa conseguir entender e executar o projeto com atrito mínimo.

## Opções avaliadas

### Opção A — serverless-first
**Prós**
- escala automática;
- bom ajuste para workloads assíncronos e elásticos;
- custo potencialmente menor em uso intermitente.

**Contras**
- aumenta o custo cognitivo da entrega;
- complica a execução local e a demonstração para a banca;
- tende a espalhar responsabilidades operacionais entre serviços gerenciados;
- desloca a conversa para plataforma, não para solução.

### Opção B — container-first
**Prós**
- execução local previsível com `docker compose`;
- facilita subir UI, APIs, broker e persistência como sistema único demonstrável;
- reduz ruído operacional na avaliação;
- continua compatível com evolução posterior para plataforma gerenciada.

**Contras**
- exige composição explícita de containers locais;
- não explora elasticidade automática de nuvem no MVP.

## Decisão
Adotar **container-first** no MVP.

A arquitetura será empacotada e demonstrada com containers, priorizando reprodutibilidade, simplicidade operacional e clareza para avaliação. O uso de serverless fica explicitamente documentado como evolução possível para consumidores assíncronos, consultas de consolidado e jobs auxiliares.

## Consequências

### Positivas
- entrega mais fácil de rodar e revisar;
- melhor aderência ao pedido de README local e testes;
- menor risco de overengineering;
- boa base para E2E em pipeline com Playwright.

### Negativas
- menor sofisticação de runtime na primeira versão;
- parte da elasticidade fica demonstrada mais por desenho do que por infraestrutura final.

## Nota de arquitetura
A escolha **não** invalida serverless. Apenas o reposiciona para o lugar certo: evolução, não espetáculo no MVP.
