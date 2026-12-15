# Status de validação — branch feat/x-agent-reliability-hitl-ui-2026-12

## Implementado no pacote de trabalho
- Backend Responses API + Function Calling e retry limitado HTTP 429.
- Diagnóstico específico quota/billing e rate limit.
- Fallback demo explícito, mensagens amigáveis e encaminhamento HITL.
- API de health e endpoint diagnóstico BrasilAPI.
- Interface de teste de APIs públicas e Tool Calling.
- Voz de navegador com pronúncia de `X` como “Équis”; interface preserva `X`.
- Animação do avatar do painel de voz durante síntese de fala.
- Central editável de Planos de Ações com múltiplos casos e contraproposta HITL.
- Documentação e histórico detalhados.

## Ainda não comprovado
- Chamada OpenAI real: sem credencial protegida do projeto Vercel neste ambiente.
- Modelo `gpt-6-luna`: a documentação oficial confirma suporte a Responses API e Function Calling; acesso efetivo da chave/projeto, quota e faturamento não foram validados por chamada real.
- Preview remoto e inspeção de logs: ferramenta de Vercel não foi disponibilizada pelo conector nesta sessão.
- E2E em navegador real não foi executado.


## Release 15/12/2026 — identidade vetorial, jornada e métricas PM
- Branch: feat/x-vector-brand-gtm-product-metrics-2026-12-15
- Frontend: logo SVG; avatar 2D vetorial em chat/menus; avatar 3D na voz; animação por estado.
- Converse com X: Insights IA com 3 recomendações editáveis, aprovação no plano, rejeição e contraproposta.
- Menu lateral: Métricas PM com North Star, funil, KRs, ROI ilustrativo e guardrails.
- Materiais: GTM, jornada end-to-end, one-pager executivo, métricas e FAQ de sete cenários.
- Dashboards e ROI são sintéticos. Preview e E2E pendentes.

- Smoke remoto (Preview e46bd47): /api/health 200; BrasilAPI 200; /api/agent com demo:true 200 e 4 ferramentas locais; /api/agent sem flag 200 em deterministic-demo porque OPENAI_API_KEY não está configurada no Preview.
- BCB SGS 432 retornou observação 27/01/2027, futura em relação à data da sessão; o guardrail agora responde 503 com code=bcb_future_date para não apresentar valor incorreto.
- A rota /api/agent/demo retornava 404 porque Vercel mapeia api/agent.py para /api/agent; frontend e handler foram corrigidos para demo:true no endpoint existente.
