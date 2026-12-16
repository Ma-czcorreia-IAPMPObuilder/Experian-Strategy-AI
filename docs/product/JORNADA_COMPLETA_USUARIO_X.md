# Jornada completa do usuário — Experian Strategy AI

1. Entrar e contextualizar: selecionar empresa/caso e informar objetivo.
2. Entender a intenção: X classifica a solicitação e pede contexto quando necessário.
3. Enriquecer/consultar: APIs autorizadas (BCB SGS 432 como contexto macroeconômico; BrasilAPI para CNPJ público quando aplicável).
4. Analisar: ferramentas allowlisted priorizam recebíveis e calculam cenários deterministicamente.
5. Recomendar: X apresenta 3+ opções com racional, premissas, impacto ilustrativo e riscos.
6. Editar e decidir (HITL): usuário altera valor, prazo, canal, responsável e condição; aprova, rejeita com motivo ou contrapropõe.
7. Reavaliar: X devolve nova versão; não aprova automaticamente.
8. Acompanhar: consultar plano, resultados, histórico, logs e status das integrações.
9. Aprender: feedback sinaliza recomendação útil, editada ou rejeitada.

## Pontos de contato
- Web: dashboard, chat, insights, plano editável, aprovação e relatórios.
- Mobile: revisão compacta, alertas e aprovação contextual; fase futura.
- API/ERP: consulta de carteira e retorno estruturado; fase futura com autenticação/escopo.
- WhatsApp Business: somente com integração oficial, opt-in, templates aprovados e controles de identidade.
- BPO/contador: acesso delegado e auditoria por empresa.

## Estados do X
Ouvindo → Analisando → Orquestrando → Recomendando → Seguro/HITL.

## Handoff humano
Encaminhar quando modelo/quota indisponível; integração falhar; dados inconsistentes; tool inválida; usuário contestar premissas; cliente estratégico/disputa/alçada fora da regra. O handoff leva código, request ID quando disponível, contexto mínimo e ação pendente.

## Jornada de demonstração
Pergunta sobre caixa → consulta carteira sintética → priorização → simulação → 3 recomendações → edição → rejeição e contraproposta → reavaliação → aprovação demonstrativa → histórico. Nenhuma mensagem é enviada.

## Jornada financeira ampliada
- Financeiro: entender caixa, obrigações, recebíveis vencidos/a vencer e concentração por cliente.
- Cenários: comparar saldo projetado conservador, base e favorável e suas premissas.
- Crédito: simular prestação e juros nominais; solicitar propostas formais para comparar CET e custos completos.
- Negativa: selecionar hipótese educativa, organizar evidências e pedir ao credor o motivo real.
- Risco: examinar atraso/exposição/concentração, escolher mitigação e acompanhar impactos qualitativos.
- Integração pública: em falha BCB/SGS, explicar indisponibilidade e encaminhar para Integrações.

## Entrada pelo cockpit executivo
A jornada começa na Tela Inicial. O cockpit mostra oito módulos: saúde financeira, clientes/recebíveis, risco prioritário, crédito/endividamento, planos, decisões pendentes, integrações e governança. Cada widget oferece CTA para a página lateral correspondente. O usuário personaliza visibilidade e ordem, salva a configuração no navegador ou restaura o padrão. A atualização sob demanda verifica /api/health e /api/selic e explicita indisponibilidade.


## Jornada ampliada — leitura e preparação de dados
Depois de atuar em caixa, carteira, risco e planos, o usuário pode consultar Relatórios para consolidar indicadores e ir a Configurações para carregar uma amostra CSV com revisão de duplicidades. O usuário mantém controle da gravação e pode exportar ou limpar a base local. A etapa de integração real permanece futura e requer conexão autorizada.
