# Release notes — Agent X Reliability & Integrations · 15/12/2026

- OpenAI Responses API com Function Calling, modelo padrão `gpt-6-luna` e parâmetros de raciocínio/salida configuráveis.
- Retry 429 apenas para `rate_limit_exceeded` / `slow_down`, respeitando `Retry-After`; quota, crédito e spend limits não são repetidos.
- Códigos rastreáveis e mensagens amigáveis para `openai_credit_balance_exhausted`, `openai_project_spend_limit_exceeded`, `openai_rate_limit_wait_required`, entre outros; respostas trazem `request_id`, `fallback` e orientação HITL.
- Fallback local explícito por `POST /api/agent/demo`.
- Diagnóstico por `GET /api/health`; teste BrasilAPI por `GET /api/brasilapi`, com status, latência e amostra pública mínima; BCB/SGS 432 permanece contexto macroeconômico.
- UI da integração exige evidência de tool name e tool result para classificar Tool Calling como real; modo deterministic-demo é indicado como fallback.
- Grafia de tela preserva `X`; síntese pronuncia o nome próprio como “Équis”, com fala automática configurável e avatar fornecido animado durante fala.
- Menu Planos de Ações mantém três casos editáveis, histórico local, aprovar, rejeitar, contrapropor e reavaliar.

## Validação local
- 22/22 testes unitários passaram.
- `py_compile` e `node --check` passaram.
- `/api/health`, `/api/agent/demo` e `/api/agent` em modo sem chave retornaram HTTP 200 local; o último respondeu `deterministic-demo`.
- Pitch validado em 8 slides e 8 páginas PDF.

## Não comprovado
- Chamada real OpenAI no projeto Vercel, quota/Billing e logs remotos.
- APIs públicas em Preview, Browser E2E e publicação Vercel.
- Commit e Pull Request: branch remota foi criada; commit/PR pendentes.
- Produção não alterada.
