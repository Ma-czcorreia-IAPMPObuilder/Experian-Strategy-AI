# Avaliação independente indicativa — banca PM Tech Specialist IA

**Natureza:** autoavaliação estruturada a partir do briefing e das evidências de repositório. Não é nota, parecer ou garantia da Serasa Experian. A nota oficial pertence à banca.

## Scorecard indicativo

| Critério oficial | Peso | Avaliação indicativa | Fundamentação e ressalva |
|---|---:|---:|---|
| Problema e visão de produto | 25 | 24 | Dor de caixa/recebíveis e jornada de decisão definidas; 24 perfis com contextos diversos e benchmark. Ainda faltam entrevistas e baseline com PMEs reais. |
| Solução agêntica e uso de IA | 25 | 22 | Agente, ferramentas allowlisted, regras determinísticas, estratégias por contexto/consentimento, fallback e HITL. Chamada real ao modelo deve ser provada no Preview; teste mock não comprova. |
| Execução e qualidade técnica | 20 | 18 | Frontend, backend e APIs com fonte única, testes de integridade e workflow de CI/pacote. E2E/browser ainda precisa ser executado na nova versão. |
| Confiabilidade, segurança e escala | 15 | 14 | Dataset sintético sem identificadores/contatos; nenhum side effect externo; consentimento modelado; limites claros. Faltam tenant/SSO/RBAC, persistência corporativa e auditoria para produção real. |
| Comunicação e processo | 15 | 14 | Pitch de oito slides, benchmark documental, roteiro com casos contrastantes, Q&A e materiais atualizados. Piloto e validação de valor ainda não existem. |
| **Total** | **100** | **92/100** | **Autoavaliação indicativa; não é resultado da banca nem garantia.** |

## O que melhorou nesta versão
- Dataset canônico com 24 PMEs fictícias, 24 IDs únicos e contexto por empresa.
- 18 recebíveis vencidos (R$ 291.900), seis a vencer (R$ 60.500), total R$ 352.400; somas reconciliáveis.
- Frontend e APIs leem a mesma fonte; risco, aging, caixa, ranking, Insights e planos derivam dela.
- Estratégia de cobrança distingue contestação, atraso e vencimento futuro e filtra canais autorizados/consentidos.
- Benchmark atual reconhece o agente de IA do Serasa Recupera (03/12/2026) e o app Serasa Empresas/Descomplica (15/12/2026); o posicionamento do X passa a ser hipótese de orquestração complementar, não de substituição.
- Tela Inicial evoluída com KPIs, composição da carteira, aging, caixa, risco, planos e atalhos para detalhe.
- Aba Gestão & Performance com OKRs, dicionário de KPIs, Go Live, rollout, sustentação e experimentos.
- Aba Comercial & Billing e MLOps & LLMOps com B2B2SMB Serasa→PME, pricing como hipótese, TQX, billing/ledger/invoice como arquitetura-alvo, unit economics, RevOps, custos por tenant, observabilidade, qualidade e governança.
- O protótipo não cobra clientes, não tem ledger/invoice/PSP/ERP conectado nem medição multi-tenant real; implantação comercial depende dos gates corporativos Financeiro/Fiscal/Jurídico/Segurança.
- Documentação e pacote versionado incluem benchmark, dataset, fonte, plano comercial e materiais de banca.

## Riscos e críticas que a banca pode levantar
1. A amostra é sintética; não comprova comportamento de PMEs reais.
2. Score/rating/perfil são fictícios; o índice operacional não é PD, LGD, score de bureau nem modelo calibrado.
3. Cenários de caixa são premissas determinísticas; +5 p.p. sobre o vencido equivale a R$ 14.595, não uma previsão ou recuperação observada.
4. Benchmark usa informações públicas de fornecedores, não teste prático, preço total, precisão ou satisfação de cliente.
5. Serasa Experian já anunciou o agente do Serasa Recupera (03/12/2026) e o app Serasa Empresas com Descomplica/IA de caixa e cobrança (15/12/2026). “IA recomenda cobrança” ou “dashboard financeiro” não é diferencial suficiente.
6. O X ainda não conecta ERP, CRM, bureau ou pagamentos reais.
7. CSV adicional fica no navegador e separado da fonte financeira principal.
8. E2E visual, uso em dispositivo móvel e voz física precisam de homologação.
9. SSO, RBAC, multi-tenancy e trilha de auditoria ainda não estão prontos para produção real.

## O que é necessário para sustentar uma avaliação acima de 90
- Demonstrar todos os 24 registros e pelo menos cinco cenários contrastantes no Preview.
- CI verde na HEAD do PR e teste E2E/browser das páginas, endpoints e filtros.
- Comprovar coerência dos totais entre frontend e backend.
- Fazer 5–10 entrevistas, baseline e piloto controlado com PMEs autorizadas.
- Medir resultado conciliado, tempo até ação, aprovação/rejeição, reclamações e opt-out.
- Planejar integração ERP/bureau autorizada, tenant, RBAC, auditoria e governança LGPD.

## Atualização desta branch — 18/12/2026
- Cockpit executivo redesenhado com quatro KPIs, composição vencido/a vencer, aging, cenários de caixa, risco operacional, decisões e planos; cada bloco mantém CTA para páginas de detalhe.
- Nova aba Gestão & Performance e documentação integrada.
- A conclusão de PR/Preview, CI e E2E precisa ser atualizada com os resultados da HEAD desta branch; não inferir a partir da main.

## Recomendação
Evoluir para piloto controlado e complementaridade com sistemas de bureau/ERP/cobrança. Não ampliar autonomia nem alegar superioridade competitiva sem teste comparativo e resultado medido. Manter a nota de 92/100 como potencial autoavaliado, não como validação da banca.
