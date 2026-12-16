# Checklist de Entrega — case Experian Strategy AI

## Entregáveis obrigatórios do desafio
- [x] Aplicação web publicada: https://experian-strategy-ai.vercel.app/
- [x] Repositório Git e README com execução, APIs e decisões.
- [x] Documento de produto.
- [x] Registro do uso de IA e decisões humanas.
- [x] Visão de escala, segurança, privacidade, custo e observabilidade.
- [x] Pitch com oito slides e roteiro de demonstração.
- [x] Perguntas e respostas para a banca.

## Release publicada antes desta branch
- [x] Financeiro com caixa, compromissos, cenários e concentração.
- [x] Cobrança e recebíveis com estratégia sintética e rascunho consultivo.
- [x] Análises de Riscos com heurística operacional explicável.
- [x] Planos de ações, edição, aprovação/rejeição demonstrativa e histórico local.
- [x] Tela Inicial executiva personalizável com oito módulos.
- [x] Segurança: dados sintéticos, ferramentas allowlisted, sem ações externas.
- [x] 52/52 testes automatizados anteriores aprovados.
- [x] py_compile e Node check aprovados.
- [x] Smoke HTTP anterior em produção: home, assets, health, collections e agent demo.
- [x] PR #9 e PR #10 mesclados e publicados.

## Release desta branch — em validação
- [x] Página Relatórios reestruturada para consolidar Financeiro, carteira, risco operacional, planos e qualidade de dados.
- [x] Exportação CSV detalhada e impressão / salvar como PDF.
- [x] Configurações com importação CSV local em prévia + confirmação.
- [x] Deduplicação por documento, ID externo + origem e e-mail + nome.
- [x] Conflitos encaminhados para revisão; mesclagem sem sobrescrever valores conflitantes.
- [x] ERP PME Demo com IDs externos estáveis e sincronização idempotente simulada.
- [x] Exportação e limpeza da base local.
- [x] Documentação consolidada e material visual atualizado (registrar links após geração).
- [ ] Executar suíte automatizada nesta branch.
- [ ] Executar py_compile e Node check no commit desta branch.
- [ ] Preview Vercel READY e smoke HTTP.
- [ ] Testar importação, deduplicação, reimportação e conflito no browser.
- [ ] E2E visual completo e validação mobile.
- [ ] Criar/validar pacote de entregáveis versionável e artefato de CI.

## Limites que devem permanecer visíveis
- Dados sintéticos e sem consulta a bases privadas Serasa Experian.
- Importação e base de clientes ficam no localStorage do navegador nesta release.
- ERP PME Demo é simulação, sem conexão externa.
- BCB/SGS retornou 503 bcb_unavailable na última validação conhecida.
- E2E interativo e homologação de voz iOS/Android não foram executados na release anterior.
- Scorecard 92/100 é autoavaliação indicativa, não nota oficial.

## Aprovação e produção
- [x] Branch dedicada criada: feat/reporting-settings-data-hub-20261215.
- [ ] Abrir PR para revisão.
- [ ] Validar Preview e evidências técnicas.
- [ ] Aprovação explícita do Product Owner.
- [ ] Somente depois da aprovação: merge e promoção para produção.
