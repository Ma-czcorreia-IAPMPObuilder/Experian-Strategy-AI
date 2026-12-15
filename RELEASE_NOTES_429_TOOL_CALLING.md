# Release notes — correção do agente X e diagnóstico de integrações

## Alterações
- Retry limitado para HTTP 429 transitório, respeitando `Retry-After` e backoff exponencial limitado.
- Separação de erro de quota/billing (`openai_quota_exceeded`) e rate limit persistente (`openai_rate_limit_exceeded`). Erros de quota não são repetidos inutilmente.
- Payload Responses API sem parâmetros de sampling desnecessários, reduzindo risco de incompatibilidade entre famílias de modelos.
- Uso do modelo configurado no ambiente; fallback padrão do pacote atualizado para `gpt-6-luna`. A disponibilidade real do modelo precisa ser confirmada no projeto OpenAI.
- Mensagens de erro mais amigáveis e rastreáveis, com orientação para configuração e fallback.
- Endpoint `POST /api/agent/demo` para acionar fallback local explicitamente.
- Endpoint `GET /api/brasilapi` para teste público de conectividade BrasilAPI/CNPJ com status e latência mínimos.
- Página Integrações com botões de verificação de configuração, teste de APIs públicas e teste do Tool Calling.
- Fala do nome próprio `X` como `Équis`, preservando a grafia `X` na interface; voz com pitch mais amigável e animação do avatar durante a fala.

## Validação executada nesta versão
- 8 testes unitários passaram, incluindo Tool Calling mockado, retry 429 e quota sem retry.
- `py_compile` passou para `server.py` e módulos em `api/`.
- `node --check` passou para o JavaScript extraído de `index.html`.
- Testes HTTP locais passaram para `/api/health`, `/api/agent` em modo demo e `/api/agent/demo`.

## Não comprovado / pendente
- Chamada real à OpenAI com a chave e o modelo do projeto Vercel.
- Disponibilidade/compatibilidade do alias `gpt-6-luna` com Responses API e Tools na conta configurada.
- Chamadas externas BCB/BrasilAPI no ambiente de Preview.
- Build/deploy Vercel, logs remotos, branch, commit e Pull Request: não executados por falta de integração autenticada.
- Produção: não alterada.
