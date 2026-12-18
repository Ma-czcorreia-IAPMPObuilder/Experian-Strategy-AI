# Release — carteira unificada de 24 PMEs, benchmark e relatórios (branch de revisão)

## Escopo
- Fonte canônica data/demo_portfolio.json com 24 PMEs sintéticas, personas, contexto, comportamento, perfis fictícios, consentimento e recebíveis.
- Dashboard, Financeiro, Cobrança, Riscos, Insights, Planos e Relatórios alinhados ao mesmo dataset.
- Backend de agente e estratégia de cobrança lê o mesmo JSON.
- Cobrança distingue atraso, contestação e vencimento futuro; canais respeitam permissões e consentimento modelados.
- Financeiro e relatórios calculam exposição, aging e caixa dinamicamente.
- Configurações mantém importações CSV adicionais em cadastro local separado.
- Benchmark competitivo documenta bureaus, ERPs e plataformas de cobrança e posicionamento proposto do X.
- Pitch, roteiro, Q&A, scorecard, checklist e pacote completo atualizados.

## Totais de referência — amostra sintética
- 24 empresas.
- 18 recebíveis vencidos, R$ 291.900.
- 6 recebíveis a vencer, R$ 60.500.
- Total modelado R$ 352.400.
- Caixa agregado hipotético: R$ 82.000; obrigações: R$ 98.000; saídas operacionais de 30 dias: R$ 145.000.

## Limites
- Todos os registros e scores são fictícios; não há dados privados de Serasa Experian, SPC, Quod ou Equifax.
- Não consulta, envia, paga, contrata, negativa ou altera dado externo.
- CSV adicional fica no localStorage e não se mistura à carteira principal.
- ERP PME Demo é simulado, sem conectores reais.
- Score/rating sintéticos e índice operacional não são modelos validados.
- Benchmark é documental, com base em fontes públicas de fornecedores; não inclui testes de produto, preço ou resultados independentes.

## Validação e publicação
Registrar apenas resultados do CI e Preview deste branch/commit. Smoke HTTP, E2E/browser e voz em dispositivos físicos precisam ser executados e comprovados antes do merge. Produção permanece inalterada até aprovação explícita do Product Owner.


## Validação da versão com 24 PMEs — 16/12/2026
- HEAD `8b296a1af2abc09ac48d74e0c1213a4b73aa5f13`; CI #49699336396 SUCESSO.
- 71/71 testes Python; compilação Python; Node check dashboard e script inline; geração do pacote e upload completos.
- Artifact ID 16955155927, tamanho 35.098.526 bytes, SHA256 `eecd271061910d377211fb412ff08524cd01c02d813bfbb427889bf9f568f7c0`.
- ZIP local verificado sem erro de integridade.
- Preview para HEAD final não criado: Vercel retornou 402 `api-deployments-free-per-day` por limite diário. Não foi realizado deploy alternativo.
- O Preview READY anterior da branch é do commit `f7045bb6...` e não inclui a última correção da conversa X; não considerar homologado.
- Smoke HTTP/E2E browser da HEAD não realizados; nenhum grupo de erro runtime foi encontrado na janela consultada.
- Produção, aliases, variáveis e Root Directory não foram alterados.


## 15/12/2026 — correção de fala e timbre do agente X
- O nome do agente continua escrito como `X` e é pronunciado “Équis” apenas na camada falada.
- Valores em BRL são convertidos para palavras antes da síntese. Exemplos: `R$ 64.300` → “sessenta e quatro mil e trezentos reais”; `R$ 3.215` → “três mil, duzentos e quinze reais”.
- A notação `+5 p.p.` é pronunciada “mais cinco pontos percentuais”. A conversão inclui centavos e percentuais decimais; os valores exibidos na tela e os cálculos de domínio não são alterados.
- Perfil vocal padrão mais grave (pitch 0,78) e um pouco mais ágil (rate 1,04), pausas entre blocos reduzidas de 140 ms para 70 ms.
- Painel com preferência de timbre grave/masculino ou unissex, perfil neutro alternativo e seleção manual de voz pt-BR instalada. A API de voz do navegador não padroniza metadados de gênero; o resultado auditivo depende do dispositivo.
- Guardrails preservados: nenhuma ação externa, envio, pagamento ou alteração de dados.
- Testes automatizados de normalização textual adicionados. A validação auditiva em diferentes navegadores/dispositivos permanece complementar e não pode ser certificada apenas pelo CI.


## 16/12/2026 — Guardrails HITL e redução de duplicação na página de Riscos
- Análises de Riscos: a renderização genérica deixa de acrescentar um segundo cabeçalho com avatar; permanece apenas o hero específico “Risco por cliente: sinais, impacto e mitigação”.
- A navegação Métricas PM foi substituída por Guardrails HITL.
- A tela contém seis controles-base obrigatórios (privacidade/consentimento, comunicação externa, pagamentos/contratação, crédito/medidas restritivas, contestação e rastreabilidade). A linha de base é imutável na interface e no módulo de domínio.
- Regras complementares podem ser criadas, editadas, ativadas ou pausadas, com três modos: bloquear, exigir ação humana e monitorar.
- Matriz de responsabilidades por área contém papel principal e substituto; a identificação é por papel, sem exigir nomes pessoais.
- Casos possuem status pendente, bloqueado, monitoramento, resolvido com ação humana ou resolvido sem ação humana. A resolução exige justificativa e referência de evidência. Casos sinalizados com humanRequired=true não podem ser resolvidos sem intervenção humana.
- Casos e eventos de exemplo são sintéticos. Os dados são persistidos no localStorage do navegador e exportáveis em JSON; não representam telemetria real, RBAC ou auditoria corporativa imutável.
- Nenhuma ação externa, mensagem, pagamento, contratação, alteração cadastral ou decisão de crédito é executada pelo console.
- Testes automatizados verificam a máquina de estados, a proteção de guardrails-base, a regra de resolução sem ação humana e a renderização de cabeçalho único em Riscos.


## 18/12/2026 — modelo comercial PME, billing, Revenue Ops e MLOps/LLMOps

- Contexto explícito B2B2SMB: Serasa Experian comercializa/contrata/fatura; PME é cliente e usuária por CNPJ/tenant.
- Nova aba Gestão & Performance inclui Comercial & Billing e MLOps & LLMOps, com packaging, pricing hipotético, TQX, funil, faturamento, cancelamento, unit economics e métricas de retenção/expansão.
- Adicionada documentação docs/commercial/GO_TO_MARKET_BILLING_MLOPS_LLMOPS.md e atualização do GTM, North Star, Q&A, scorecard, mapa e README.
- Simulador de unit economics calcula MRR, ARR run-rate, COGS, gross margin, contribuição e CAC payback localmente.
- Limite intencional: não há metering real multi-tenant, ledger, emissão fiscal, billing/ERP/PSP, dunning ou cancelamento real. Nenhum cliente é cobrado; tudo depende de sistemas corporativos homologados e gates Financeiro/Fiscal/Jurídico/Segurança.
