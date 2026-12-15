# Métricas de Produto — North Star, KRs e ROI

**Os números abaixo são sintéticos e demonstram instrumentação. Não são resultados observados.**

## North Star
Planos com decisão humana registrada e resultado conciliado.

## Funil de exemplo
| Métrica | Definição | Exemplo |
|---|---|---:|
| Contas na corte de análise | PMEs cadastradas em 30 dias | 120 |
| Ativação | Primeira análise e plano visualizado | 82/120 = 68% |
| Planos recomendados | Planos gerados | 96 |
| Planos aprovados/revisados | Decisões positivas | 64 |
| Aprovação | Aprovados ÷ recomendados | 66,7% |
| Time-to-first-value | Onboarding até primeiro plano | 4,2 min |
| Custo por análise | Custo variável ÷ análises | R$ 0,38 (hipótese) |

## KRs ilustrativos
- Ativação ≥ 60%; exemplo 68%.
- Mediana até primeiro plano ≤ 5 min; exemplo 4,2 min.
- Planos aprovados/revisados ≥ 65%; exemplo 66,7%.
- Ações externas com HITL = 100%; no protótipo, execução externa = zero.

## ROI ilustrativo
Premissas: 6 pessoas × 3 horas poupadas/mês = 18h; custo-hora carregado R$ 45; economia R$ 810/mês; custo IA estimado R$ 240/mês. ROI = (810 − 240) ÷ 240 = 237,5% (arredondado 238%). Validar com baseline, integração, suporte, tributos e resultado conciliado. Não usar como promessa comercial.

## Guardrails
Ação externa sem aprovação = zero; segredo/dado pessoal em log = zero; acompanhar reclamações/opt-out, contato indevido, edição/rejeição e qualidade; monitorar custo/latência p50/p95.
Eventos: onboarding_completed, first_analysis_completed, tool_call_started, tool_call_succeeded, tool_call_failed, insight_presented, insight_edited, insight_approved, insight_rejected, counterproposal_submitted, human_handoff_created, outcome_reconciled.
