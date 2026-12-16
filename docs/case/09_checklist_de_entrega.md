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


## Release desta branch — validada em CI/Preview (16/12/2026)
- [x] Página Relatórios consolida Financeiro, carteira, sinais de risco via riskSignal(), planos, qualidade e integrações.
- [x] Exportação CSV detalhada e impressão / salvar como PDF.
- [x] Configurações com importação CSV local em prévia + confirmação.
- [x] Deduplicação por documento, ID externo + origem e e-mail + nome.
- [x] Conflitos encaminhados para revisão; mesclagem sem sobrescrever valores conflitantes.
- [x] ERP PME Demo com IDs externos estáveis e sincronização idempotente simulada.
- [x] Exportação e limpeza da base local.
- [x] Documentação consolidada e material visual atualizado.
- [x] 58/58 testes automatizados passaram no CI (run #49692470487).
- [x] py_compile, Node check do dashboard e script inline passaram.
- [x] Gerador de entregáveis executou e artifact GitHub Actions foi publicado (ID 16951466129).
- [x] Preview Vercel READY: deployment dpl_6wQjcDjFLYB8yDYgiHFLiMRb9kAM.
- [x] Runtime sem grupo de erro na última hora consultada.
- [ ] Smoke HTTP direto e revisão browser do Preview (não confirmados nesta sessão).
- [ ] E2E visual/interativo de importação, duplicidade, conflito, reimportação, relatórios e navegação.
- [ ] Teste físico de voz em iOS/Android.

## Limites que devem permanecer visíveis
- Dados sintéticos e sem consulta a bases privadas Serasa Experian.
- Importação e base de clientes ficam no localStorage do navegador nesta release.
- ERP PME Demo é simulação, sem conexão externa.
- BCB/SGS retornou 503 bcb_unavailable na última validação de produção conhecida.
- E2E interativo e homologação de voz iOS/Android não foram executados.
- Scorecard 92/100 é autoavaliação indicativa, não nota oficial.

## Aprovação e produção
- [x] Branch dedicada criada: feat/reporting-settings-data-hub-20261215.
- [x] PR #11 pronto para revisão para revisão.
- [x] Preview READY e validação automatizada/artefato concluídos.
- [ ] Revisão funcional humana do Preview e E2E.
- [ ] Aprovação explícita do Product Owner.
- [ ] Somente depois da aprovação: merge e promoção para produção.
