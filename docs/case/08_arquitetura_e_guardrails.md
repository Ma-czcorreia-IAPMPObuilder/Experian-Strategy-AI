# Arquitetura e Guardrails

```mermaid
flowchart TD
  U[PME / Analista financeiro] --> WEB[Frontend web responsivo]
  WEB --> API[Python Serverless API]
  API --> AG[Agent Harness / Policy]
  AG --> LLM[OpenAI Responses Tool Calling]
  AG --> TOOLS[Tools allowlisted]
  TOOLS --> R[Ranking determinístico]
  TOOLS --> S[Simulação determinística]
  TOOLS --> C[Estratégia de cobrança sintética]
  C --> SCORE[Score / rating / perfil simulados]
  C --> CAD[Régua + custo + mensagem]
  CAD --> HITL[Revisão humana obrigatória]
  HITL --> NO[Sem envio externo nesta release]
```

## Invariantes
- Score/rating/perfil/comportamento são sintéticos, não Serasa Score nem Rating Experian.
- Nenhum canal envia mensagens; os custos são hipóteses explícitas.
- Ferramentas financeiras e de cobrança usam cálculo determinístico.
- O LLM não pode acionar ferramentas fora da allowlist.
- Aprovação no MVP é local/demonstrativa; execução real está bloqueada.
- API keys e tokens ficam exclusivamente em variáveis protegidas do Vercel.
