# Avaliação Independente Indicativa — Simulação de Banca

**Natureza:** scorecard de autoavaliação estruturado a partir dos critérios do desafio. Não é parecer da Serasa Experian nem garantia de nota.

| Critério | Peso | Estimativa após melhorias | Evidência / condição |
|---|---:|---:|---|
| Problema, visão e produto | 25 | 23 | Persona, dor, hipótese, sizing, escopo, North Star e métricas; validar sizing com pesquisa. |
| Solução agentic / IA | 25 | 23 | Tool calling e ferramentas determinísticas, explicabilidade, rascunho e HITL; demonstrar tool calling real na banca. |
| Execução técnica | 20 | 18 | Python serverless, endpoint de cobrança, agente, testes automatizados; validar build/Preview e dispositivos móveis. |
| Segurança e escala | 15 | 14 | Dados sintéticos, segredos server-side, no-send, handoff e plano LGPD; falta tenancy/SSO/CRM real para produção. |
| Comunicação e processo | 15 | 14 | Pitch em 8 slides, demo, Q&A, arquitetura, registro de IA e checklist; apresentar evidências dentro do tempo. |
| **Total indicativo** | **100** | **92/100** | **Potencial estimado acima de 90**, sujeito à banca, à demonstração e aos gates. |

## O que pode reduzir a nota
- Apresentar dados simulados como se fossem score ou dados privados Serasa Experian.
- Não demonstrar o fluxo ponta a ponta, inclusive falha de API/fallback e HITL.
- Voz móvel falhar em aparelho específico; o engine de fala é fornecido pelo sistema.
- Tratar ROI hipotético como resultado real.
- Não apresentar logs, testes, URL Preview e commit reproduzível.

## Melhorias executadas nesta release
1. Estratégia explicável de cobrança por título com criticidade, score/rating sintéticos, perfil e comportamento simulados.
2. Seleção do canal recomendado entre canais elegíveis, sequência e custo demonstrativo.
3. Mensagem consultiva preparada, sem envio automático.
4. Voz serializada em segmentos curtos, preferência pt-BR, controle de parada e parâmetros expressivos.
5. Padronização da linguagem, responsividade e pacote documental do case.

## Gatilhos para sustentar a meta acima de 90
Demo real no Preview; execução da suíte de testes; inspeção mobile; evidência do endpoint; exposição honesta das limitações; explicação de como medir o piloto e por que cálculos determinísticos ficam fora do LLM.
