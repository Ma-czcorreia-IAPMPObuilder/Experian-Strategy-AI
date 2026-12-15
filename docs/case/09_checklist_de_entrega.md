# Checklist de Entrega — release para revisão

## Implementação
- [x] Tela Cobrança e Recebíveis com simulação por recebível.
- [x] Criticidade, score/rating/perfil sintéticos, canais elegíveis e recomendação explicável.
- [x] Régua de cobrança e estimativa de custo por etapa/canal.
- [x] Mensagem consultiva preparada, nunca enviada.
- [x] Voz em segmentos curtos, fila serializada, pt-BR, parar fala e tratamento de erro.
- [x] Padronização de “corte de análise”.
- [x] Materiais do case e scorecard indicativo.

## Evidências técnicas (preencher após execução)
- Testes unitários: PASSOU — 40/40.
- Compilação Python: PASSOU — `python -m py_compile server.py api/*.py tests/*.py`.
- Sintaxe JavaScript: PASSOU — `node --check /tmp/index-inline.js`.
- Vercel Preview: READY — aguardando novo deployment após o último commit de alinhamento de rota.
- Smoke test da página, health check e endpoint de estratégia: PENDENTE.
- Logs de runtime: checados após o primeiro Preview; erro de importação corrigido, logs do Preview final aguardando.
- Teste de fala em iOS/Android reais: NÃO EXECUTADO.

## Segurança
- Dados e perfis de cobrança são sintéticos.
- Sem consulta a bureau privado.
- Sem envio de mensagens ou ações externas.
- Sem tokens no Git.

## Aprovação
- PR para revisão: aguardando criação após Preview final.
- Produção: BLOQUEADA ATÉ APROVAÇÃO EXPLÍCITA DO PRODUCT OWNER.