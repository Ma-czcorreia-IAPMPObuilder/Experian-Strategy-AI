# Fonte única de dados, Relatórios e Configurações — especificação

## Fonte canônica
- Arquivo versionado: data/demo_portfolio.json (v2026.12.15.1).
- 24 PMEs sintéticas e 24 recebíveis com ID estável.
- Campos: setor, porte, persona, região, contexto, comportamento, score/rating fictícios, perfil, fatores, consentimento de canal e dados do recebível.
- Totais reconciliáveis: 18 vencidos / R$ 291.900; 6 a vencer / R$ 60.500; total R$ 352.400.
- Contexto agregado de caixa separado: caixa R$ 82.000, obrigações R$ 98.000 e saídas 30 dias R$ 145.000.

O frontend carrega a fonte antes da renderização. As funções Python api/agent.py e api/collections_strategy.py leem o mesmo arquivo. Dashboard, Financeiro, Cobrança, Riscos, Insights, Planos e Relatórios derivam dela. Uma falha na carga bloqueia a demonstração de dados em vez de substituir silenciosamente a fonte por números fixos.

## Relatórios
A tela reutiliza:
- portfolio: carteira canônica.
- financeSnapshot(): soma de vencidos/vincendos e contexto agregado de caixa.
- riskSignal(receivable): heurística de risco interno exibida na área de Riscos.
- actionPlans: planos locais derivados da carteira e editados pelo usuário.
- selic: estado BCB/SGS, somente se consultado na sessão.
- CSV registry: cadastro adicional armazenado localmente, sempre separado da carteira financeira principal.

Seções: resumo de 24 empresas, caixa e cenários, aging apenas dos vencidos (1–15, 16–30, 31+), exposição por cliente, risco operacional, planos/decisões, qualidade/integrações. Exportação CSV usa colunas consistentes; impressão usa o navegador.

## Estratégia de dados e conciliação
- Não contar os títulos a vencer no saldo vencido nem no aging.
- Não agregar a base CSV local ao saldo financeiro sem uma chave explícita de identidade e conciliação.
- Não gerar duplicidades entre API e frontend; o arquivo JSON é a fonte comum.
- Se o dataset estiver ausente, inválido ou com IDs duplicados, a inicialização apresenta erro explícito e não usa cópia de fallback.
- As preferências e planos locais não substituem a fonte canônica.

## Configurações e CSV adicional
Importação CSV UTF-8 até 2 MB e 10.000 linhas, preview e confirmação. Identidade: documento normalizado; ID externo + origem; e-mail + nome. Conflitos seguem para revisão; mesclagem conservadora. A base fica em localStorage e permanece separada da carteira de recebíveis até a conciliação humana e uma migração para backend multi-tenant.

## ERP PME Demo
Simula sincronização idempotente com cinco IDs fictícios estáveis. Não chama ERP, CRM, SQL Server, MySQL, PostgreSQL ou API externa. Não solicitar connection string nem gravar segredo no browser.

## Benchmark e integrações futuras
O benchmark de 2026-12 mostra que bureaus, ERPs e plataformas de cobrança já atendem partes do fluxo. A camada proposta do X complementa esses sistemas com contexto operacional, simulação e plano supervisionado. Integração futura exige contrato/API/OAuth, consentimento/base legal, tenant, backend, trilha de auditoria, idempotência, retenção e monitoramento.

## Segurança
Usar somente dados sintéticos nesta versão. A amostra não tem identificadores pessoais ou canais de contato reais. Canais são elegíveis segundo o consentimento fictício definido no dataset; isso é regra de simulação, não consentimento real de titulares. Não há comunicação, pagamento ou alteração externa.

## Critérios de aceite
- As páginas e endpoints leem o mesmo JSON.
- Totais do dataset reconciliam para 24 clientes, 18 vencidos, 6 a vencer e R$ 352.400.
- Estratégias de cobrança não oferecem canal fora da lista autorizada/consentida.
- Títulos a vencer aparecem como prevenção, não atraso.
- Contestação aciona conciliação antes de cobrança.
- Planos, Insights e relatórios derivam do mesmo portfólio.
- CSV adicional não altera automaticamente carteira financeira.
- Nenhuma ação externa é executada sem autorização humana e integração real homologada.
