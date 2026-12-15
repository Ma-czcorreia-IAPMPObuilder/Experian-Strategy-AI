# Central de Ajuda e Atendimento Humano — X

## Experiência de ajuda
A aplicação oferece dez respostas frequentes com busca e filtros. Os temas cobrem primeiros passos, dados sintéticos e carteira, cenários financeiros, aprovações HITL, limites de execução, modo demonstrativo, integrações, privacidade e atendimento. Após cada resposta do agente no chat, o usuário pode confirmar se resolveu ou abrir a central com a pergunta original pré-preenchida.

## Continuidade com atendimento humano
1. Usuário informa uma dúvida, um e-mail e concede consentimento explícito.
2. A interface cria um protocolo e guarda o contexto mínimo no navegador.
3. O endpoint `POST /api/handoff` valida consentimento, e-mail e tamanho dos dados.
4. O servidor só encaminha para URL HTTPS e token definidos nas variáveis protegidas do Vercel.
5. O header `Idempotency-Key` recebe o protocolo para reduzir pedidos duplicados.
6. A interface mostra “Encaminhado” somente se o canal responder HTTP 2xx; nos demais casos, mostra “Salvo localmente — ainda não enviado”.
7. O usuário pode copiar ou baixar o protocolo e encaminhá-lo por um canal oficial autorizado.

## Configuração
Criar estas variáveis no Vercel, separadamente em Preview e Production:
- `HUMAN_SUPPORT_WEBHOOK_URL`: endpoint HTTPS oficial do CRM/helpdesk.
- `HUMAN_SUPPORT_WEBHOOK_TOKEN`: bearer token do endpoint, mantido como segredo.

O webhook recebe JSON com protocolo, nome opcional, e-mail, dúvida, categoria, página e consentimento. Deve responder HTTP 2xx quando registrar a solicitação e pode incluir `ticket_id` ou `id`.

## Privacidade e limites
Não solicitar nem enviar senhas, tokens do usuário, chaves privadas, dados de cartão ou documentos pessoais. O pedido contém somente dados fornecidos pelo próprio usuário, com consentimento. O protótipo guarda histórico em localStorage, limitado aos últimos 20 registros no navegador. Uma operação corporativa deve migrar histórico para backend autenticado, RBAC, política de retenção, trilha de auditoria e controles antiabuso do CRM. Nenhum envio externo ocorre sem webhook configurado.
