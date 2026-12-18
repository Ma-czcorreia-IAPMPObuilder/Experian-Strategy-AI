# Checklist de entrega — Experian Strategy AI | Agente X

**Atualização:** 18/12/2026 · **Estado:** release de interface e documentação publicada em produção; funcionalidades financeiras reais ainda não habilitadas.

## 1. Produto, experiência e dados
- [x] Fonte canônica versionada: data/demo_portfolio.json.
- [x] 24 PMEs sintéticas, sem CNPJ/CPF, e-mail, telefone ou endereço.
- [x] 18 recebíveis vencidos (R$291.900), 6 a vencer (R$60.500), total R$352.400.
- [x] Cockpit executivo com KPIs, aging, concentração por setor, cenários de caixa, risco e planos.
- [x] Navegação dos painéis para páginas e detalhes de origem.
- [x] Nova aba Gestão & Performance com OKRs, KPIs, fórmulas, owners, metas propostas, Go Live, rollout, operação e experimentos.
- [x] Seção Comercial & Billing com plano de vendas, ICP/canais, packaging, TQX, billing blueprint e simulador local de unit economics.
- [x] Seção MLOps & LLMOps com observabilidade, consumo, custos, qualidade, budgets, drift, canary/rollback e governança.
- [x] HITL e guardrails permanecem; nenhuma ação externa foi habilitada.

## 2. Comercialização Serasa Experian para PMEs
- [x] Modelo B2B2SMB explicitado: Serasa Experian vende/contrata/fatura; PME é cliente e usuária por CNPJ/tenant.
- [x] Packaging proposto: assinatura + franquia TQX + créditos pré-pagos; excedente só com opt-in e teto.
- [x] Receita, aquisição, CAC, CAC payback, MRR/ARR, margem, retenção, churn, GRR/NRR, expansão e cost-to-serve documentados.
- [x] Billing alvo: entitlement, metering server-side, ledger append-only/idempotente, rating, invoice preview, ERP/fiscal/PSP corporativo, reconciliação e cancelamento.
- [x] MLOps/LLMOps e FinOps: token usage, custo por tenant/tarefa, qualidade, latência, fallback, alertas e rollback.
- [x] Documentos específicos no pacote e no repositório: docs/commercial/GO_TO_MARKET_BILLING_MLOPS_LLMOPS.md.
- [x] Preço do X não foi inventado nem aprovado; preços de ofertas atuais Serasa servem apenas como contexto de portfólio.

## 3. Limites financeiros e operacionais — obrigatórios
- [x] A demonstração não cobra clientes, não emite invoice, não processa pagamentos e não cancela assinaturas.
- [x] Não há metering/usage ledger multi-tenant, rating engine, PSP/ERP/fiscal conectado ou dunning real.
- [x] O simulador de unit economics é local, não persistido e não envia dados.
- [x] Consumo técnico de tokens/custo não é tratado como unidade comercial faturável automaticamente.
- [x] Billing real permanece bloqueado até aprovação de Product Line/Pricing, Finanças, Fiscal/Jurídico, Billing Operations, Security/Privacy e Tecnologia.

## 4. Qualidade técnica e publicação — evidências
- [x] PR #15 aberto, revisado e integrado em 18/12/2026 (squash).
- [x] Main commit de produção: 04426781a0e40f27a632b4c7a08483899f8864f7.
- [x] GitHub Actions #175 e #174: SUCCESS para HEAD 1fa509c03d80ccf887d8e8fd7106ae0d7431dc14.
- [x] 88/88 testes Python aprovados.
- [x] py_compile aprovado.
- [x] Node --check: dashboard, voz, HITL, Gestão & Performance e script inline aprovados.
- [x] Geração e upload do pacote CI concluídos.
- [x] Preview da branch: READY.
- [x] Vercel produção: READY, deployment dpl_AkgpddvqM2ueFBPNpSy1tHT8xdgZ, target production.
- [x] Alias oficial confirmado: https://experian-strategy-ai.vercel.app/.
- [ ] Browser E2E interativo em todos os fluxos críticos.
- [ ] POST conversacional real com modelo/quota autorizados e validação de modo.
- [ ] Testes em dispositivos físicos iOS/Android para voz e responsividade.
- [ ] Homologação corporativa das integrações reais e billing.

## 5. Segurança, privacidade e governança
- [x] Dataset canônico sem identificadores pessoais ou contatos reais.
- [x] Score/rating/perfil e dados financeiros sintéticos claramente rotulados.
- [x] Sem consulta a bases privadas Serasa/bureau.
- [x] Nenhum envio de WhatsApp/e-mail/SMS, pagamento, contratação, negativação ou alteração cadastral.
- [x] CSV e ERP PME Demo permanecem locais/demonstrativos, sem sincronização corporativa.
- [x] Conteúdo comercial não apresenta simulações como receita, recuperação, ROI ou faturamento real.
- [ ] Multi-tenancy, SSO/RBAC, segregação, auditoria append-only e retenção: evolução empresarial futura.
- [ ] DPIA/RIPD, DPA, threat model, homologação de fornecedores e aprovação Security/Privacy para dados reais.
- [ ] Billing/fiscal/PSP: homologação sandbox e Go/No-Go formal.

## 6. Referências de entrega
- Aplicação produção: https://experian-strategy-ai.vercel.app/
- GitHub: https://github.com/Ma-czcorreia-IAPMPObuilder/Experian-Strategy-AI
- PR #15: https://github.com/Ma-czcorreia-IAPMPObuilder/Experian-Strategy-AI/pull/15
- Vercel: https://vercel.com/ma-czcorreia-iapmpo-builder/experian-strategy-ai
- Comercial/Billing/MLOps/LLMOps: docs/commercial/GO_TO_MARKET_BILLING_MLOPS_LLMOPS.md
- Gestão & Performance: docs/management/GESTAO_E_PERFORMANCE_PM_IA_TECH.md
- Mapa completo: docs/management/MAPA_ENTREGAVEIS_E_DOCUMENTACAO.md

## 7. Próximos gates para maturidade empresarial
1. E2E browser e POST real do agente com quota/modelo autorizado.
2. Discovery e piloto controlado com PMEs, baseline e resultado financeiro conciliado.
3. Validar ICP, pricing, attach, custo por tarefa, CAC/payback, margem e retenção.
4. Implementar tenant isolation, SSO/RBAC, persistência e trilha de auditoria.
5. Homologar metering, ledger, rating, invoice, fiscal/ERP/PSP e conciliação em sandbox.
6. Aprovação formal Go/No-Go antes de qualquer cobrança ou ação externa.

**Status:** interface, plano de gestão, plano comercial e documentação publicados em produção. Billing, pagamentos e autonomia externa permanecem bloqueados.
