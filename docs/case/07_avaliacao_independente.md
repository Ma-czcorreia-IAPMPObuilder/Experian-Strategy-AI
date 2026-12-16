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
- Benchmark atual reconhece o agente de IA do Serasa Recupera, anunciado em 03/12/2026, e ajusta o posicionamento do X para uma camada operacional transversal.
- Documentação e pacote versionado incluem benchmark, dataset, fonte e materiais de banca.

## Riscos e críticas que a banca pode levantar
1. A amostra é sintética; não comprova comportamento de PMEs reais.
2. Score/rating/perfil são fictícios; o índice operacional não é PD, LGD, score de bureau nem modelo calibrado.
3. Cenários de caixa são premissas determinísticas; +5 p.p. sobre o vencido equivale a R$ 14.595, não uma previsão ou recuperação observada.
4. Benchmark usa informações públicas de fornecedores, não teste prático, preço total, precisão ou satisfação de cliente.
5. Serasa Experian já anunciou agente no Serasa Recupera com recomendação de cobrança amigável ou negativação. “IA recomenda cobrança” não é diferencial suficiente.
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

## Recomendação
Evoluir para piloto controlado e complementaridade com sistemas de bureau/ERP/cobrança. Não ampliar autonomia nem alegar superioridade competitiva sem teste comparativo e resultado medido. Manter a nota de 92/100 como potencial autoavaliado, não como validação da banca.
