# Pitch — 8 slides (ordem do desafio)

## Slide 1 — Experian Strategy AI
**Subtítulo:** Copiloto financeiro para priorizar recebíveis e apoiar decisões de cobrança com IA e controle humano.

**Mensagem:** menos tempo preparando a régua; mais clareza para decidir sem perder o relacionamento.

## Slide 2 — A dor
PMEs conciliam faturamento, cobrança e caixa com planilhas, ERP e contatos dispersos. A priorização manual não pondera exposição, atraso, perfil, canal permitido e custo por contato. O resultado é trabalho repetitivo e risco de comunicação inadequada.

## Slide 3 — Tamanho e impacto
Hipótese bottom-up: 100 mil PMEs elegíveis × 20% com uso recorrente × 30 minutos poupados por semana = 520 mil horas/ano de capacidade potencial. Premissas precisam ser validadas com pesquisa e piloto; não é mercado endereçável comprovado.

## Slide 4 — A solução
Demonstração: carteira sintética → criticidade e perfil simulado → canal elegível → régua e custo → mensagem consultiva → revisão humana.  
Produto: https://experian-strategy-ai.vercel.app/  
Score/rating não são Serasa Score nem Rating Experian; não há consulta a bases privadas.

## Slide 5 — Arquitetura e IA
Frontend web responsivo; Python serverless; API de agente via Responses Tool Calling; endpoint determinístico de estratégia de cobrança; dados sintéticos; logs e guardrails. IA interpreta e explica; ferramentas calculam. As chaves ficam somente no backend.

## Slide 6 — Hipótese, métricas e aprendizado
North Star: planos revisados por humano com resultado conciliado. Medir ativação, tempo até primeira estratégia, custo por contato efetivo, edição/rejeição, regularização conciliada, opt-out e reclamação. Aprendizados esperados: canal, cadência e custo variam por perfil; calibrar com dados autorizados e teste controlado.

## Slide 7 — Escala e riscos
LGPD, consentimento/opt-out, tenant isolation, RBAC, trilha de auditoria, qualidade, orçamento, observabilidade e avaliação de modelos. Bloquear envio real até homologação e HITL. Riscos: perfil sintético confundido com score oficial, contato indevido, alucinação, viés e custo de canal/modelo.

## Slide 8 — Próximos passos
1. Piloto com PMEs e dados autorizados.
2. Validar baseline, canais e custos contratados.
3. Integrar CRM/ERP e autenticação.
4. Calibrar indicadores com Governança, Risco e Jurídico.
5. Aprovar autonomia por alçada.

Produção depende de aprovação explícita do Product Owner e gates de segurança.

## Atualização do pitch — visão financeira integrada
Destacar que X conecta caixa, carteira de clientes e custo de dívida: cobertura das obrigações, cenários conservador/base/favorável, concentração e comparação de prestações. Demonstrar risco por cliente, fatores e mitigação. Reforçar que números são sintéticos e que X apoia, mas não substitui, decisão humana.

## Abertura revisada — Tela Inicial
Começar pelo cockpit executivo: explicar alerta de capital de giro e cobertura de obrigações, mostrar principais recebíveis e risco prioritário, depois conectar crédito, planos e decisões pendentes. Personalizar o painel ao vivo, ocultando/reexibindo um módulo e alterando sua ordem. Demonstrar o CTA que abre Financeiro, Análises de Riscos ou Planos. Reforçar que dados são sintéticos e a preferência fica no navegador.
