# Checklist de entrega — Experian Strategy AI / carteira 24 PMEs

## Escopo de produto desta versão
- [x] Fonte canônica versionada: data/demo_portfolio.json.
- [x] 24 PMEs sintéticas com ID único, setor, porte, persona, região, contexto, comportamento, perfil/rating sintético e recebível.
- [x] 18 títulos vencidos (R$ 291.900), seis a vencer (R$ 60.500), total R$ 352.400.
- [x] Frontend carrega e valida a base antes de renderizar; nenhum fallback para saldos fixos.
- [x] APIs Python de agente e estratégia de cobrança leem o mesmo dataset.
- [x] Financeiro e Dashboard derivam de totais reconciliados.
- [x] Cobrança permite filtro por setor/perfil e estratégia por cliente.
- [x] Estratégia considera contestação, vencimento futuro e canais consentidos.
- [x] Risco e mitigação por todos os clientes.
- [x] Insights e planos são derivados da carteira.
- [x] Relatórios apresentam aging só de títulos vencidos, exposição, riscos e planos.
- [x] CSV local permanece separado da carteira financeira principal.
- [x] Benchmark competitivo com fontes públicas e posicionamento explícito.
- [x] Pitch de oito slides, roteiro demo e Q&A atualizados.

## Evidências de engenharia — confirmar no CI desta branch
- [ ] Suíte Python integral verde na HEAD final.
- [ ] py_compile em server.py, api, tests e scripts.
- [ ] node --check assets/home_dashboard.js.
- [ ] node --check do script inline index.html.
- [ ] Script de geração do pacote completa e faz upload de Artifact.
- [ ] Smoke HTTP da Preview (/, /data/demo_portfolio.json, assets e endpoints).
- [ ] Runtime logs e runtime errors inspecionados na janela de retenção disponível.
- [ ] E2E/browser: filtrar 24, selecionar recebível, contestação, vencimento futuro, cenário caixa, riscos, plano, relatório, CSV e erro de base.
- [ ] Voz em dispositivos reais iOS/Android.

## Segurança, privacidade e limitações
- [x] Dataset versionado sem CNPJ/CPF, e-mail, telefone ou endereço.
- [x] Scores/ratings/índice operacional rotulados como sintéticos; sem consulta privada Serasa.
- [x] Canais de cobrança limitados ao que a amostra declara autorizado/consentido.
- [x] Nenhuma comunicação, pagamento, contratação, negativação ou alteração externa.
- [x] Importação CSV local separada; não altera saldo da carteira.
- [x] ERP PME Demo continua simulado.
- [ ] Backend multi-tenant, SSO/RBAC, auditoria, retenção e integração real — evolução futura.

## GitHub, Vercel e promoção
- [x] Branch específica: feat/portfolio-20plus-clients-benchmark-20261215.
- [ ] PR para main criado e atualizado para HEAD final.
- [ ] Preview Vercel READY para HEAD final.
- [ ] CI/Artifact validado para HEAD final.
- [ ] Revisão funcional humana do Preview.
- [ ] Aprovação explícita do Product Owner.
- [ ] Só então merge e promoção para produção.

## Materiais
- [x] Documento de Produto e Visão de Escala.
- [x] Registro de Uso de IA.
- [x] Benchmark de mercado e matriz de capacidades.
- [x] Pitch em oito slides e roteiro de demo.
- [x] Q&A e avaliação indicativa.
- [x] One-page executivo e pacote com documentação, dados e fonte.
