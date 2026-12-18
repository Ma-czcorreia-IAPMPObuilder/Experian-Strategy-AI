# Métricas de Produto — North Star, KRs e ROI

## O que existe hoje
A versão atual é uma demonstração funcional de uma carteira sintética com 24 PMEs. Existem contagens e somas verificáveis do dataset, mas não há telemetria de adoção, integração com clientes reais, recuperação conciliada ou custos reais de uso do modelo.

### Indicadores de cobertura do dataset
| Indicador | Definição | Valor desta versão |
|---|---|---:|
| PMEs sintéticas | IDs únicos em data/demo_portfolio.json | 24 |
| Recebíveis vencidos | Dias em atraso > 0 | 18 |
| Recebíveis a vencer | Dias em atraso = 0 | 6 |
| Valor vencido | Soma dos valores vencidos | R$ 291.900 |
| Valor a vencer | Soma dos valores a vencer | R$ 60.500 |
| Valor total | Soma de todos os títulos | R$ 352.400 |
| Casos com contestação | Flag dispute=true | 2 |

Esses valores medem a cobertura da amostra, não a adoção ou o resultado comercial.

## North Star proposta para o piloto
**Percentual de carteiras elegíveis com pelo menos uma ação aprovada por responsável e resultado financeiro real conciliado dentro da janela definida.**

Numerador: carteiras elegíveis que têm ação aprovada e recebimento/resultado conciliado no período.  
Denominador: carteiras elegíveis analisadas no mesmo período.  
A métrica só é calculável depois de integrar aprovação auditável e conciliação de recebimentos autorizados. Resultado simulado ou apenas aprovação no plano não conta no numerador.

## KRs e guardrails para discovery/piloto
- Tempo até primeira recomendação e primeiro plano.
- Taxa de recomendação editada, aprovada, rejeitada e contraproposta.
- Percentual de planos aprovados cujo resultado é conciliado.
- Variação de dias em atraso e aging por faixa, com baseline comparável.
- Reclamações, opt-out e contatos indevidos por canal.
- Latência/custo por sessão, taxa de falha de ferramenta e uso do fallback.
- Cobertura de dados e taxa de resolução de conflitos de identidade.

Metas numéricas devem ser definidas após baseline e entrevistas; não são preenchidas por estimativas arbitrárias nesta versão.

## ROI
ROI ainda não calculável. Faltam tempo poupado medido, custo-hora, custo real de modelo/integração/suporte, resultado financeiro conciliado e período comparável. Não usar estimativas antigas de 238% como resultado da versão atual nem como promessa comercial.

## Guardrails
Ação externa sem aprovação = zero. Dados pessoais reais na base canônica = zero. Consulta a base privada sem contrato/base legal = zero. Acompanhar reclamações, opt-out, contato indevido, incidentes, edição/rejeição, qualidade do dado e drift.

## Framework integrado
Consulte docs/management/GESTAO_E_PERFORMANCE_PM_IA_TECH.md para o dicionário integrado de KPIs, fórmulas, owners, cadências, OKRs trimestrais, semáforos, DORA, operação, rollout, Go Live, experimentos e níveis de reporte. A mesma visão está disponível na aba Gestão & Performance da aplicação.

## Eventos a instrumentar no piloto
onboarding_completed, first_analysis_completed, tool_call_started, tool_call_succeeded, tool_call_failed, insight_presented, insight_edited, insight_approved, insight_rejected, counterproposal_submitted, human_handoff_created, outcome_reconciled.


## Métricas comerciais, billing e observabilidade

O produto será comercializado pela Serasa Experian para PMEs no modelo B2B2SMB. A Serasa é vendedora/faturadora; PME é cliente e usuário por CNPJ/tenant. O plano detalhado está em docs/commercial/GO_TO_MARKET_BILLING_MLOPS_LLMOPS.md.

### Receita e expansão
- MRR/ARR, ARPA, bookings, attach rate, trial-to-paid, win rate, sales cycle.
- CAC por canal, CAC payback, LTV e contribuição por coorte.
- Gross margin, contribution margin, custo de suporte e cost-to-serve.
- GRR, NRR, logo churn, revenue churn, upgrade/downgrade, expansion MRR e reativação.
- Cancelamentos por motivo, churn voluntário/involuntário e dunning recovery.

### Billing e integridade de receita
- Usage events recebidos, válidos, faturáveis e deduplicados.
- TQX consumidas, franquia remanescente, overage autorizado e utilização por plano.
- Billing Accuracy, Metering Reconciliation Gap, Revenue Leakage, refund/credit rate, chargeback, disputes e invoice timeliness.
- Reconciliação entre API trace, usage ledger, rating, invoice e pagamento por tenant e período.
- Uma falha de metering/ledger deve bloquear cobrança variável. Nenhuma cobrança pode ser calculada apenas no frontend ou com base em logs incompletos.

### FinOps e LLMOps
- Tokens input/output/cache/reasoning reportados pelo provider, requests, tool calls, retries, cache hit, latency p50/p95/p99.
- Custo por sessão, tenant, TQX e tarefa bem-sucedida; dados, APIs, canais, infraestrutura, observabilidade e suporte.
- Task Success, groundedness, factuality, tool calling, fallback, override, prompt injection, drift e reclamações.
- Budgets/quotas por tenant, alertas de franquia, cost anomaly, circuit breaker e rollback.

### Instrumentação futura
Eventos mínimos propostos: lead_qualified, trial_started, checkout_completed, subscription_activated, onboarding_completed, first_value_completed, task_started, task_succeeded, task_failed, usage_metered, usage_reconciled, invoice_preview_created, invoice_issued, payment_succeeded, payment_failed, refund_issued, subscription_downgraded, subscription_cancelled, renewal_completed, expansion_completed e outcome_reconciled.

Cada evento deve ter tenant pseudonimizado, contrato/plano/versão, timestamp, request/trace, status, unidade, billable flag/reason, versão de rate card e referência de origem. Evitar PII e prompt bruto em métricas/labels. Billing ledger, observability traces e analytics event stream têm finalidades distintas; precisam de reconciliação, controles de acesso e políticas próprias.

**Limite atual:** métricas comerciais reais, billing e consumo por tenant estão A MEDIR. A nova aba comercial possui simulador local, não captura ou fatura consumo real.
