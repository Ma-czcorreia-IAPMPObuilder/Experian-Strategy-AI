# Sistema de Gestão e Performance — Experian Strategy AI | Agente X

**Versão:** 1.0 · **Data:** 18/12/2026 · **Owner de produto:** Product Manager IA Tech Specialist · **Âmbito:** Produto, IA, engenharia, implantação, GTM, operação e sustentação.

> Este é um framework operacional proposto para gestão do produto. Indicadores calculados sobre o dataset demo_portfolio.json são demonstrativos; targets são propostas de planejamento e precisam ser aprovadas e calibradas com baseline, sponsor e áreas responsáveis.

## 1. Propósito e princípios de gestão

O sistema conecta valor para a PME, resultado econômico, experiência do cliente, qualidade de IA, confiabilidade tecnológica e governança. Deve existir uma fonte de verdade com níveis de leitura adequados a cada público, sem confundir dado de demonstração com resultado comercial.

Princípios:
1. OKR mede transformação e resultado; KPI mede saúde recorrente; métrica descreve comportamento; SLA formaliza compromisso; SLO define objetivo operacional; guardrail limita riscos.
2. Nenhuma métrica sem definição, fórmula, fonte, owner, frequência, segmentação, baseline e regra de qualidade.
3. Números da carteira sintética nunca devem alimentar ROI, churn, NPS, adoção ou recuperação real.
4. A IA interpreta intenção e orquestra ferramentas autorizadas; cálculos críticos permanecem determinísticos e verificáveis; a pessoa responsável mantém aprovação.
5. Não ampliar autonomia antes de prova de qualidade, segurança, identidade, auditoria e valor conciliado.
6. Toda decisão executiva deve ter recomendação, trade-off, risco, owner e data de revisão.

## 2. North Star e árvore de valor

### North Star

**Percentual de carteiras elegíveis que têm pelo menos uma ação aprovada por responsável e resultado financeiro real conciliado dentro da janela definida.**

**NSM = carteiras elegíveis com ação aprovada e resultado real conciliado ÷ carteiras elegíveis analisadas × 100**

- Numerador: carteiras elegíveis com pelo menos uma ação aprovada, execução autorizada quando aplicável e recebimento/resultado conciliado por fonte confiável.
- Denominador: carteiras elegíveis analisadas no mesmo período e sob a mesma regra de elegibilidade.
- A janela de conciliação precisa ser definida por tipo de recebível e política financeira.
- Não contar resposta do agente, recomendação apresentada, plano aprovado isoladamente ou cenário matemático como resultado.
- Medir por coorte, porte, segmento, canal, origem de dados e versão do produto.

### Árvore de valor

Valor PME → tempo até decisão qualificada → recomendação contextual → ação aprovada → execução autorizada → recebimento conciliado → satisfação e continuidade.

Valor Serasa Experian → adoção e retenção → receita incremental/expansão → margem → ROI e payback.

Confiabilidade → qualidade IA + qualidade de dados + SLO + segurança + HITL → confiança e escala sustentável.

## 3. OKRs trimestrais propostos

Metas abaixo são targets iniciais para planejamento Q1/2027. Não são resultados observados, compromissos de negócio ou metas corporativas aprovadas. O baseline deve ser medido primeiro.

### O1 — Provar valor para PMEs
- KR1: ≥60% das empresas elegíveis concluem ativação (evento de primeira tarefa de valor).
- KR2: reduzir em ≥30% o TTV mediano versus processo-base comparável.
- KR3: ≥80% das tarefas críticas do piloto concluem com critério de aceite.
- KR4: medir a proporção de carteiras com ação aprovada e resultado real conciliado; estabelecer baseline e tendência sem fixar meta antes do piloto.
- KR5: CSAT ≥4,3/5 como hipótese inicial; confirmar escala e amostra.

### O2 — Tornar a IA confiável, explicável e econômica
- KR1: ≥95% task success em conjunto de avaliação versionado e revisado por domínio.
- KR2: ≥99% tool calling success para ferramentas elegíveis.
- KR3: 100% dos fallbacks identificados e comunicados ao usuário.
- KR4: zero ação externa sem aprovação humana válida.
- KR5: custo por tarefa concluída corretamente dentro do budget aprovado por sessão/tenant.

### O3 — Operar com qualidade empresarial
- KR1: 100% dos fluxos críticos cobertos por testes de aceite e regressão.
- KR2: zero defeito P0/P1 aberto no Go Live.
- KR3: 100% dos gates obrigatórios de Go/No-Go com evidência e owner.
- KR4: SLO, alertas, rollback, runbook, plantão, suporte e handover aprovados antes do rollout.
- KR5: rastreabilidade de versão de produto, modelo, prompt, ferramenta, dataset e política.

### O4 — Validar mercado e GTM
- KR1: 5–10 entrevistas estruturadas com PMEs para discovery, com registro de evidências e JTBD.
- KR2: piloto controlado com baseline, coortes, consentimento/base legal e reconciliação autorizada.
- KR3: executar benchmark comparável de tarefas frente ao processo atual e soluções adjacentes aprovadas.
- KR4: business case revisado por Finanças com custo observado, benefício incremental e intervalo de confiança.
- KR5: decisão formal de escalar, iterar, reposicionar ou interromper.

## 4. Dicionário de KPIs

### 4.1 Produto e adoção

| KPI | Fórmula/definição | Owner | Frequência | Target inicial/status |
|---|---|---|---|---|
| Activation Rate | Empresas com primeira tarefa de valor concluída ÷ empresas elegíveis que iniciaram onboarding | PM + Analytics | Semanal | ≥60% proposto |
| Time to Value (TTV) | Mediana entre primeiro acesso e primeira ação qualificada | PM + UX | Semanal | reduzir ≥30% vs baseline |
| DAU/WAU/MAU | Usuários distintos ativos por dia/semana/mês | Product Analytics | Diário/mensal | baseline por persona |
| Feature Adoption | Usuários elegíveis que usam recurso ÷ elegíveis | PM | Semanal | por funcionalidade |
| Task Completion Rate | Tarefas com critério de aceite concluído ÷ tarefas iniciadas | PM + QA | Semanal | ≥80% proposto |
| Recommendation Acceptance | Recomendações aprovadas ÷ recomendações revisadas | PM + Domain SME | Semanal | baseline; alvo ≥60% hipótese |
| Human Override Rate | Recomendações editadas/rejeitadas por humano ÷ recomendações revisadas | AI PM + Domain SME | Semanal | investigar, não minimizar a qualquer custo |
| Funnel Conversion | Conversões entre eventos da jornada | PM + Analytics | Semanal | meta por etapa |
| Retention Cohort | Empresas ativas na janela ÷ coorte ativada original | PM + CS | 30/60/90/180 dias | baseline por segmento |

**Nota:** DAU/MAU pode ser inadequado como North Star para um produto financeiro B2B com uso episódico. Medir conclusão e recorrência de tarefas que importam para o cliente.

### 4.2 Cliente e experiência

| KPI | Fórmula/definição | Owner | Frequência | Target inicial/status |
|---|---|---|---|---|
| NPS | % promotores (9–10) − % detratores (0–6) | CX + PM | Trimestral e por marco | baseline antes de target |
| CSAT | Respostas positivas ÷ respostas válidas ×100, ou média 1–5 com escala separada | CX | Por tarefa | ≥4,3/5 hipótese |
| CES | Média da escala de esforço (documentar sentido) | CX + UX | Jornadas críticas | melhora vs baseline |
| Complaint Rate | Reclamações válidas ÷ usuários/contatos elegíveis | CX + Compliance | Semanal | sem piora |
| Opt-out Rate | Opt-outs ÷ contatos enviados/autorizados | CRM + Compliance | Por canal | meta conforme política |
| First Contact Resolution | Casos resolvidos no primeiro contato ÷ casos fechados | Suporte | Mensal | baseline/SLA |
| Customer Effort to First Value | Esforço declarado/tempo até tarefa de valor | CX + PM | Mensal | reduzir vs baseline |

Sempre reportar NPS com n, taxa de resposta, período, perfil dos respondentes e coorte. Evitar questionários excessivos.

### 4.3 Receita, retenção e unit economics

| KPI | Fórmula/definição | Owner | Frequência | Observação |
|---|---|---|---|---|
| Logo Churn | Clientes cancelados ÷ clientes ativos no início do período | CS + Financeiro | Mensal | só com base contratada |
| GRR | (MRR inicial − churn − contração) ÷ MRR inicial | Financeiro | Mensal | exclui expansão |
| NRR | (MRR inicial − churn − contração + expansão) ÷ MRR inicial | Financeiro | Mensal | inclui expansão, exclui novos logos |
| MRR/ARR | Receita recorrente mensal/anualizada | Financeiro | Mensal | distinguir ARR contratado e realizado |
| ARPA | Receita recorrente ÷ clientes pagantes | Financeiro | Mensal | segmentar por plano |
| CAC | Custos de aquisição atribuíveis ÷ novos clientes pagantes | Marketing + Finanças | Trimestral | incluir pessoas/canais |
| LTV | Margem de contribuição esperada durante vida do cliente | Finanças + CS | Trimestral | explicitar modelo e churn |
| LTV/CAC | LTV ÷ CAC | Finanças | Trimestral | considerar payback e incerteza |
| CAC Payback | CAC ÷ margem de contribuição mensal por cliente | Finanças | Trimestral | meses |
| Gross Margin | (Receita − custos diretos do serviço) ÷ receita | Finanças + Tech | Mensal | incluir cloud, IA, fornecedores e operação |
| ROI | (benefício incremental atribuível − investimento) ÷ investimento ×100 | Sponsor + Finanças + PM | Trimestral | cliente PME e Serasa Experian são cálculos separados |
| Payback Period | Investimento acumulado ÷ benefício líquido periódico | Finanças | Trimestral | usar fluxo de caixa e cenários |

**Regra de atribuição:** recebimento que pertence à PME não é receita da Serasa Experian. O fornecedor captura valor conforme o modelo comercial acordado (assinatura, serviço, eficiência, cross-sell etc.). Para provar recuperação incremental, usar grupo comparável, baseline, período, regra de conciliação e controle de fatores externos.

### 4.4 Inteligência artificial e agentes

| KPI | Fórmula/definição | Owner | Frequência | Target inicial/status |
|---|---|---|---|---|
| AI Task Success | Casos do eval set aprovados ÷ casos avaliados | AI Lead + Domain SMEs | Por release | ≥95% proposto |
| Intent Recognition | Intenções corretas ÷ intenções anotadas | AI Lead | Por release | baseline |
| Tool Calling Success | Tools concluídas com resultado esperado ÷ calls iniciadas | AI Engineer | Diário | ≥99% proposto |
| Tool Selection Accuracy | Tools adequadas selecionadas ÷ decisões avaliadas | AI Lead | Por release | baseline |
| Groundedness | Respostas sustentadas por dados/fontes disponíveis ÷ respostas avaliadas | AI QA | Por release | target calibrado |
| Factual Accuracy | Afirmações corretas ÷ afirmações verificadas | AI QA + SMEs | Por release | target calibrado |
| Hallucination/Unsupported Claim Rate | Respostas com afirmação incorreta ou sem suporte ÷ respostas avaliadas | AI QA | Por release | tendência decrescente; tolerância por risco |
| Fallback Rate | Sessões em fallback ÷ sessões elegíveis a LLM | AI Lead + SRE | Diário | baseline; sempre explícito |
| Human Intervention/Override | Sessões ou recomendações corrigidas por humano ÷ avaliadas | PM + AI Lead | Semanal | monitorar por motivo |
| Prompt Injection Resistance | Ataques mitigados ÷ testes adversariais | Security + AI Lead | Por release | sem falha crítica |
| Cost per Session | Custo de tokens, tools e infraestrutura atribuível ÷ sessões | FinOps + AI Lead | Diário/mensal | budget aprovado |
| Cost per Successful Task | Custo atribuído ÷ tarefas concluídas corretamente | FinOps | Mensal | budget aprovado |
| Latency P50/P95/P99 | Percentis de tempo fim-a-fim; separar modelo, tool e agente | Tech Lead/SRE | Diário | SLO por tarefa |

O eval set deve ser versionado por domínio, classe de risco, modelo, prompt e tool schema. Julgamento automático do próprio LLM não deve ser o único critério: combinar testes determinísticos, revisão de especialistas e amostras humanas.

### 4.5 Engenharia, qualidade e operação

| KPI | Fórmula/definição | Owner | Frequência |
|---|---|---|---|
| Deployment Frequency | Deploys em produção por período | Tech Lead | Mensal |
| Change Lead Time | Tempo entre commit aceito e produção | DevEx | Mensal |
| Change Failure Rate | Deploys que exigem hotfix/rollback/incidente ÷ deploys | Tech Lead/SRE | Mensal |
| Failed Deployment Recovery Time | Tempo para restaurar deploy malsucedido | SRE | Por incidente |
| Deployment Rework Rate | Deploys não planejados para corrigir problemas | Tech Lead | Mensal |
| Availability | Tempo disponível ÷ tempo elegível | SRE | Mensal |
| API Success/Error Rate | Respostas válidas/erros por rota e status | Backend | Diário |
| Latency P50/P95/P99 | Tempo de resposta por rota | SRE | Diário |
| Escaped Defects | Defeitos identificados após release | QA + PM | Por release |
| Regression Rate | Regressões ÷ fluxos testados ou releases | QA | Por release |
| MTTA | Tempo médio até reconhecer incidente | Operações | Por incidente |
| MTTR | Tempo médio até restaurar serviço | SRE/Operações | Por incidente |
| Backlog Aging | Idade dos tickets abertos por severidade | Suporte | Semanal |
| Reopen Rate | Chamados reabertos ÷ chamados fechados | Suporte | Mensal |
| SLA Compliance | Chamados atendidos no SLA ÷ chamados elegíveis | Operações | Mensal |
| Cloud/Infra Cost | Custos Vercel, storage, logging, network e serviços | FinOps | Mensal |

DORA ajuda a medir velocidade e estabilidade, mas os resultados devem ser comparados dentro do mesmo contexto de serviço/equipe. SLI é medida, SLO é objetivo, SLA é compromisso contratual.

### 4.6 Segurança, privacidade e governança

| KPI/guardrail | Regra | Owner | Frequência |
|---|---|---|---|
| Ação externa sem aprovação | Zero | Product + Security + Operations | Contínua |
| Incidente crítico de dados | Zero tolerado; escalar imediatamente | Security/DPO | Contínua |
| Segredo em código/log | Zero | Tech Lead/Security | CI + contínua |
| Acesso indevido confirmado | Zero | IAM/Security | Contínua |
| Dados sem finalidade/base legal | Zero | Privacy/Legal | Por integração |
| Tenant isolation | Testes negativos e positivos aprovados | Architecture/Security | Por release |
| Auditoria de decisão | 100% dos eventos críticos com actor, policy, version, timestamp e evidence ref | Product + Security | Por release |
| Opt-out/supressão por canal | Cumprimento integral | Compliance/CRM | Contínua |
| Vulnerabilidades P0/P1 | Zero abertas no Go Live | Security | Por release |
| RIPD/DPIA e privacy review | Avaliar aplicabilidade e concluir gates exigidos | DPO/Legal | Por piloto/produto |

A demonstração não é RBAC, SSO, tenant isolation nem auditoria append-only. Essas capacidades precisam existir no backend corporativo antes de uso multiempresa real.

## 5. Semáforos e regras de interpretação

- **Verde:** dentro do target aprovado e sem risco material.
- **Amarelo:** desvio controlável, tendência adversa ou dependência em risco; owner e plano corretivo requeridos.
- **Vermelho:** meta crítica comprometida, guardrail violado, incidente material ou Go/No-Go bloqueado.
- **Cinza/A medir:** instrumentação, baseline ou amostra ainda insuficiente.
- **Azul/Demonstrativo:** dado sintético ou ambiente de demonstração; não é produção nem resultado real.

Semáforo não substitui a tendência, confiança estatística, intervalo de confiança, tamanho da amostra e análise qualitativa.

## 6. Responsabilidades (RACI resumido)

| Entrega/indicador | Accountable | Responsible | Consulted |
|---|---|---|---|
| Visão, OKRs, roadmap, NSM | Sponsor executivo | PM | Comercial, Finanças, CX, Tech |
| Produto, adoção, NPS/CSAT | Head de Produto | PM + CX/Analytics | Vendas, Operações |
| Arquitetura, SLO, DORA | Head de Tecnologia | Tech Lead/SRE | Security, Produto |
| Eval set e qualidade de agente | Head de IA | AI Lead/AI QA | Domain SMEs, Produto |
| Dados, conciliação e ROI | Finanças/Business Owner | Data/Analytics + Finanças | PM, Operações |
| LGPD, security, access | DPO/CISO/Legal conforme governança | Security/Privacy/IAM | Produto, Engenharia |
| Go Live/rollout | Sponsor/Service Owner | PM + Tech Lead + Release Manager | QA, Ops, Security |
| Sustentação e incidentes | Service Owner | SRE/Operações/Support | Produto e Engenharia |

O PM coordena integração e decisão de produto; não substitui aprovações formais de Segurança, Jurídico, Privacidade, Finanças ou operação.

## 7. Níveis de reporte

| Público | Frequência | Conteúdo |
|---|---|---|
| Squad/Operação | Diário/semanal | deploys, backlog, testes, API, latency, incidents, fallback, tool failures, fila HITL |
| Gestão | Semanal/mensal | KRs, roadmap, activation, TTV, uso, qualidade IA, custos, riscos e plano |
| Diretoria | Mensal | adoção, satisfação, retenção, receita, ROI, margem, SLO, risco material e forecast |
| Alta gestão/Comitê | Trimestral | tese de mercado, crescimento, retorno do capital, diferenciação, riscos, investimento e decisão escala/pivot/stop |

Todo relatório deve conter: meta, realizado, variação, tendência, confiança, segmentação, fonte, owner, causa, ação corretiva e decisão requerida.

## 8. Cadência de rituais

| Ritual | Cadência | Saída obrigatória |
|---|---|---|
| Daily técnica | Diária | bloqueios, prioridade, incidente |
| AI Quality Review | Semanal | regressões, amostras, evals, prompt/tool changes |
| Product Review | Semanal | funil, feedback, hipóteses, decisões de backlog |
| Delivery Review | Quinzenal | scope, dependências, qualidade, previsibilidade |
| Security/Privacy Review | Quinzenal/mensal e por release | riscos, controles, aprovações |
| Go/No-Go | Por release | decisão assinada, evidências, rollback |
| Hypercare | Diário durante janela | estabilidade, incidentes, feedback e saída |
| Business Review | Mensal | KPIs, custo, benefício, forecast e ações |
| Executive Review | Trimestral | estratégia, investimento, riscos e escala |

## 9. Ciclo de vida: POC, MVP, piloto, release, rollout e sustentação

### Discovery
Problema, personas, JTBD, pesquisa, sizing, benchmark, business case inicial e baseline.

### POC
Prova técnica e de IA com dados sintéticos/permitidos, critérios de sucesso, eval set e threat model. Não confundir demo funcional com prova comercial.

### MVP
Jornada mínima de valor com autenticação apropriada ao público de teste, fonte de dados versionada, consentimento, HITL, observabilidade, contratos de API, suporte e critérios de aceite.

### Piloto
5–10 PMEs para discovery/pilot design é a proposta inicial; quantidade final deve refletir segmento, poder estatístico e custo. Definir grupo/controle ou desenho pareado, baseline, janela de conciliação, exclusões e guardrails.

### Release e rollout
Feature flags, coortes de habilitação, canary quando aplicável, verificação por segmento, rollback e aumento gradual. Avançar apenas quando cohort atual cumpre SLO/guardrails.

### Sustentação
Runbooks, plantão, classificação de severidade, suporte, incident/problem/change management, backup/restore, capacity planning, cost management, versionamento de modelos e revisão de riscos.

## 10. Go Live / Go-No-Go

| Gate | Evidência mínima | Bloqueio |
|---|---|---|
| Produto/negócio | escopo, KPI, owner, aceite, público e comunicação aprovados | requisito crítico sem owner |
| Dados | origem, autorização, qualidade, identidade, reconciliação e retenção | dado sem finalidade/base legal |
| IA | evals, tools allowlisted, fallback, versionamento, limites e human override | falha crítica/grounding insuficiente |
| Engenharia | CI, unit/integration/contract/E2E, performance, rollback | P0/P1 aberto ou teste crítico falho |
| Security/Privacy | threat model, privacy review, IAM, segredos, logs e acessos | risco crítico sem mitigação |
| Operação | dashboards, alertas, SLO, runbook, suporte, plantão e continuidade | serviço sem responsável operacional |
| Go/No-Go | aprovações registradas, plano de rollback e evidências | aprovação ausente |

Hypercare deve ter duração e saída definidas; não encerrar apenas porque o deploy está READY.

## 11. GTM e experimentação competitiva

### Contexto de mercado validado em dezembro de 2026
- Sebrae reportou mais de 24 milhões de pequenos negócios ativos em 2026; 96% dos negócios e 26,5% do PIB em fontes públicas recentes. Pequenas empresas geraram 80% dos novos postos de trabalho em 2025 (ver fontes oficiais).
- Serasa Experian publicou que em outubro/2026 havia 9,5 milhões de empresas inadimplentes, 9,0 milhões das quais micro e pequenas; variação anual de 9,7% para MPEs.
- Demanda empresarial por crédito cresceu 9,8% em 2025; alta de 10% entre MPEs.
- Em 03/12/2026, Serasa Experian anunciou agente de IA no Serasa Recupera para recomendar abordagem amigável ou negativação a partir de Score/perfil e dados da dívida.
- Em 15/12/2026, anunciou app Serasa Empresas reunindo Descomplica, Limpa Nome, agentes de IA para fluxo de caixa/cobrança, insights e ações.
- Implicação: “IA para cobrança” e “dashboard financeiro” não são diferencial exclusivo. Hipótese de posicionamento do X: camada transversal de contexto + caixa + recebíveis + contestação + risco operacional + planos com HITL, complementar a produtos de bureau/ERP/cobrança. Precisa de validação com PMEs e com os donos do portfólio interno.

### Experimentos propostos
1. **Processo atual vs. X:** tempo até ação qualificada, taxa de conclusão, esforço, erros e satisfação.
2. **Dashboard A/B:** cards/KPIs vs. composição visual/aging/cenários; medir compreensão, tempo para detectar prioridade e avanço para detalhes.
3. **X vs. produtos adjacentes:** tarefas equivalentes no processo atual, Serasa Empresas/Descomplica, Serasa Recupera e ERP/cobrança relevante; somente com acesso, autorização e condições comparáveis. Se não houver randomização possível, usar benchmark controlado de tarefas, avaliadores cegos e declarar limites.
4. **Explicação curta vs. explicação detalhada:** compreensão, confiança calibrada, edição/aprovação, erro e custo.

Antes de testar, definir hipótese, segmento, unidade de randomização (empresa/usuário), baseline, efeito mínimo relevante, tamanho de amostra via análise de poder, duração, regra de parada, guardrails, intervalos de confiança e decision log. Não alegar significância estatística sem dados suficientes.

### Guardrails de experimentos
- Nenhuma ação externa sem aprovação humana válida.
- Nenhuma decisão restritiva/negativa automática de crédito.
- Contatos apenas com base legal, consentimento e supressão de opt-out.
- Sem dados sensíveis em experimentos sem controles apropriados.
- Monitorar reclamação, opt-out, disparidade por segmento, erro, fallback e custo.
- Nenhum concorrente é testado por scraping ou acesso não autorizado.

## 12. Instrumentação mínima e fontes de verdade

Eventos de produto:
- onboarding_completed
- first_analysis_completed
- tool_call_started
- tool_call_succeeded
- tool_call_failed
- insight_presented
- insight_edited
- insight_approved
- insight_rejected
- counterproposal_submitted
- human_handoff_created
- outcome_reconciled

Eventos adicionais:
- agent_mode_selected
- agent_task_completed
- human_override_recorded
- customer_feedback_submitted
- integration_sync_succeeded
- integration_sync_failed
- security_guardrail_triggered
- plan_execution_confirmed

Cada evento deve ter tenant/empresa pseudonimizado, user pseudonimizado/role, event timestamp, product version, model version, prompt version, tool schema, environment, status e evidence reference. Não registrar PII/prompt bruto por padrão.

Três fontes:
1. Product analytics: ativação, funil, retenção, feedback e adoção.
2. Observabilidade: traces, logs redigidos, latência, erro, fallback, token/custo e incidentes.
3. Fonte financeira autorizada: execução aprovada, pagamentos, baixa e conciliação de recebimentos.

Preferências e planos no localStorage não equivalem a telemetria corporativa, trilha imutável ou armazenamento multi-tenant.

## 13. Aplicação ao estado atual do Experian Strategy AI

### Fatos da demonstração
- 24 PMEs sintéticas.
- 18 títulos vencidos: R$ 291.900.
- 6 títulos a vencer: R$ 60.500.
- Total: R$ 352.400.
- 2 registros com contestação explícita.
- Caixa agregado hipotético da PME referência: R$ 82.000; obrigações de curto prazo R$ 98.000; saídas 30 dias R$145.000.
- A hipótese matemática de +5 p.p. sobre R$291.900 equivale a R$14.595; não é recuperação, probabilidade, previsão ou ROI.

### Não medido / não comprovado
Adoção real, NPS, CSAT, CES, churn, NRR, receita, CAC, LTV, ROI, recuperação conciliada, qualidade preditiva, precisão do score, custo real por sessão, chamadas LLM reais de ponta a ponta e qualidade acústica em dispositivos-alvo.

### Gaps de produção
Multi-tenancy, isolamento de dados, SSO/RBAC, persistência central, auditoria append-only, conectores ERP/CRM/bureau homologados, telemetria corporativa, privacy review, avaliações de IA/red team, suporte/plantão e E2E de ponta a ponta.

## 14. Recomendação de gestão

**Avançar para discovery e piloto controlado; não ampliar autonomia ou prometer ROI antes da evidência.** Antes de scale-up: completar E2E/browser e teste conversacional real autorizado, validar 5–10 PMEs, instrumentar baseline e resultados conciliados, confirmar posicionamento no portfólio Serasa Empresas/Descomplica/Recupera e fechar arquitetura corporativa de tenant/IAM/auditoria/LGPD.

## 15. Referências públicas e metodológicas

- Sebrae, “Pequenos negócios somam 24 milhões de empresas ativas” (26/06/2026): https://agenciasebrae.com.br/dados/pequenos-negocios-somam-24-milhoes-de-empresas-ativas/
- Sebrae, Relatório de Gestão 2025 (indicadores de 24,1 milhões, 96%, 26,5% PIB e 80,5% das vagas de 2025): https://api-lai.sebrae.com.br/ArquivosPortalLai/Nacional/Presta%C3%A7%C3%A3o%20de%20Contas/20260323_Rel_GestaoSebraeNacional_2025_v13.pdf
- Serasa Experian, Indicadores Econômicos, inadimplência empresas/MPE, outubro/2026: https://www.serasaexperian.com.br/conteudos/indicadores-economicos/
- Serasa Experian, Demanda de crédito empresarial 2025 (+9,8%; MPE +10%, publicada 25/02/2026): https://www.serasaexperian.com.br/sala-de-imprensa/indicadores/busca-das-empresas-por-credito-tem-alta-de-quase-10-em-2025-aponta-serasa-experian
- Serasa Experian, agente IA do Serasa Recupera (03/12/2026): https://www.serasaexperian.com.br/sala-de-imprensa/pmes/serasa-experian-lanca-agente-de-ia-que-recomenda-estrategia-de-cobranca-para-pmes/
- Serasa Experian, app Serasa Empresas / Descomplica (15/12/2026): https://www.serasaexperian.com.br/sala-de-imprensa/pmes/serasa-experian-lanca-app-que-reune-gestao-financeira-e-negociacao-de-dividas-para-pmes/
- DORA: https://dora.dev/capabilities/
- NIST AI RMF: https://www.nist.gov/itl/ai-risk-management-framework
- ANPD, RIPD: https://www.gov.br/anpd/pt-br/assuntos/assuntos-regulatorios/relatorio-de-impacto-a-protecao-de-dados-pessoais-ripd



## 16. Comercialização, billing, Revenue Operations e MLOps/LLMOps

A comercialização proposta é B2B2SMB: a Serasa Experian vende/contrata/fatura o produto no seu portfólio PME; o CNPJ/tenant PME é cliente e usuário. X deve ser posicionado como add-on ou bundle integrado ao Serasa Empresas, sujeito a aprovação do Product Line Owner e análise de canibalização. Ver plano detalhado em docs/commercial/GO_TO_MARKET_BILLING_MLOPS_LLMOPS.md.

### Modelo comercial resumido
- ICP por porte, maturidade financeira, recorrência/volume de recebíveis e capacidade de onboarding.
- Canais: self-service/in-app, inbound educativo, inside sales, Customer Success e parceiros/embedded aprovados.
- Oferta: assinatura por CNPJ/mês + franquia de Tarefas Qualificadas X + créditos pré-pagos opcionais; overage pós-pago apenas com opt-in e teto de gasto.
- A unidade de cobrança é uma tarefa de valor de catálogo, não tokens; somente sucesso verificável e elegibilidade contratual geram consumo faturável.
- Preços públicos do portfólio Serasa são contexto para evitar sobreposição, não pricing autorizado do X.

### Indicadores adicionais
- MRR/ARR, ARPA, attach rate, trial-to-paid, win rate, pipeline coverage, CAC, CAC payback, expansion MRR.
- Logo churn, GRR, NRR, churn voluntário/involuntário, motivos de cancelamento e reativação.
- Gross margin, contribution margin, cost-to-serve, COGS por tarefa bem-sucedida, custo por tenant.
- Billing Accuracy, Revenue Leakage, Metering Reconciliation Gap, refund/credit rate, dunning recovery e dispute rate.
- TQX billable volume, uso de franquia, overage opt-in e consumo próximo do limite.

### Billing controls
Catálogo e entitlements → metering de eventos no backend → ledger append-only/idempotente → rating por versão de preço → invoice preview → integração fiscal/ERP/PSP homologada → reconciliação consumo/invoice/pagamento. Falha de metering/ledger bloqueia cobrança variável; correções são lançamentos compensatórios auditáveis. Cancelamento diferencia churn voluntário, involuntário, downgrade e pausa, com data efetiva, exportação, retenção/apagamento e política sem dark patterns.

### MLOps/LLMOps controls
Model/prompt/dataset registry; lineage; eval set; shadow/canary/rollback; drift, fairness e performance; tool allowlist/schema/version; tracing fim-a-fim; input/output/cached/reasoning token usage quando retornados; latency/errors/retries; custo por sessão/tenant/tarefa; guardrails de prompt injection, PII/DLP e budgets; revisão humana e feedback controlado.

**Limite do protótipo:** a nova aba Comercial & Billing é blueprint e simulador local de unit economics. Ainda não existe captura de consumo multi-tenant, usage ledger, invoice, gateway/ERP/PSP, cobrança ou cancelamento real. Não habilitar faturamento a cliente a partir do frontend demonstrativo. Requer gates Financeiro, Pricing, Fiscal/Jurídico, Security/Privacy, Billing Ops e Technology.

