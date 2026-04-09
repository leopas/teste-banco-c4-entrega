# CRP-001 — fundação do serviço de lançamentos

## Branch
`crp-001-fundacao-servico-lancamentos`

## Objetivo
Criar a base do `svc-lancamentos` com domínio, portas, adapters locais e API mínima.

## Escopo
- estruturar `services/lancamentos`;
- criar modelos de domínio: `Lancamento`, `TipoLancamento`, `Usuario`, `Filial`, `AuditoriaLancamento`;
- criar portas para repositório, mensageria e auditoria;
- criar adapters in-memory;
- criar endpoint de health;
- criar endpoint de registro de lançamento.

## Zona proibida
- não acoplar serviço diretamente ao consolidado;
- não implementar offline-first;
- não criar adapter real multi-cloud.

## Testes unitários obrigatórios
- validação de lançamento válido;
- rejeição de tipo inexistente/inativo;
- geração de `idempotency_key` e `correlation_id`;
- persistência e auditoria básica;
- publicação best-effort de evento.

## Preparação para integração/E2E
- expor contrato do evento `LancamentoRegistrado`;
- criar fixture previsível para autenticação em ambiente local;
- garantir endpoint estável para automação futura.

## DoD
- API local sobe;
- testes unitários do serviço passam;
- evento de lançamento está documentado;
- README do serviço explica como rodar e testar.

## Prompt sugerido
Implemente o CRP-001 no repositório `teste-banco-c4` na branch `crp-001-fundacao-servico-lancamentos`. Construa a fundação do `svc-lancamentos` com arquitetura hexagonal leve, adapters in-memory, endpoint de health e endpoint de registro de lançamento. Escreva testes unitários obrigatórios e prepare o contrato do evento para futura integração e smoke E2E. Não introduza integração síncrona com o consolidado.

## Execucao atual

### Resumo objetivo
- objetivo: fundar o `svc-lancamentos` com API minima, dominio desacoplado e contrato de evento inicial;
- escopo: endpoint de health, endpoint de registro, validacao de tipo, auditoria basica, publicacao best-effort e fixture local previsivel;
- zona proibida: sem acoplamento sincrono ao consolidado, sem broker real, sem offline-first, sem adapters multi-cloud;
- testes obrigatorios: validacao de lancamento, rejeicao de tipo invalido/inativo, geracao de `idempotency_key` e `correlation_id`, persistencia, auditoria e publicacao best-effort;
- DoD: API local sobe, testes unitarios passam, evento documentado e README do servico explica execucao.

### Evidencias esperadas neste CRP
- codigo do servico em `services/lancamentos`;
- contrato `LancamentoRegistrado` em `services/lancamentos/src/app/contracts/lancamento_registrado.json`;
- pasta `e2e/` reservada para os proximos CRPs;
- documentacao de execucao e testes atualizada.
