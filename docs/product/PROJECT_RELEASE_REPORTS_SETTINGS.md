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


## Validação confirmada — 16/12/2026
- Commit: e680c75aaf42303f047798491fac1b9a897560c8; PR #11 pronto para revisão, não mesclado.
- Vercel Preview READY: dpl_6wQjcDjFLYB8yDYgiHFLiMRb9kAM.
- CI #49692470487: 58/58 testes, py_compile, Node checks, gerador de pacote e upload do artifact concluídos com sucesso.
- Artifact: ID 16951466129; digest sha256:c399b5f135d4f1fa9883baf4b675ba937d648c48014e59de05eb74b27e8b12dc.
- Últimos 30 minutos: nenhum runtime log encontrado; última hora: nenhum grupo de runtime errors.
- Não confirmados: smoke HTTP direto do Preview e E2E interativo em browser; teste físico iOS/Android também pendente.
- Produção permanece inalterada até aprovação explícita.
