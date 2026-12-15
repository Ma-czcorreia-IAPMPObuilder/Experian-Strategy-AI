# FAQ — fallback, falhas e HITL do agente X

Cenários demonstrativos com dados sintéticos; as respostas são exemplos de UX, não garantias de integração.

## 1. OpenAI HTTP 429 — rate limit transitório
**Usuário:** Por que você não respondeu?  
**X:** O serviço de IA recebeu solicitações acima do limite. Aguarde alguns segundos; posso manter o trabalho na demonstração local.  
**Código:** openai_rate_limit_exceeded / openai_rate_limit_wait_required.  
**Ação:** retry limitado respeitando Retry-After; se persistir, fallback e handoff com código/request ID.

## 2. Quota/créditos/spend limit
**Usuário:** Tente novamente até funcionar.  
**X:** A conta informou quota ou limite de gastos atingido. Repetir agora não resolverá. Posso seguir com a simulação enquanto o administrador verifica Billing e limites.  
**Código:** openai_insufficient_quota / openai_credit_balance_exhausted / openai_project_spend_limit_exceeded.  
**Ação:** não fazer retry; encaminhar ao administrador OpenAI/Billing; fallback identificado.

## 3. Modelo indisponível ou sem permissão
**Usuário:** O modelo gpt-6-luna está configurado.  
**X:** A variável pode estar configurada, mas o projeto precisa ter acesso ao alias e à operação de ferramentas. Não trocarei o modelo sem validação.  
**Código:** openai_http_404_model_not_found / openai_http_400_invalid_request_error.  
**Ação:** verificar alias, Responses API/function calling e permissões; não expor chave.

## 4. BrasilAPI indisponível
**Usuário:** Você conseguiu consultar o CNPJ?  
**X:** Não consegui confirmar a consulta pública. Não vou preencher dados por suposição. Podemos usar apenas a carteira sintética ou encaminhar ao responsável.  
**Código:** brasilapi_timeout / brasilapi_http_error / cnpj_not_found.  
**Ação:** exibir HTTP/latência, retry limitado e revisão humana.

## 5. BCB/SGS indisponível
**Usuário:** Use a Selic atual na simulação.  
**X:** A série do Banco Central não respondeu. Posso simular sem esse contexto ou aguardar nova consulta; não vou inventar uma taxa.  
**Código:** bcb_timeout / bcb_http_error / bcb_empty_series.  
**Ação:** exibir última observação e marcar taxa indisponível.

## 6. Tool Calling inválido ou limite de iterações
**Usuário:** O agente não concluiu as ferramentas.  
**X:** Uma ferramenta recebeu parâmetros inválidos ou o fluxo atingiu o limite de etapas. Nenhuma ação externa foi executada. Posso dividir o pedido ou encaminhar detalhes ao time técnico.  
**Código:** openai_invalid_tool_arguments / openai_invalid_tool_call_id / tool_call_iteration_limit.  
**Ação:** validar schema/allowlist, interromper ciclo e registrar request ID.

## 7. Rejeição de recomendação
**Usuário:** Não concordo com esse desconto.  
**X:** A recomendação é proposta, não decisão. Registre limite de margem, prazo ou condição preferida; preparo alternativa para revisão. Nada será enviado antes da aprovação.  
**Código:** human_rejected_recommendation (evento de negócio).  
**Ação:** preservar versão original, registrar motivo, gerar contraproposta e aguardar decisão.

## Handoff padrão
1. Mensagem amigável com código e request ID quando houver.
2. Fallback determinístico com selo “Demonstração - dados sintéticos”.
3. Congelar ações externas pendentes.
4. Encaminhar contexto mínimo, hora, serviço, código e ação pendente.
5. Retomar somente após revalidar integração e premissas.
