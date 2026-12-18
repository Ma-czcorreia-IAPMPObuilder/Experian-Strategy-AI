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
