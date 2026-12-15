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
