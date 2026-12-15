# Experian Strategy AI — atualização do agente X

Aplicação web demonstrativa em português brasileiro, com páginas navegáveis, abas de conversa, avatar X, API serverless Python e fallback determinístico explicitamente identificado.

## Executar localmente

```bash
cd simulador_local
python -m venv .venv
# macOS/Linux
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
cp .env.example .env
# Defina OPENAI_API_KEY e OPENAI_MODEL no ambiente; não coloque a chave no Git.
python server.py
```

Abra `http://127.0.0.1:8000`. Sem `OPENAI_API_KEY`, a aplicação funciona em modo demonstrativo determinístico e mostra essa condição. Com a variável configurada no ambiente do servidor, o endpoint executa OpenAI Chat Completions com function calling.

## Deploy Vercel

O Root Directory do projeto deve ser `simulador_local`. O diretório `api/` contém `agent.py` (`POST /api/agent`) e `health.py` (`GET /api/health`). Configure em Project Settings → Environment Variables:

- `OPENAI_API_KEY`: chave da API OpenAI (Production/Preview/Development conforme necessário)
- `OPENAI_MODEL`: modelo habilitado para sua conta, por exemplo `gpt-4o-mini`

Depois de alterar variáveis, gere novo deployment. Nunca use prefixos `VITE_`, `NEXT_PUBLIC_` ou equivalentes para a chave. Não versione `.env`.

## Diagnóstico do Tool Calling

1. Acesse `/api/health`. `openai_configured` deve ser `true` para chamadas reais.
2. Faça uma solicitação simples no chat. Resposta com `mode=openai-tool-calling` confirma o caminho OpenAI; `deterministic-demo` indica ausência de chave no runtime.
3. Se houver erro, consulte Vercel → Deployments → Functions → logs. O frontend exibe código de erro não sensível; o backend não devolve a chave nem o corpo completo da resposta do provedor.
4. Verifique saldo/créditos, permissões do projeto, modelo habilitado, limites e variáveis aplicadas ao ambiente correto.

## Ferramentas e limites

- `rank_receivables`: priorização operacional transparente.
- `simulate_cash_impact`: cálculo determinístico de cenário.
- `draft_collection_action`: apenas prepara rascunho; não envia.
- `create_followup_plan`: apenas prepara tarefas locais; não cria tarefas externas.

O MVP usa dados sintéticos, não executa pagamentos, não envia mensagens, não altera cadastro e não toma decisões de crédito. Aprovação HITL é demonstrativa.

## Voz e pronúncia

O nome visual continua escrito `X`. Na síntese de fala, a transformação é aplicada somente ao token isolado `X`, que é pronunciado “Éks”; palavras como “execução”, “experiência” e “próximo” não são alteradas.

## Testes

```bash
python -m unittest discover -s tests -v
python -m py_compile server.py api/agent.py api/health.py
```

## Segurança

Use somente variáveis de ambiente protegidas. Não registre prompt sensível, credenciais ou dados pessoais. Em produção, acrescente autenticação, rate limit, controle de orçamento, tracing e política de retenção conforme LGPD. O exemplo é um protótipo de case e não deve receber dados reais sem controles adicionais.
