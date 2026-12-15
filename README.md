# Experian Strategy AI — atualização técnica do agente X

Aplicação demonstrativa em português brasileiro, com frontend web, funções Python serverless para Vercel, Tool Calling, dados sintéticos, integrações públicas e fallback demonstrativo explícito.

## Execução local

```bash
cd simulador_local
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\Activate.ps1
cp .env.example .env
# Configure OPENAI_API_KEY e OPENAI_MODEL no ambiente local, nunca no frontend.
python server.py
```

Abra `http://127.0.0.1:8000`. Sem chave, o endpoint `/api/agent` informa `deterministic-demo`. O endpoint `/api/agent/demo` força o fallback local, mesmo quando a chave está configurada.

## OpenAI Tool Calling

O backend usa Responses API com ferramentas allowlisted. `OPENAI_MODEL` é lido do ambiente; o valor padrão do pacote é `gpt-6-luna` para refletir a configuração solicitada. No Vercel, a variável existente prevalece. O código não pode habilitar um modelo que não esteja autorizado na conta/projeto OpenAI.

- `OPENAI_API_KEY`: variável privada no Vercel (Preview primeiro; Production somente após aprovação).
- `OPENAI_MODEL`: nome/alias de modelo habilitado no projeto.
- `OPENAI_BASE_URL`: opcional, somente para endpoint compatível com Responses API.
- `OPENAI_429_RETRIES`: número de tentativas adicionais para rate limit transitório (padrão 2; máximo 4).

429 transitório respeita `Retry-After` ou backoff limitado. Erros de quota/billing não são repetidos: recebem `openai_quota_exceeded`. Falha de rate limit após tentativas recebe `openai_rate_limit_exceeded`. A interface oferece fallback explícito; não mascara erro como resposta de IA.

## Endpoints

- `GET /api/health`: status do runtime, modelo configurado e presença de chave (não revela segredo).
- `POST /api/agent`: conversa com OpenAI quando configurado; caso contrário usa demonstração determinística.
- `POST /api/agent/demo`: força demonstração determinística local.
- `GET /api/selic`: consulta pública BCB/SGS 432; contexto macroeconômico, não score ou previsão.
- `GET /api/brasilapi`: teste público de conectividade BrasilAPI/CNPJ; exibe status/latência e não persiste dados.

## Segurança e limites

As ferramentas `rank_receivables`, `simulate_cash_impact`, `draft_collection_action` e `create_followup_plan` usam dados sintéticos. Rascunhos e tarefas são locais. Nenhuma mensagem é enviada, pagamento é executado, cadastro é alterado ou decisão de crédito é tomada. HITL permanece obrigatório antes de qualquer ação externa futura.

## Voz do agente

A grafia visual permanece `X`. A fala substitui apenas o nome próprio isolado por `Équis`; não altera outras palavras que contenham a letra X. A voz usa parâmetros de pitch 1.35 e velocidade 0.90 para um timbre mais lúdico, sujeitos às vozes disponíveis no navegador, e anima o avatar durante a fala.

## Testes

```bash
python -m unittest discover -s tests -v
python -m py_compile server.py api/*.py
```

Os testes de Tool Calling usam mock; eles não comprovam conectividade real com OpenAI. Para validação real, execute o teste na página Integrações de um Preview com variáveis protegidas configuradas e confira `mode=openai-responses-tool-calling`.

## Deploy Vercel

Root Directory: `simulador_local`. Configure as variáveis em Settings → Environment Variables para Preview primeiro. Faça deploy Preview, valide endpoints e logs e só promova para Production após aprovação humana. Nunca versione `.env` ou chaves.


## Diagnóstico do erro 429 e do modelo

O backend não consegue corrigir quota ou billing por código. O comportamento esperado é:
1. `429` transitório: respeita `Retry-After` ou backoff limitado; após esgotar tentativas retorna `openai_rate_limit_exceeded`.
2. `insufficient_quota` / billing: retorna `openai_quota_exceeded` sem retries inúteis.
3. `400` / `404`: conferir compatibilidade do modelo com Responses API + tools, nome/alias e permissões do projeto.
4. Fallback: o usuário pode acionar `/api/agent/demo`; a interface deve identificar claramente que é demonstração determinística, não resposta do LLM.

`gpt-6-luna` é mantido como configuração solicitada/default do pacote, mas não é possível confirmar nesta cópia que o alias exista ou esteja habilitado na conta OpenAI. Validar em Preview com a chave já cadastrada no Vercel; não compartilhar a chave no chat.
