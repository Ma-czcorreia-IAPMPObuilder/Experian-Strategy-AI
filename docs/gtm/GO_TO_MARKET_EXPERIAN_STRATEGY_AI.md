# Go-to-Market — Experian Strategy AI

**Posicionamento:** copiloto de decisão financeira para PMEs. **Agente:** X (fala: “Équis”).  
**Promessa:** transformar dados de recebíveis e caixa em prioridades, cenários e planos revisáveis — com a pessoa no controle.

## Público e JTBD (hipóteses a validar)
- Dono(a) de PME ou responsável financeiro com equipe enxuta.
- Contas a receber que usa ERP, planilhas, e-mail e WhatsApp.
- Contador, BPO financeiro e parceiro de ERP como influenciadores.
- JTBD: “Quando tenho contas a pagar próximas e clientes em atraso, quero saber o que tratar primeiro e como abordar sem prejudicar o relacionamento.”

## Proposta de valor
1. Prioridade explicável por valor, atraso e regras.
2. Cenários de caixa com cálculo determinístico e premissas visíveis.
3. Rascunhos e tarefas locais; o agente nunca afirma que enviou.
4. Decisão humana: editar, aprovar, rejeitar ou contrapropor.
5. Confiança: integrações, códigos de erro, fallback e handoff humano.

## Plano de lançamento
| Fase | Escopo | Critério de saída |
|---|---|---|
| Discovery | 8–12 entrevistas PME e 3–5 parceiros | Dor, linguagem, baseline e riscos validados |
| Alpha assistida | 5–8 PMEs, operação acompanhada | Jornada crítica concluída; zero ação externa sem aprovação |
| Piloto controlado | 15–30 PMEs, integrações autorizadas | Tempo até plano, aceitação e reclamações dentro de guardrails |
| Beta por canal | web + parceiro BPO/ERP | SLA, custo/tarefa, auditoria e suporte definidos |
| Escala | self-service, API/embedded, mobile | Unit economics, retenção e qualidade estáveis |

## Canais
Owned: conteúdo educativo, webinars e onboarding. Partner-led: contadores, BPO e ERPs. Sales-assisted: demo consultiva com caso sintético. Screenless futuro: API, WhatsApp Business oficial e ERP, após homologação.

## Métricas
Activation; time-to-first-value; recommendation acceptance/edit/rejection; planos aprovados e resultado conciliado; retenção; custo por tarefa; latência; fallback rate. Guardrails: ação sem aprovação, contato indevido, reclamação, opt-out e incidente crítico.

## Comunicação responsável
Não prometer recuperação, redução de inadimplência ou ROI sem piloto medido. Separar dados públicos, sintéticos, hipóteses e observações. Validar uso institucional com brandbook e áreas responsáveis antes de campanha externa.


## Atualização de posicionamento — benchmark dezembro de 2026
O benchmark em docs/benchmark/BENCHMARK_MERCADO_PME_2026-12.md identifica players em três categorias: bureaus/risco (Serasa Experian, SPC Brasil, Equifax BoaVista e Quod), ERP/gestão financeira (Conta Azul, Omie e Nibo) e cobrança/pagamento (Asaas). O agente de IA do Serasa Recupera anunciado em 03/12/2026 recomenda cobrança amigável ou negativação a partir de Score e dados de dívida; portanto, o X não deve se posicionar apenas como “IA que recomenda cobrança”.

Hipótese de posicionamento: X atua como camada de decisão operacional para PME, conectando caixa, recebíveis, contexto setorial/persona, contestação, risco interno, cenários e planos supervisionados. A proposta é complementar sistemas de registro, bureau e motor de cobrança. Diferenciação e disposição a pagar ainda dependem de discovery, benchmark prático e piloto; não há evidência de superioridade ou ROI comercial.


## Modelo comercial — produto Serasa Experian para PMEs (18/12/2026)

A Serasa Experian é a vendedora/contratante/faturadora proposta e a PME é o cliente pagante e usuário por CNPJ/tenant. A distribuição deve começar pelo ecossistema Serasa Empresas (in-app/self-service e cross-sell), com inside sales para operações mais complexas, inbound e parceiros/embedded somente após homologação. X é hipótese de add-on/bundle complementar a Descomplica e Serasa Recupera; Product Line deve aprovar catálogo e evitar sobreposição/canibalização.

**Packaging a validar:** assinatura mensal por CNPJ + franquia incluída de Tarefas Qualificadas X (TQX) + créditos pré-pagos; excedente pós-pago somente com opt-in e teto. TQX é uma tarefa de valor definida por catálogo e critério de sucesso, não tokens. Não existe preço público aprovado do X. Preços públicos de produtos atuais Serasa são contexto de portfólio, não preço sugerido para o X.

**Revenue Operations:** medir pipeline/lead qualification, trial-to-paid, win rate, sales cycle, attach rate, activation, TTV, ARPA, MRR/ARR, gross/contribution margin, CAC/payback, GRR/NRR, churn voluntário/involuntário, expansão MRR e motivo de cancelamento.

**Fases:** discovery/pricing research → POC de custo e quality → MVP interno com billing sandbox → piloto PME com invoice preview e sem cobrança enquanto não homologado → validação de preço, attach e unit economics → Go/No-Go e rollout gradual → CS/retention/expansion.

**Billing e limites:** metering no backend, idempotency key, ledger append-only, rating/versionamento de preço, invoice preview, integração corporativa fiscal/ERP/PSP, dunning, reconciliação, disputa/refund e cancelamento. Falha de ledger bloqueia cobrança variável. A demonstração não cobra nem gera invoices.

Detalhamento e fontes públicas: docs/commercial/GO_TO_MARKET_BILLING_MLOPS_LLMOPS.md.
