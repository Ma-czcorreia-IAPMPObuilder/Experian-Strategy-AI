# Plano Comercial, Monetização, Billing, MLOps e LLMOps — Experian Strategy AI | Agente X

**Versão:** 1.0 · **Data:** 18/12/2026 · **Status:** proposta para aprovação de Produto, Pricing, Comercial, Finanças, Fiscal/Jurídico, Segurança, Dados e Tecnologia.

> **Contexto de comercialização:** o modelo de venda é B2B2SMB: o Experian Strategy AI será um produto comercial da Serasa Experian, vendido a micro e pequenas empresas no ecossistema PME. A Serasa Experian será responsável pela comercialização e faturamento; a PME é cliente e usuária. Este documento define a estratégia-alvo e os controles para validação, venda, faturamento, consumo, margem e escala. Preços, limites, tributos, meios de pagamento e sistemas corporativos precisam de decisão formal; nenhum preço é ativado por este protótipo.

## 1. Tese comercial e posicionamento

### 1.1 Papel da Serasa Experian
A Serasa Experian é a empresa vendedora, contratante, faturadora e responsável pelo relacionamento comercial/serviço. A PME é a cliente pagante e usuária do produto. O produto deve ser distribuído preferencialmente dentro da jornada Serasa Empresas, com login, catálogo, atendimento, cobrança e políticas corporativas consistentes.

**Posicionamento:** copiloto de gestão e decisão financeira que combina contexto de recebíveis, caixa, risco operacional e preparação de planos explicáveis com revisão humana. É potencialmente complementar a Descomplica, Serasa Recupera, consultas/monitoramento e demais ofertas PME.

**Não prometer:** recuperação garantida, redução de inadimplência, score ou crédito aprovado, consultoria contábil, conciliação bancária automática, ROI garantido, automação de cobrança externa ou decisão automática de negativação.

### 1.2 Mercado e portfólio existente
- Em 15/12/2026, a Serasa Experian anunciou o app Serasa Empresas reunindo Descomplica, Limpa Nome, consulta/monitoramento de CNPJ, Score Explainer com IA, conteúdo e recursos para a jornada PME.
- Em 03/12/2026, anunciou agente de IA do Serasa Recupera, que recomenda estratégia de recuperação com base no perfil e dados da dívida.
- A página pública de planos pós-pagos consultada em 18/12/2026 apresenta três ofertas existentes: Essencial (R$130/mês), Controle (R$323/mês) e Controle Total (R$390/mês). **São preços publicados para as ofertas existentes, não preços do X.**
- A página de ofertas PME também apresenta serviços avulsos/pacotes de créditos, mostrando que assinatura e compra por pacote convivem no portfólio.

Implicação: evitar SKU concorrente sem alinhamento. O desenho inicial é **add-on integrado / bundle / upgrade dentro do catálogo Serasa Empresas**, com attach rate, retenção incremental, receita incremental e canibalização medidos pelo Product Line Owner.

## 2. Modelo de negócio e canais de venda

### 2.1 ICP e segmentação
Segmentos a testar:
1. Microempresas com proprietário financeiro-operacional: onboarding simples, baixo volume, experiência self-service e educação.
2. Pequenas empresas com carteira recorrente: maior recorrência de recebíveis, cobrança e necessidade de priorização.
3. PME com financeiro estruturado: múltiplos usuários, controles de aprovação, maior volume e necessidade de integração.
4. Contabilidades, associações, franquias e parceiros: canal potencial multiempresa, exigindo separação por tenant e contratos próprios.

Variáveis de segmentação: porte, setor, região, maturidade digital, recorrência e concentração de recebíveis, volume mensal de tarefas, número de usuários/CNPJs, necessidade de dados externos e perfil de suporte. Não inferir propensão, preço ou risco por atributo sensível.

### 2.2 Canais e motions
| Canal | Papel | Métricas de gestão |
|---|---|---|
| In-app/self-service | Cross-sell contextual no app Serasa Empresas; descoberta, trial, upgrade e contratação digital | impressions, CTR, start trial, conversion, activation, attach rate |
| Inbound/educação | Conteúdo, webinars, SEO e campanhas de gestão de caixa/recebíveis | qualified leads, CAC, conversion, assisted revenue |
| Inside sales | PME de maior complexidade/volume; demonstração orientada a JTBD | lead-to-opportunity, win rate, sales cycle, ACV, CAC |
| Customer Success | Onboarding, adoção, resultado, renovação, redução de churn e expansão | TTV, adoption, health score, GRR, NRR, expansion |
| Parceiros/embedded | Contadores, ERPs e canais autorizados; distribuição e implantação | partner-sourced pipeline, activation, attach, margin split |

A contratação precisa explicitar quem presta suporte, quem é o merchant of record, titularidade de dados, papéis LGPD, SLA, regras comerciais e fluxo de contestação.

### 2.3 Funil de receita
Visitante/lead → lead qualificado → trial/demo → contrato/checkout → onboarding concluído → primeiro valor → uso recorrente → renovação → expansão.

Critério de ativação recomendado: primeira tarefa de valor concluída e compreendida pelo cliente, não apenas login, prompt ou resposta gerada.

### 2.4 Playbooks
- **Venda consultiva:** diagnosticar o processo atual, quantificar tempo e retrabalho com baseline, demonstrar uma tarefa da PME e apresentar limites/guardrails.
- **Trial/piloto:** prazo, escopo, limite de consumo, dados autorizados, critérios de sucesso, owner, suporte e regra de conversão ao contrato devem ser informados antes do início.
- **Onboarding:** ativação de CNPJ/tenant, papéis, consentimento/base legal, conexão/importação segura, treinamento curto, primeira análise e revisão de uma recomendação.
- **Adoption/CS:** alertar uso baixo, erro de integração, gasto próximo do limite, queda de qualidade, excesso de tickets e não atingimento de valor.
- **Renewal:** mostrar uso, objetivos atingidos, resultado conciliado e custos; não apresentar simulação como economia/receita real.
- **Expansion:** upgrade, seats, novos CNPJs, pacotes adicionais e integrações com consentimento e proposta explícita.

## 3. Packaging, pricing e modelo de cobrança

### 3.1 Estrutura de oferta proposta
| Pacote | Segmento/valor | Estrutura comercial (hipótese) |
|---|---|---|
| Essencial / Start | PME iniciando controle e organização | Assinatura por CNPJ/mês com franquia de tarefas qualificadas |
| Gestão / Plus | Uso recorrente de caixa, recebíveis, análises e planos | Assinatura + franquia média + pacotes pré-pagos |
| Avançado / Pro | Mais usuários, volume e processos governados | Assinatura + franquia alta + excedente pós-pago com opt-in e teto |
| Corporate/Parceiro | Redes, contabilidades, franquias e embedded | Contrato anual/mínimo de consumo, CNPJs/unidades, API, SSO/RBAC e suporte contratado |

Nomes finais e relacionamento com os atuais Essencial/Controle/Controle Total precisam ser definidos em catálogo comum; a tabela acima é de arquitetura, não lançamento aprovado.

### 3.2 Unidade de valor e bilhetagem
Não repassar tokens brutos de LLM à PME. Criar uma unidade comercial legível, por exemplo **Tarefa Qualificada X (TQX)**:
- Uma operação de valor definida no catálogo (ex.: análise de carteira, cenário, relatório ou plano) consome TQX conforme regra versionada.
- Peso por classe de complexidade deve refletir custo esperado e valor, ser estável durante o período contratado e estar visível no catálogo.
- Uma tarefa é faturável apenas quando satisfaz critério de sucesso verificável e status de billing elegível.
- Erro, timeout, duplicidade, retry interno, cancelamento técnico e fallback acionado por falha do provedor não devem gerar cobrança duplicada; política de fallback precisa estar no contrato.
- Operações não solicitadas, testes internos, health checks, evals, red-team e tráfego de suporte não são faturados à PME.
- Correção de evento acontece por crédito/estorno compensatório rastreável; nunca editar silenciosamente o ledger.

### 3.3 Modelo de monetização
Recomendação para validar: **híbrido — assinatura por CNPJ + franquia inclusa + créditos pré-pagos opcionais + excedente pós-pago somente com opt-in e limite de gasto**.
- A assinatura dá previsibilidade e captura valor contínuo.
- A franquia reduz fricção e simplifica comparação de planos.
- Pacotes pré-pagos cobrem picos de uso e evitam surpresa.
- O excedente pós-pago só é liberado quando o responsável aceita preço unitário e teto; notificações em 50%, 80%, 100% da franquia.
- Bloqueio ou redução de capacidade ao atingir limite precisa ser explicado e permitir upgrade/pacote; funções essenciais de exportação e acesso a histórico contratado devem ter tratamento próprio.
- Evitar cobrança percentual do valor da dívida/recuperação na fase inicial. Atribuição causal, ética de incentivo, contratos e regulação tornam esse modelo mais complexo.

### 3.4 Pricing e guardrails
O preço deve considerar:
1. willingness-to-pay por segmento e pesquisa de preço;
2. valor percebido e alternativa/processo substituído;
3. custo variável por TQX, por tenant e por plano;
4. gross margin e contribution margin;
5. CAC payback, churn, expansão e custo de suporte;
6. portfólio Serasa atual, desconto, canal, impostos e canibalização.

Fórmulas:
- MRR = mensalidades recorrentes contratadas + receita recorrente de add-ons.
- ARR run-rate = MRR × 12 (não confundir com receita contábil realizada).
- COGS = IA/LLM + dados/APIs + canais + infraestrutura variável + operação variável.
- Gross Margin % = (Receita líquida − COGS) ÷ Receita líquida × 100.
- Contribution Margin = Receita líquida − COGS − comissões/taxas variáveis.
- CAC = despesas atribuíveis de vendas e marketing ÷ novos clientes pagantes.
- CAC Payback = CAC ÷ contribuição mensal por novo CNPJ.
- GRR = (MRR inicial − churn − contração) ÷ MRR inicial.
- NRR = (MRR inicial − churn − contração + expansão) ÷ MRR inicial.
- LTV = margem de contribuição esperada por cliente ao longo da vida; fórmula/coorte deve declarar churn e horizonte.
- Logo Churn = CNPJs cancelados no período ÷ CNPJs pagantes ativos no início do período.
- Revenue Leakage = consumo faturável validado sem linha de invoice correspondente ÷ consumo faturável validado.
- Billing Accuracy = linhas faturadas corretamente ÷ linhas faturadas amostradas.

Nunca incluir impostos recuperáveis, descontos, taxas de adquirência, chargebacks, refund, crédito/estorno ou comissionamento de forma implícita. Definir políticas e plano de contas com Finanças.

### 3.5 Simulador de unit economics
A aba Gestão & Performance contém um simulador local sem persistência ou transmissão. Inputs: preço mensal, CNPJs ativos, custo de LLM, dados/canais, infraestrutura/suporte, Opex fixo e CAC. Outputs: MRR, ARR run-rate, COGS, gross margin, contribuição e CAC payback. Os campos estão zerados por padrão; não constituem preço recomendado nem estimativa de resultado.

## 4. Billing, faturamento, pagamento e cancelamento

### 4.1 Componentes-alvo
1. Catálogo comercial: SKU, versão de preço, vigência, plano, franquia, limites, desconto, impostos e condições.
2. Entitlement service: o que cada tenant pode acessar/consumir, com feature flags e limites.
3. Metering service: captura de eventos faturáveis no servidor, não no navegador.
4. Immutable usage ledger: evento original, idempotency key, status e event correction/credit entry.
5. Rating engine: agrega por CNPJ, SKU e período; aplica franquia e tabela de preço vigente.
6. Invoice preview: estimativa e explicação da cobrança antes do fechamento.
7. Billing/ERP adapter: integração com plataforma corporativa já aprovada; este case não escolhe nem integra fornecedor.
8. Fiscal e pagamentos: documento fiscal, Pix/boleto/cartão conforme catálogo e contrato; tokenização/PSP gerenciado sem armazenar cartão.
9. Collections/dunning: retry limitado, comunicação, grace period, suspensão proporcional e reativação.
10. Reconciliation: consumo × ledger × rating × invoice × recebimento, por período e tenant.

### 4.2 Esquema de evento mínimo
event_id, idempotency_key, tenant_id pseudonimizado, contract_id, sku_id, plan_version, entitlement_version, feature, operation, request_id, trace_id, event_timestamp, status, billable_flag, billable_reason, quantity, unit, usage_period, model_provider, model_requested, model_response, model_version, prompt_version, input_tokens, output_tokens, cached_tokens, reasoning_tokens quando informados pelo provedor, tool_name/version, retry_count, duration_ms, provider_cost, cost_currency, pricing_table_version, environment.

O ledger deve ser imutável/append-only do ponto de vista da aplicação. Deduplicar pelo identificador/idempotency key; corrigir por lançamento compensatório. Guardar origem e versão do rate card. Usar timestamp com fuso UTC e normalização do período.

### 4.3 Fechamento e ciclo de invoice
- Abrir período e capturar eventos com estado pending.
- Validar sucesso, billable reason, entitlement e idempotência.
- Consolidar por tenant, SKU e período; reconciliar consumo com custo do provedor.
- Aplicar franquia/pack/overage e desconto autorizado.
- Gerar invoice preview; apresentar tarefa/unidade, quantidade, franquia, adicional, desconto, tributos e total.
- Fechar período, gerar cobrança/documento fiscal pela plataforma corporativa e gravar IDs externos.
- Conciliar pagamento, chargeback, refund, crédito e inadimplência.
- Fechar auditoria e entregar relatório ao cliente e Finance Ops.

**Falha de metering ou ledger:** fail-closed para cobrança variável. Buffer/reprocessamento seguro pode reconstituir o consumo, mas não emitir invoice com eventos incompletos ou duplicados.

### 4.4 Cancelamento e retenção
- Capturar motivo estruturado (preço, falta de valor, baixa adoção, integração, qualidade, suporte, concorrência, sazonalidade, fechamento da empresa, risco/segurança).
- Diferenciar churn voluntário, involuntário (pagamento), downgrade, pausa, redução de usuários e perda de canal.
- Mostrar efeito financeiro e data efetiva conforme contrato, exportação e condições de encerramento.
- Oferecer downgrade/pausa apenas quando útil e sem obstáculo artificial; sem dark patterns.
- Interromper novos eventos faturáveis na data/condição contratual; conciliar consumo até data final e emitir créditos quando necessário.
- Revogar acessos, tokens e conectores; preservar registros exigidos legalmente; apagar/anonomizar dados ao fim dos prazos e obrigações aplicáveis.
- Medir cancelamento por coorte/plano/canal/tempo desde ativação/motivo e reativação.

## 5. Revenue Operations e indicadores financeiros/comerciais

| Indicador | Fórmula | Owner | Frequência |
|---|---|---|---|
| Pipeline Coverage | pipeline qualificado ÷ meta de bookings | Sales Ops | Semanal |
| Lead-to-paid | novos pagantes ÷ leads elegíveis | Growth/Sales | Semanal/mensal |
| Trial-to-paid | trials convertidos ÷ trials elegíveis | Growth | Semanal |
| Win Rate | oportunidades ganhas ÷ oportunidades decididas | Sales Ops | Mensal |
| Sales Cycle | mediana entre qualificação e fechamento | Sales Ops | Mensal |
| Attach Rate | clientes elegíveis que contratam X ÷ clientes elegíveis apresentados | Product Line + Sales | Mensal |
| Activation Rate | CNPJs que concluem primeira tarefa de valor ÷ CNPJs que iniciaram onboarding | Product | Semanal |
| TTV | mediana tempo do primeiro acesso ao primeiro valor | Product/CX | Semanal |
| ARPA | MRR ÷ CNPJs pagantes | Finance | Mensal |
| Expansion MRR | MRR de upsell/cross-sell e novos módulos em clientes ativos | RevOps | Mensal |
| Gross/Contribution Margin | fórmulas da seção 3.4 | Finance/FinOps | Mensal |
| CAC / payback / LTV:CAC | fórmulas da seção 3.4 | Finance/Marketing | Trimestral |
| Logo/Revenue Churn | CNPJs cancelados ou MRR perdido ÷ base inicial | CS/Finance | Mensal |
| GRR / NRR | fórmulas da seção 3.4 | Finance/CS | Mensal |
| Revenue Leakage | eventos faturáveis não faturados ÷ consumo faturável | Billing Ops | Diário/mensal |
| Billing Accuracy | linhas corretas ÷ linhas auditadas | Billing Ops | Cada fechamento |
| Dunning Recovery | faturas vencidas recuperadas ÷ faturas vencidas elegíveis | Finance/Collections | Mensal |
| Refund/Credit Rate | créditos/estornos ÷ receita bruta faturada | Billing Ops | Mensal |
| Support Cost per Account | custo de suporte ÷ CNPJs ativos | CS/Finance | Mensal |

## 6. Observabilidade e FinOps de consumo

### 6.1 Métricas por tenant e produto
- volume de tarefas por tipo/status; sucesso, erro e falha;
- input/output/cached/reasoning tokens reportados, chamadas LLM, tool calls, retries, cache hit;
- custo em BRL e moeda de origem por provider/model/versão/tarefa/tenant;
- custo por sessão, TQX e tarefa bem-sucedida (Cost per Successful TQX);
- armazenamento, logs, tracing, egress, APIs externas, dados e mensagens;
- p50/p95/p99, time-to-first-token, timeout, throughput, disponibilidade;
- utilização de franquia e alertas de 50/80/100%;
- anomalias por tenant, explosão de tokens, loop de agente, prompt injection, abuso e credenciais;
- budget, forecast, custo real, variância e chargeback interno por área.

Não usar CNPJ, CPF, nome, email, prompt bruto, texto da dívida ou identificador pessoal em labels de alta cardinalidade. A correlação da sessão pode usar ID pseudonimizado. Conteúdo bruto só em caso justificado, com redaction, acesso restrito, retenção curta e aprovação de Privacidade.

### 6.2 Tracing e avaliação
Adotar OpenTelemetry para traces e métricas, com convenções GenAI versionadas/pinadas (ex.: token usage e duração). Correlacionar API gateway, agente, prompt, modelo, tool, banco, HITL, outcome e evento de faturamento. O trace não equivale a billing ledger; billing deve ter contrato e reconciliação próprios.

MLflow Tracing/Evaluation ou ferramenta corporativa já homologada pode armazenar traces, anotar ground truth e executar scorers de qualidade/latência. Escolher somente após Security, Architecture, Data Governance e FinOps review. Não adicionar dependência paga sem business case.

### 6.3 Alertas
| Alerta | Condição | Ação |
|---|---|---|
| Budget burn | consumo acima do forecast ou limite por tenant | budget guard, throttle e revisão humana |
| Token spike/loop | tokens/tarefa ou tool loops anômalos | circuit breaker, limitar contexto e incidente |
| Cost per success | custo/tarefa bem-sucedida supera target | rever modelo, prompt, caching e workflow; eval de regressão |
| Quality regression | task success/groundedness abaixo do gate | pausar rollout, rollback e reavaliar |
| Latency/error | P95/P99 ou taxa de erro viola SLO | fallback explícito, retry limitado e on-call |
| Metering gap | trace/consumo não chega ao ledger | fail-closed em overage, reprocessar com idempotência |
| Revenue leakage | eventos faturáveis sem invoice | parar fechamento e reconciliar |
| Churn risk | atividade cai, suporte aumenta ou cliente não obtém valor | playbook CS, entrevista e recuperação |
| Security/privacy | exposição, acesso cruzado ou ação sem HITL | bloquear função, responder incidente e preservar evidência |

## 7. MLOps — governança do ciclo de modelos
- Data lineage: fonte, finalidade, base legal, quality checks, consentimento e retenção.
- Feature engineering / feature store: só dados autorizados, minimização e contrato de atributos; proteger treinamento contra vazamento temporal.
- Dataset registry: versões de treino/validação/teste e avaliação segregada por tempo, segmento e classe de risco.
- Model registry: artefato, owner, versão, região/provider, licença, segurança, custo e status de aprovação.
- Quality gates: accuracy/precision/recall/calibration quando há modelo preditivo válido, fairness, drift, robustez, adversarial test e impacto por segmento.
- Deployment strategy: offline → shadow → canary → rollout gradual; feature flag e rollback pelo model version.
- Monitoring: drift de input/output, qualidade, disponibilidade, skew, fairness, custo e latência; humano pode suspender modelo.
- Retraining: somente por policy, dados autorizados, janela, avaliação e aprovação; não usar feedback de usuário como label automaticamente.
- Model card: finalidade, limitações, grupo afetado, fontes, version, avaliação e owner.

O X atual não implementa um modelo próprio treinado ou score de crédito; não descrever este blueprint como treinamento/ML em produção.

## 8. LLMOps — agentes, prompts, ferramentas e qualidade
- Prompt registry: template ID, versão, owner, variáveis, instruções de sistema, aprovação e changelog.
- Model registry/router: provider, model ID, região, preço input/output/cached, contexto, retenção e disponibilidade; fallback controlado e transparente.
- Agent trace: intenção, escolha de tool, argumentos redigidos, resposta, duração, tokens, custo, resultado, HITL e feedback.
- Tool governance: allowlist, JSON schema, autenticação por serviço, scopes mínimos, timeout, retry idempotente e circuito de falha.
- Evaluation: golden dataset, casos por risco, factualidade, grounding, tool correctness, task completion, refusal, prompt injection, leakage e UX.
- Online quality: amostragem estratificada por tarefa, revisão de especialistas, anotação de traces, customer feedback e detector de regressão.
- Guardrails: policy pre/post, output schema, PII/DLP, prompt injection, limites de ferramentas e aprovação humana.
- Release: canary por tarefa/segmento; baseline custo/qualidade/latência; rollback de prompt/modelo independente.
- Budget control: limite tokens/request, context window, output, tool calls, retries, total por sessão e por tenant; kill switch.

LLM-as-judge pode complementar avaliação, mas não ser único avaliador. Combinar testes determinísticos, SMEs, revisão humana e amostras representativas.

## 9. Jornada de implementação e expansão

| Fase | Período orientativo | Saída / gate |
|---|---|---|
| Pré-venda/discovery | Semanas 0–4 | ICP, JTBD, concorrência, baseline, willingness-to-pay, proposta de valor e business case |
| POC comercial/técnica | Semanas 4–6 | testes com dados sintéticos/autorizados, custos por tarefa, eval, threat model e instrumentação |
| MVP interno | Semanas 6–10 | billing sandbox, event ledger, entitlements, usage dashboard, contratos/API, catálogo e políticas |
| Piloto PME | Semanas 10–14 | coortes autorizadas, trial limitado, consentimentos, suporte, invoice preview sem cobrança real até homologação |
| Validação comercial | Semanas 14–18 | conversão, attach, preço, CAC, ativação, custo real, margem, qualidade e cancelamento inicial |
| Lançamento controlado | após Go/No-Go | catálogo aprovado, contrato/fiscal, billing real, suporte, on-call, rollback e rollout por coorte |
| Scale/expansão | após coortes estáveis | canais/parceiros, novas integrações, upsell, capacity e expansão por segmento com gates |

Os prazos são planejamento indicativo, não estimativa contratual. Dependências corporativas e compliance podem alterar sequência e duração.

### Antes da venda/lançamento
Pricing aprovado, catálogo/entitlements, contrato/termos, fiscal, política de dados, UX de consentimento, billing testado, suporte, SLA/SLO, incident response, threat model, DPA, eval set, model/prompt registry, tracing e business case.

### Durante a venda/operação
Medir funil, CAC, attach, onboarding, TTV, adoção, tarefas, tokens, custo por tenant, quota, latência, qualidade, reclamação, suporte, cobrança, inadimplência, invoice disputes, revenue leakage e margem.

### Pós-venda/renovação
Resultado conciliado, retenção, NPS/CSAT/CES, GRR/NRR, churn reasons, expansion, forecast, cost-to-serve, feedback de IA e ROI de cliente/Serasa medidos separadamente.

## 10. Gates obrigatórios de produção
1. Product Line Owner e Sponsor confirmam portfólio, ICP, pricing, contratos, canal e política de canibalização.
2. Finanças aprovam rate card, COGS, margem, CAC payback, tributos, revenue recognition e plano de contas.
3. Billing Operations validam evento, idempotência, ledger, rating, invoice preview, reconciliação, disputa, refund e cancelamento em sandbox.
4. Fiscal/Jurídico aprovam emissão fiscal, termos de renovação, cancelamento, cobrança, opt-in de excedente e transparência de uso.
5. Segurança/Privacidade aprovam tenant isolation, RBAC/SSO, segredo, retenção, logs, DPA e RIPD/DPIA quando aplicável.
6. MLOps/LLMOps aprovam eval set, model/prompt/tool registry, quality gates, routing, fallback, budgets, canary e rollback.
7. Operações aprovam dashboards, alerts, runbooks, on-call, support, incident severity, DR/backup e handover.
8. UAT/E2E, teste de billing e teste de abuso/segurança aprovados; P0/P1=0 e decisão Go/No-Go registrada.

**Não faturar clientes a partir do protótipo:** o painel comercial no site é documentação e simulador local. Não existe integração de faturamento, ledger multi-tenant ou captura de consumo real nesta versão. A cobrança só será ativada por backend corporativo homologado após todos os gates acima.

## 11. Owners e RACI
| Domínio | Accountable | Responsible | Consulted |
|---|---|---|---|
| Product Line / packaging | Sponsor / Head Produto | PM | Comercial, Estratégia, Marketing |
| Pricing / P&L | Finance Director | Pricing + FinOps | PM, Sales Ops, Fiscal |
| Sales / channels | Sales Director | Growth/Inside Sales/Partners | Product Marketing |
| Billing / invoice | Finance/Revenue Ops | Billing Ops/ERP Team | Jurídico, Fiscal, PM |
| MLOps / LLMOps | Head AI/Technology | AI Lead + Tech Lead + SRE | Data, Security, SMEs |
| Privacy / Security | DPO/CISO | Privacy/Security/IAM | Produto, Engenharia |
| Customer Success | CS Director | CSM/Support | PM, Sales |
| Launch / rollout | Service Owner | PM + Release Manager | Todos os owners acima |

## 12. Fontes públicas e técnicas
- Serasa Experian — app Serasa Empresas (15/12/2026): https://www.serasaexperian.com.br/sala-de-imprensa/pmes/serasa-experian-lanca-app-que-reune-gestao-financeira-e-negociacao-de-dividas-para-pmes/
- Serasa Experian — agente IA Serasa Recupera (03/12/2026): https://www.serasaexperian.com.br/sala-de-imprensa/pmes/serasa-experian-lanca-agente-de-ia-que-recomenda-estrategia-de-cobranca-para-pmes/
- Serasa Experian — planos pós-pagos (valores exibidos na consulta de 18/12/2026; referencial dos produtos existentes, não preço de X): https://empresas.serasaexperian.com.br/planos-pos
- Serasa Experian — ofertas PME/pacotes de crédito: https://empresas.serasaexperian.com.br/pme/melhores-ofertas
- Asaas — preços e taxas (benchmark externo de cobrança/consumo, não fornecedor selecionado): https://www.asaas.com/precos-e-taxas
- AWS SaaS Lens — Tenant Activity and Consumption: https://docs.aws.amazon.com/wellarchitected/latest/saas-lens/tenant-activity-and-consumption.html
- AWS SaaS Architecture — Metering, metrics and billing: https://docs.aws.amazon.com/whitepapers/latest/saas-architecture-fundamentals/metering-metrics-and-billing.html
- OpenTelemetry — GenAI semantic conventions / token usage: https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/gen-ai-token-metrics.md
- OpenTelemetry — GenAI observability: https://opentelemetry.io/blog/2026/genai-observability/
- MLflow — production tracing and monitoring: https://mlflow.org/docs/latest/genai/tracing/prod-tracing
- MLflow — evaluating production traces: https://mlflow.org/docs/latest/genai/eval-monitor/running-evaluation/traces/
- Receita Federal — NFS-e Nacional para ME/EPP (14/08/2026): https://www.gov.br/receitafederal/pt-br/assuntos/noticias/2026/agosto/simples-nacional-nfs-e-nacional-sera-obrigatoria-para-me-e-epp-a-partir-de-1o-de-novembro-de-2026/
