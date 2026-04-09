# CRP-005 — testes integrados e contratos entre serviços

## Branch
`crp-005-testes-integrados-contratos`

## Objetivo
Garantir que os contratos e a integração entre serviços estejam verificáveis de forma automatizada.

## Escopo
- criar suíte de testes integrados;
- validar contrato HTTP do `svc-lancamentos`;
- validar contrato de evento `LancamentoRegistrado`;
- validar consumo pelo `svc-consolidado`;
- testar cenários de falha previsíveis.

## Zona proibida
- não substituir testes unitários por integrados;
- não criar cenários de caos exagerados;
- não introduzir ferramentas pesadas de contract testing sem necessidade.

## Testes integrados obrigatórios
- lançamento válido gera evento consumível;
- queda do consolidado não impede registro do lançamento;
- retomada do consolidado permite atualizar projeção;
- evento duplicado não duplica consolidado;
- consulta por filial reflete apenas escopo correto.

## Preparação para integração/E2E
- publicar payloads de exemplo;
- fixar massa de dados controlada;
- gerar script de reset do ambiente de teste.

## DoD
- suíte integrada executa localmente;
- requisito principal de desacoplamento está demonstrado por teste;
- contratos documentados e verificáveis.

## Prompt sugerido
Implemente o CRP-005 na branch `crp-005-testes-integrados-contratos`. Crie uma suíte de testes integrados que valide o contrato HTTP do `svc-lancamentos`, o evento `LancamentoRegistrado`, o consumo pelo `svc-consolidado` e, principalmente, o desacoplamento de disponibilidade entre os dois serviços. Use massa de dados controlada e mantenha a solução simples.

## Execucao atual

### Resumo objetivo
- objetivo: validar contratos e integracao entre `svc-lancamentos` e `svc-consolidado` de forma automatizada;
- escopo: contrato HTTP do `svc-lancamentos`, payload consumivel pelo `svc-consolidado`, retomada do consolidado e idempotencia;
- zona proibida: sem substituir unitarios por integrados, sem chaos engineering exagerado, sem ferramenta pesada de contract testing;
- testes obrigatorios: lancamento gera payload consumivel, queda do consolidado nao bloqueia lancamento, retomada permite atualizar projecao, evento duplicado nao duplica consolidado e consulta por filial reflete o escopo;
- DoD: suite integrada roda localmente e demonstra o desacoplamento principal.

### Evidencias implementadas
- suite integrada em `tests/integration/test_services.py`;
- testes entre processos locais dos dois servicos usando `uvicorn` em subprocessos;
- massa de dados controlada e derivacao do payload `LancamentoRegistrado` a partir da resposta do `svc-lancamentos`.
