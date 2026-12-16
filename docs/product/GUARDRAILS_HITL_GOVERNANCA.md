# Guardrails HITL — governança, responsabilidades e resolução

## Objetivo

A área Guardrails HITL centraliza controles para impedir que recomendações do agente sejam confundidas com autorização para executar ações. Ela substitui a antiga tela Métricas PM e separa política, responsabilidade e resolução operacional.

## Linha de base obrigatória

Os seis controles abaixo permanecem ativos e não podem ser desativados pelo console:

| ID | Domínio | Controle | Comportamento |
|---|---|---|---|
| GR-001 | Privacidade / LGPD | Finalidade, origem, base legal e consentimento | Bloquear quando não houver evidência suficiente |
| GR-002 | Comunicação / cobrança | Envio de mensagem ou contato externo | Exigir revisão e aprovação humana |
| GR-003 | Financeiro | Pagamento, contratação, renegociação vinculante ou obrigação financeira | Exigir ação humana; nenhuma execução autônoma |
| GR-004 | Crédito / risco | Aprovação/negação, alteração de limite ou medida restritiva | Bloquear decisão automatizada |
| GR-005 | Contestação / divergência | Título contestado ou dados conflitantes | Suspender a régua e encaminhar para conciliação humana |
| GR-006 | Governança / auditoria | Fonte, versão, justificativa, responsável e evidência | Monitorar e sinalizar ausência de rastreabilidade |

Regras complementares podem ser criadas para o contexto do produto. Cada regra usa um dos modos: block, require_human ou monitor. Regras complementares podem ser editadas e pausadas; a linha de base não.

## Administração humana

A matriz de responsabilidades trabalha com papéis, não com nomes pessoais: Operações / Cobrança, Financeiro, Jurídico / Privacidade, Risco / Crédito, Gestão executiva, DPO / Encarregado e Produto / Tecnologia.

Cada domínio permite selecionar responsável principal e substituto. O console registra o papel responsável na decisão, a categoria do resultado, a justificativa e a referência de evidência.

## Ciclo de vida do caso

Estados do caso:

- blocked: ação bloqueada pelo controle; aguarda resolução/revisão.
- pending_human: exige decisão humana.
- monitoring: alerta sob observação; pode ser resolvido sem intervenção humana quando o próprio estado for conciliado e houver evidência.
- resolved_with_human: encerrado com papel humano, decisão, justificativa e evidência.
- resolved_without_human: encerrado sem intervenção humana, justificativa e evidência.

A classificação resolved_without_human não autoriza execução autônoma de comunicação, cobrança, pagamento, contratação, alteração de limite ou outro efeito externo. É reservada a situações como conciliação de dados, atualização de estado ou encerramento de alerta de monitoramento. O módulo impede esse caminho quando humanRequired=true.

## Persistência, evidência e limitações

Nesta versão, regras, matriz, casos e eventos são mantidos em localStorage e exportáveis em JSON. Os casos que aparecem na primeira abertura da tela são exemplos sintéticos; não são incidentes reais nem telemetria operacional.

O registro local não fornece autenticação, SSO, tenant ou RBAC real, segregação técnica de funções, trilha de auditoria imutável, carimbo confiável de tempo ou retenção corporativa, concorrência multiusuário, aprovação transacional ou integração com workflow externo.

Antes de uma operação corporativa, será necessário implementar backend autenticado, autorização por papel/tenant, persistência transacional, trilha append-only/imutável, política de retenção, monitoramento e integrações controladas. Ações externas devem continuar atrás de aprovação humana explícita e logs verificáveis.

## Segurança e limites

O console não envia mensagens, não executa pagamentos, não contrata, não altera cadastros, não consulta bases privadas de bureau e não toma decisões de crédito. Dados dos casos de exemplo são sintéticos; não inserir dados pessoais reais no armazenamento local.
