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

## Domínios financeiros e de risco — nova release
```mermaid
flowchart TD
  U[PME / Gestor financeiro] --> UI[Financeiro e Análises de Risco]
  UI --> F[Motor de fluxo de caixa]
  UI --> L[Simulador Price de crédito]
  UI --> R[Índice operacional por cliente]
  F --> S[Cenários sintéticos]
  L --> C[Comparação nominal; CET indisponível]
  R --> M[Fatores e mitigação]
  S --> HITL[Revisão humana]
  C --> HITL
  M --> HITL
  HITL --> NO[Sem contratação ou decisão automatizada]
  UI --> BCB[API BCB/SGS]
  BCB --> FB[Fallback amigável + Integrações]
```
- O índice operacional não é score de crédito/PD nem base única para decisão adversa.
- Taxa simulada não é oferta bancária nem taxa BCB atual.
- Falha BCB deve informar indisponibilidade e oferecer Integrações.
- Dados reais exigem origem autorizada, autenticação, minimização, segregação e auditoria.

## Tela Inicial — arquitetura dos widgets
- Widgets de leitura consomem os mesmos estados e funções determinísticas das páginas de domínio.
- Preferências de visibilidade/ordem mantidas em localStorage, sob chave versionada.
- CTAs usam navegação interna para Financeiro, Cobrança e Recebíveis, Riscos, Planos, Converse com X, Integrações e Métricas PM.
- Atualização sob demanda usa apenas /api/health e /api/selic; HTTP 503 e payload indisponível são apresentados como indisponibilidade.
- Não armazenar PII, credenciais ou dados financeiros sensíveis em localStorage. Dados reais exigem autenticação, autorização, isolamento e auditoria.


## Configurações e dados
O frontend lê CSV localmente, apresenta prévia e, após confirmação, grava no localStorage. Identidade é normalizada e deduplicada por documento, ID externo+origem ou e-mail+nome; conflitos vão para revisão. ERP PME Demo usa cinco identificadores externos sintéticos estáveis. Nenhum segredo é solicitado; nenhum sistema externo é acessado. Integração real requer API/OAuth, backend, tenant, autorização, auditoria e retenção.
