# Release — Relatórios consolidados e base de clientes em Configurações

## Escopo desta branch
- Relatórios executivos alinhados às estruturas de Financeiro, Cobrança e Recebíveis, Análises de Riscos e Planos.
- Exportação CSV detalhada e impressão / salvar como PDF no navegador.
- Configurações com importação CSV local, prévia e confirmação.
- Deduplicação por documento, ID externo por origem e e-mail + nome; conflitos de nome ou identidade vão para revisão.
- Mesclagem conservadora: completa campos vazios e não substitui automaticamente valores existentes.
- Conector ERP PME Demo com sincronização idempotente de dados sintéticos.
- Exportar e limpar a base local.

## Limites
- A importação não envia o arquivo ao backend.
- A base fica no localStorage do navegador; não é armazenamento corporativo ou multi-tenant.
- ERP PME Demo não chama sistemas reais.
- Não foram adicionadas credenciais, connection strings ou segredos ao frontend.
- Integração real requer API/OAuth, backend, tenant, auditoria e autorização.

## Testes e publicação
Registrar resultados somente após CI e Preview. Não declarar E2E ou chamada real ao modelo sem execução. Produção permanece no commit atual até aprovação explícita do Product Owner.
