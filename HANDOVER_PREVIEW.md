# Handover — Preview da evolução X

## Variáveis protegidas no Vercel
- `OPENAI_API_KEY`: segredo, somente backend.
- `OPENAI_MODEL`: `gpt-6-luna`.
- `OPENAI_429_RETRIES`: default 2, máximo 4.
- `OPENAI_REASONING_EFFORT`: `none`, `low`, `medium`, `high`, `xhigh` ou `max`; default `low`.
- `OPENAI_MAX_OUTPUT_TOKENS`: default 2048, máximo 8192.
- `OPENAI_BASE_URL`: opcional; default `https://api.openai.com/v1`.

Não inserir segredos no Git, frontend, README, logs ou chat.

## Diagnóstico 429
1. `GET /api/health`: confira `model`, `openai_configured` e modo; presença de chave não prova Billing/credito nem sucesso da chamada.
2. `rate_limit_exceeded`: conferir RPM/TPM, concorrência, rajadas e `Retry-After`; o código faz retries limitados com backoff/jitter.
3. `credit_balance_exhausted`, `project_spend_limit_exceeded`, `organization_spend_limit_exceeded`, `api_key_spend_limit_exceeded`, `organization_usage_limit_exceeded` ou `insufficient_quota`: revisar saldo, Billing e limites; não retentar automaticamente.
4. `openai_rate_limit_wait_required`: respeitar `retry_after_seconds` e não insistir em loop.
5. `HTTP 400/404`: conferir formato Responses API, schema de tools, reasoning effort, alias e acesso do projeto.

## Validação de Preview obrigatória
- Health HTTP 200 e modelo esperado.
- Tool Calling real com `mode=openai-responses-tool-calling`, `simulate_cash_impact` em `tool_calls` e respectivo `tool_results`.
- BrasilAPI e BCB exibem status, latência e valores quando disponíveis.
- Conversa com fallback amigável e `request_id`.
- Planos: editar, salvar, rejeitar, contrapropor, reavaliar, aprovar e exportar JSON.
- Avatar fala “Équis” e anima; imagens não sobrepõem texto.
- Logs de função sem segredos; revisar custo e latência.
- Produção bloqueada até autorização expressa.

## Persistência / HITL
A central utiliza `localStorage`, apropriado apenas para demonstração single-browser. Produção requer autenticação, tenant, RBAC/ABAC, versionamento, auditoria server-side, expiração de aprovação, idempotência e separação de funções.
