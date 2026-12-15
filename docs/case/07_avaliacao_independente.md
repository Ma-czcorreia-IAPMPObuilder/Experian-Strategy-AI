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

## Reavaliação independente indicativa — release Financeiro/Risco
**Estimativa provisória de potencial: 91/100**, condicionada à validação do Preview, execução dos testes, demonstração ponta a ponta e inspeção mobile. Não é nota da Serasa Experian, nem garantia.

| Critério | Peso | Estimativa | Crítica / condição |
|---|---:|---:|---|
| Problema, visão e produto | 25 | 24 | Integra caixa, carteira, crédito e risco; validar com PMEs reais. |
| Solução agentic / IA | 25 | 22 | IA como copiloto e cálculos determinísticos; demonstrar limites e fallback. |
| Execução técnica | 20 | 17 | Frontend e cenários transparentes; suíte e Preview ainda precisam ser validados. |
| Segurança e governança | 15 | 14 | Dados sintéticos, sem decisão/ação externa; falta tenancy/SSO e dados autorizados. |
| Comunicação e processo | 15 | 14 | Case, demo e Q&A; ensaiar narrativa e tempo. |
| **Total provisório** | **100** | **91/100** | **Potencial acima de 90, sujeito aos gates e à banca.** |

### Críticas que a banca deve levantar
- Fluxo usa fotografia e hipóteses fixas; precisa extratos/ERP autorizado, realizado versus previsto e sazonalidade.
- Crédito exclui CET, IOF, tarifas, seguros e garantias; não recomendar oferta sem custo comparável completo.
- Índice de risco é heurística pequena, não modelo validado; não automatizar negativa ou restrição.
- Negativas são hipóteses educativas; motivo efetivo vem do credor.
- Persistência local; produção exige autenticação, tenancy, RBAC, auditoria e retenção.
- Voz varia por dispositivo; homologar aparelhos.
- Não alegar ROI sem piloto, baseline e conciliação.

### Próximas melhorias
1. Importação segura de extratos/ERP e fluxo de caixa de 13 semanas.
2. Comparação por CET e stress test de capacidade.
3. Histórico de risco, evidências, contestação e auditoria.
4. Testes E2E mobile e telemetria BCB/SGS.
5. Piloto controlado com PMEs.