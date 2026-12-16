# Relatórios e Configurações — especificação funcional e operacional

## Objetivo

Tornar a leitura gerencial consistente entre as áreas e preparar a solução para receber dados de PME com controle de qualidade, sem introduzir duplicidade nem aparentar integrações que ainda não existem.

## Relatórios — definição funcional

A tela consome as mesmas fontes de estado já usadas pelas páginas de domínio:
- portfolio: recebíveis sintéticos, cliente, valor e dias de atraso.
- financeSnapshot(): carteira total, vencidos, vincendos, caixa, compromissos e saídas operacionais.
- actionPlans: planos, status, ações e decisões locais.
- riskSignal(receivable): o mesmo índice operacional e os mesmos fatores explicáveis da aba Análises de Riscos.
- selic: quando consultada nesta sessão, exibe somente o estado disponível; indisponibilidade permanece explícita.
- experian_strategy_ai_client_registry_v1: cadastro de clientes importado localmente.

### Seções do relatório
1. Resumo executivo: recebíveis totais, vencidos, cobertura de caixa e clientes cadastrados.
2. Saúde financeira: caixa, obrigações, recebíveis a vencer/vencidos e cenários em 30 dias.
3. Envelhecimento da carteira: faixas 1–15, 16–30 e 31+ dias.
4. Exposição por cliente: valor vencido, atraso, participação e prioridade operacional.
5. Risco operacional por cliente: sinal, índice sintético e fatores de atraso, exposição e concentração reutilizando riskSignal().
6. Planos e governança: quantidade de planos, decisões aguardando revisão, aprovadas e rejeitadas localmente.
7. Qualidade e integrações: quantidade de clientes importados e status do serviço público consultado.

### Regras de consistência
- Não recalcular métricas com premissas diferentes das páginas Financeiro e Cobrança.
- Não somar cadastros importados ao saldo financeiro da carteira sem relacionamento por chave e conciliação.
- Não converter heurística de atraso em score de crédito.
- Exibir premissas e avisos de simulação; separar saldo observado de cenário matemático.
- Exportação CSV identifica seção, indicador, valor e unidade.
- Impressão usa a função nativa do navegador (Imprimir / Salvar como PDF).

## Configurações — importação e conectores

### Importação CSV
Formato aceito: CSV UTF-8, até 2 MB e 10.000 linhas. Separadores ;, , e tab são aceitos.

Cabeçalhos reconhecidos:
- Nome/razão social: nome, nome_cliente, razao_social, empresa, cliente.
- Documento: cnpj, cpf_cnpj, documento, taxid.
- Identificador externo: id_cliente, codigo_cliente, external_id, customer_id.
- E-mail, telefone, segmento e status.

Fluxo:
1. Usuário seleciona arquivo.
2. O navegador lê o arquivo localmente.
3. O sistema mapeia cabeçalhos e mostra prévia.
4. A prévia conta novos, mescláveis, conflitos para revisão e inválidos.
5. Somente após confirmação a base local é atualizada.

### Estratégia de deduplicação
Chaves fortes, nesta ordem:
1. Documento normalizado (somente dígitos; aceita 11 ou 14 caracteres nesta demonstração).
2. Identificador externo combinado com a origem do sistema.
3. E-mail normalizado + nome normalizado.

Regras adicionais:
- Mesmo nome sem chave forte ou e-mail com nome divergente é marcado para revisão; não é mesclado silenciosamente.
- Se identificadores fortes apontarem para mais de um registro existente, o item vai para revisão.
- Registros sem nome ou chave de identidade são rejeitados.
- Na mesclagem, campos vazios podem ser preenchidos; valores existentes não são sobrescritos automaticamente por conflitos.
- Reimportar o mesmo arquivo deve detectar registros existentes, não criar novas linhas.

### Integração simulada
ERP PME Demo adiciona cinco registros sintéticos e utiliza IDs externos estáveis para que a repetição da sincronização seja idempotente. O estado da simulação e os clientes ficam no localStorage deste navegador. Nenhum ERP, SQL Server, MySQL, PostgreSQL, CRM ou API externa é realmente chamado.

### Integração real — pré-requisitos
- API/OAuth oficial ou conector suportado, contrato de dados e escopos de acesso.
- Segredos em variáveis protegidas/cofre no backend; nunca no frontend.
- Conexões somente leitura para sincronização cadastral, com limites por tenant.
- Chaves idempotentes, controle de versão, logs redigidos e trilha de auditoria.
- Mapeamento de empresa/tenant, retenção, exclusão e fluxo de correção/mesclagem.
- Homologação com dados autorizados e política LGPD validada.

## Segurança e privacidade

Usar apenas dados sintéticos ou anonimizados nesta demonstração. O armazenamento local não oferece sincronização multi-dispositivo, tenant isolation, SSO, RBAC ou retenção corporativa; não é apropriado para dados pessoais reais ou dados financeiros confidenciais. Um piloto real deve migrar para backend autenticado e base controlada.

## Critérios de aceite

- Relatório usa estados compartilhados existentes e mostra aviso de dados sintéticos.
- Exportação inclui dados de domínio e não altera a base.
- Prévia do CSV não grava dados.
- Confirmar importação aplica deduplicação e contabiliza novos/mescláveis/revisão/inválidos.
- Repetir sincronização ERP Demo não aumenta contagem de clientes.
- Conflitos de identidade não são mesclados automaticamente.
- Usuário consegue exportar e limpar a base local.
- Nenhuma credencial é solicitada ou armazenada no navegador.
