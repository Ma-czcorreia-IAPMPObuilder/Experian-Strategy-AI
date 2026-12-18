# Respostas à banca especialista — Experian Strategy AI | Agente X

**Case técnico PM Tech Specialist IA · referência: 18/12/2026**

> **Enquadramento:** esta resposta combina evidências do repositório e dos anexos, dados públicos com data e hipótese explicitamente identificada. O protótipo é demonstrativo e independente; não é produto oficial ou homologado da Serasa Experian. Não foram usados dados de bureau privado nem dados reais de clientes.

## 1. Capa e resumo

**Experian Strategy AI — da carteira à decisão, da decisão à ação, sempre com a pessoa responsável no controle.**

Em uma frase: **uma PME que hoje precisa cruzar caixa, recebíveis e contexto em sistemas dispersos ganha um copiloto que prioriza recebíveis, simula cenários e prepara planos explicáveis, com aprovação humana antes de qualquer ação externa.**

- Cliente-alvo e comprador: micro e pequenas empresas (PMEs), especialmente proprietário, controller ou analista financeiro de equipe enxuta. A Serasa Experian é a empresa vendedora, contratante e faturadora no modelo B2B2SMB; o CNPJ/tenant PME é o cliente e usuário.
- Estratégia comercial: oferta integrada como add-on/bundle no ecossistema Serasa Empresas, validando sobreposição/canibalização com Descomplica, Serasa Recupera e planos atuais. Packaging proposto: assinatura por CNPJ + franquia de tarefas qualificadas + créditos pré-pagos; excedente só com opt-in e teto. Não há preço do X aprovado.
- Produto construído: aplicação web demonstrativa com cockpit financeiro, carteira sintética unificada, agente conversacional X por texto/voz, quatro ferramentas allowlisted, estratégia de cobrança determinística, planos editáveis, relatórios e console de guardrails HITL.
- Estado de dados: 24 PMEs fictícias; nenhum CPF/CNPJ, e-mail, telefone ou endereço real na carteira canônica.
- Acesso à aplicação: https://experian-strategy-ai.vercel.app/
- Código-fonte: https://github.com/Ma-czcorreia-IAPMPObuilder/Experian-Strategy-AI

O nome visual permanece X; na fala sintetizada o nome é pronunciado “Équis”.

## 2. A dor — quem sofre, evidência e alternativa atual

### Persona e trabalho a realizar
A persona primária é o proprietário, controller ou analista financeiro de PME que acumula faturamento, cobrança e gestão de caixa. O trabalho a realizar (JTBD) é: “quando tenho títulos vencidos e compromissos próximos, quero saber o que tratar primeiro, por quê e qual próxima ação respeita o contexto e o relacionamento com o cliente”.

A dor não é somente localizar um título vencido. A causa pode ser atraso recorrente, calendário de liquidação, sazonalidade, glosa, repasse, falta de aceite, divergência documental ou contestação. Uma régua uniforme pode insistir na cobrança quando o correto seria conciliar evidências, confirmar o vencimento ou validar um repasse.

### Evidência pública de que o problema é relevante
- O Brasil tem mais de 24 milhões de pequenos negócios ativos em 2026; o Sebrae aponta participação de aproximadamente 96% dos negócios e 26,5% do PIB. O relatório de gestão do Sebrae para 2025 reporta também cerca de 80,5% dos empregos gerados no ano por pequenos negócios. Fontes: Sebrae, 26/06/2026 e Relatório de Gestão 2025.
- Em outubro de 2026, a Serasa Experian reportou 9,5 milhões de empresas inadimplentes, das quais aproximadamente 9,0 milhões eram micro e pequenas empresas; a variação anual da inadimplência das MPEs foi de 9,7%.
- A demanda de crédito das empresas cresceu 9,8% em 2025; entre MPEs, a alta foi de 10%.

Esses números dimensionam contexto econômico e pressão financeira; **não provam sozinhos que a experiência proposta é a solução desejada**. A validação específica da dor do X ainda exige entrevistas e observação de PMEs reais.

### Como o cliente resolve hoje
Hipótese de processo a validar em discovery: alterna ERP, extratos, planilhas, mensagens, telefone/e-mail e conferência manual; compara valor e atraso, mas nem sempre incorpora causa do atraso, contexto operacional, custo do canal e efeito no caixa. O pitch fornecido representa a jornada como carteira dispersa → priorização manual → contato individual → retorno em planilha. Essa jornada é uma hipótese/representação de persona, não resultado de entrevistas já realizadas.

## 3. Tamanho e impacto — sizing e premissas visíveis

### Mercado/contexto
O universo amplo de pequenos negócios no Brasil supera 24 milhões de empresas ativas segundo o Sebrae. Isso é referência contextual ampla, não o mercado endereçável (SAM) do produto.

### Hipótese bottom-up ilustrativa
Premissas de planejamento anteriores a discovery:
- 100.000 PMEs hipoteticamente elegíveis para um primeiro recorte de go-to-market (suposição a validar por canal, porte, setor, necessidade, capacidade de integração e disposição a pagar).
- 20% de uso recorrente: 20.000 empresas.
- 30 minutos poupados por semana por empresa: 0,5 hora.
- 52 semanas por ano.

**Capacidade potencial poupada = 20.000 × 0,5 hora × 52 = 520.000 horas/ano.**

É um sizing de oportunidade operacional, não TAM validado, número de clientes, economia observada ou promessa comercial. O valor financeiro dessa capacidade depende de custo-hora e da proporção efetivamente convertida em trabalho produtivo. Exemplo de sensibilidade: benefício bruto hipotético = horas poupadas × custo-hora carregado validado; não monetizar sem medir ambos.

### Impacto para cliente e negócio
Para a PME: tempo para identificar prioridade, visibilidade de vencidos/a vencer, qualidade da preparação de contato, prevenção de contato inadequado, conciliação de contestação e gestão de caixa.

Para a Serasa Experian: hipótese de maior adoção/retensão de jornada PME, expansão de relacionamento, eficiência de atendimento e receita incremental, conforme modelo comercial a definir. Não confundir recebível recuperado pela PME com receita da Serasa Experian.

### O que a amostra demonstra — e o que não demonstra
A base canônica data/demo_portfolio.json contém:
- 24 PMEs fictícias.
- 18 títulos vencidos: R$ 291.900.
- 6 títulos a vencer: R$ 60.500.
- Total de recebíveis: R$ 352.400.
- 2 registros com contestação explícita.
- Premissas financeiras separadas para uma PME agregada fictícia: caixa inicial R$ 82.000; obrigações de curto prazo R$ 98.000; saídas operacionais de 30 dias R$ 145.000.

O cenário de +5 pontos percentuais sobre R$ 291.900 equivale aritmeticamente a **R$ 14.595**. Em um recorte anterior do pitch, cinco clientes somavam R$ 58.600 e a simulação mostrava R$ 42.192 (72%). Esses valores são cenários aritméticos sobre dados sintéticos, não previsão, taxa de recuperação observada, benefício incremental ou ROI.

## 4. A solução — o que foi construído e como funciona

### Fluxo principal
1. Usuário abre o cockpit e consulta saúde financeira, recebíveis, envelhecimento e decisões pendentes.
2. Pergunta ao X por texto/voz; X interpreta a intenção e seleciona ferramenta allowlisted.
3. Backend consulta a carteira sintética única.
4. Ferramentas determinísticas calculam ranking, impacto em caixa, rascunho e follow-up.
5. X explica premissas, contexto, riscos e alternativas.
6. Usuário revisa, edita, rejeita ou aprova para um plano local.
7. Resultado é acompanhado; em produção futura, recebimento só pode ser marcado como realizado via fonte autorizada e conciliação.

### Onde a IA decide e age
- IA: entendimento de linguagem, classificação da intenção, seleção de ferramentas allowlisted e redação de explicações/rascunhos.
- Código determinístico: validação do dataset, cálculo de exposição, ranking, aging, índice operacional, estratégia, custos e cenários.
- Pessoa responsável: decide aprovar, editar, rejeitar, solicitar contraproposta ou encaminhar para humano.
- Nesta versão não há side effect externo: sem e-mail/WhatsApp/SMS, pagamento, contratação, negativação ou alteração cadastral.

### Telas e acesso
- Tela Inicial / cockpit executivo.
- Converse com X.
- Financeiro.
- Cobrança e Recebíveis.
- Análises de Riscos.
- Planos de Ações.
- Guardrails HITL.
- Integrações, Relatórios e Configurações.
- Nova aba Gestão & Performance: OKRs, KPIs, North Star, dicionário, Go Live, rollout, sustentação e experimentos.

Aplicação publicada de produção (baseline main): https://experian-strategy-ai.vercel.app/  
Branch da evolução: feat/executive-dashboard-product-performance-20261218. A URL Preview deve ser preenchida após o deployment desta branch e validação do endpoint.

## 5. Como foi construído — arquitetura, APIs, IA, trabalho humano e correção

### Arquitetura resumida
Frontend web responsivo (HTML/CSS/JavaScript) → funções Python serverless → Agent/Policy → OpenAI Responses API e Function Calling quando configurado → ferramentas allowlisted e serviços determinísticos → resposta explicável → revisão HITL.

Ferramentas de domínio:
- rank_receivables: priorização operacional de até 24 títulos.
- simulate_cash_impact: cenário aritmético de impacto em caixa.
- draft_collection_action: rascunho consultivo, sem envio e respeitando canais sintéticos elegíveis.
- create_followup_plan: tarefas locais de acompanhamento.
- Endpoint separado /api/collections: estratégia determinística de cobrança.
- /api/health: status e modo do backend.
- /api/selic: Banco Central/SGS 432 como contexto macroeconômico.
- /api/brasilapi: verificação de conectividade com BrasilAPI/CNPJ, com amostra mínima.

### Uso de IA
O registro de construção identifica ChatGPT como principal apoio, além de Claude, Grok, Gemini, Perplexity, Gamma e Veo 3 Google Studio para atividades de criação, pesquisa, texto, apresentação e vídeo. As ferramentas geraram/revisaram ideias, estrutura, código, documentação, materiais visuais e casos de teste; a integração, validação, cálculo e decisão de produto foram revisados e conduzidos no projeto.

### O que o LLM não faz
Não calcula score/rating, probabilidade de default, juros, perda esperada ou caixa oficial; não acessa bases privadas; não escolhe canais fora da allowlist; não envia comunicações, paga, contrata, negativa ou altera cadastro. O fallback determinístico é identificado e não deve ser descrito como uma chamada bem-sucedida ao LLM.

### Exemplo concreto de correção/controle
A evolução substituiu registros iniciais por uma carteira canônica de 24 PMEs e alinhou as páginas e funções de backend à mesma fonte JSON. A história de commits registra correções para remover valores antigos de cinco recebíveis e derivar o resumo do chat dos totais canônicos. A correção estrutural foi impedir que a IA ou views isoladas apresentassem números inconsistentes: domínio e somas ficaram no código/dataset versionado, com testes de integridade e regressão. Isso é correção do produto/engenharia apoiada por IA, não uma alegação de que o modelo “aprendeu” ou foi retreinado.

### Limitações técnicas explicitadas
Testes mock do Tool Calling não provam chamada real ao modelo. O POST conversacional ponta a ponta precisa ser validado num Preview com chave e quota autorizadas. A documentação e o pitch anterior identificam que a disponibilidade de billing/quota limitou os testes reais em uma etapa. O modo da aplicação deve expor claramente openai-responses-tool-calling ou deterministic-demo.

## 6. Hipótese, métricas e aprendizados

### Hipótese de produto
Uma recomendação contextual que conecta caixa, recebíveis, contexto operacional e risco, com revisão humana, pode reduzir o tempo de preparação da próxima ação e melhorar a qualidade de execução sem elevar reclamações, opt-out ou contatos indevidos.

### Métrica central
North Star: percentual de carteiras elegíveis com pelo menos uma ação aprovada e resultado financeiro real conciliado dentro da janela. A métrica depende de instrumentação, aprovação auditável e integração autorizada para conciliação.

Métricas do piloto:
- Activation Rate, TTV, Task Completion Rate.
- Recomendações apresentadas, editadas, aprovadas, rejeitadas e contrapropostas.
- Ação aprovada e recebimento conciliado.
- Aging, variação de atraso e custo por ação.
- Reclamações, opt-out e contato indevido.
- NPS, CSAT e CES.
- Task Success, Tool Calling Success, fallback, latência e custo por tarefa.
- Disponibilidade, incidentes, MTTR e custo de sustentação.

### O que foi testado / evidência
- Dataset versionado e integridade de 24 registros.
- Cálculos determinísticos e coerência de totais entre telas/APIs.
- Estratégia sintética respeitando flags de canal.
- Testes Python/JavaScript e CI/pacote conforme os registros de cada commit.
- Smoke checks GET relatados no pitch de produção: página, health, carteira e asset HITL 200; BrasilAPI 200.
- BCB/SGS devolveu dado futuro e foi bloqueado com 503, para não exibir como taxa corrente.

### O que não funcionou ou não está provado
- Não há entrevistas com PMEs, cohort de piloto, telemetria de uso ou NPS.
- Não há recuperação conciliada, ROI real, CAC, churn ou NRR.
- E2E visual/browser e POST conversacional real não estavam comprovados na validação documentada do pitch.
- A resposta BCB/SGS não foi exibida quando a data veio inconsistente; a aplicação informa a contingência.
- Aprovações, planos, CSV e guardrails locais não equivalem a persistência multi-tenant, RBAC ou auditoria corporativa.

## 7. Escala e riscos — segurança, LGPD, qualidade, custo e produção

### Segurança e privacidade
- Dados demonstrativos são sintéticos e não contêm identificadores pessoais/contatos.
- Chaves somente em variáveis de ambiente protegidas; nunca no frontend ou Git.
- Minimização, finalidade/base legal, retenção, descarte, criptografia, segregação de tenants, RBAC/SSO, logs redigidos e resposta a incidentes são requisitos para dados reais.
- RIPD/DPIA deve ser avaliado com DPO/Privacidade/Jurídico segundo o tratamento e risco.
- Não misturar CSV local com carteira financeira sem chave de identidade, autorização e conciliação.

### Risco de IA e qualidade
Alucinação é mitigada por ferramentas allowlisted, cálculos determinísticos, schema, limites, fallback explícito, eval set versionado, red team, revisão humana e rastreabilidade. O modelo não deve tratar dados sintéticos como fatos, inferir consentimento real ou tomar decisão restritiva.

### Custo e observabilidade
Medir tokens, custo por sessão/tarefa bem-sucedida, latência P50/P95/P99, chamadas de ferramenta, retries, fallback, custo de canal, infraestrutura e suporte. Definir budget por tenant/sessão, quotas, timeouts, cache, circuit breaker e revisão de custo por modelo. O custo ilustrativo de canal no dataset não é cotação contratada.

### Mudanças necessárias para produção
Backend multi-tenant; SSO/RBAC; banco central com isolamento e retenção; auditoria append-only; integrações ERP/CRM/bureau aprovadas; OAuth e rotação de segredos; ingestão e conciliação; governança de modelos; avaliações e red team; observabilidade/FinOps; suporte, runbooks, backups e continuidade; UAT/E2E e privacy/security sign-off.

## 8. Próximos passos e recomendação

### 0–30 dias: fechar evidências técnicas
- PR e Preview da atualização; CI completo; browser E2E nos fluxos principais e responsividade.
- Teste POST real do agente em ambiente autorizado com quota e confirmação do modo.
- Verificar endpoints, logs, erros e falhas de integração; corrigir contingência SGS.
- Instrumentar eventos mínimos e definir owners/contratos de KPI.

### 30–60 dias: discovery e piloto
- 5–10 entrevistas com PMEs e baseline do processo atual.
- Piloto controlado com empresas consentidas/contratadas, tarefas e grupo comparável.
- Medir tempo até primeira ação, aprovação, esforço, satisfação, custo e resultado conciliado.
- Fazer benchmark de tarefa com produtos adjacentes e processo atual, mediante autorização e condições comparáveis.

### 60–90 dias: prontidão empresarial
- Multi-tenancy, SSO/RBAC, logs append-only, retenção, integração read-only e auditoria.
- Evals, red team, revisão LGPD/Segurança, SLO/SLA, runbooks e continuidade.
- Atualizar business case com Finanças e decidir escala, reposicionamento ou interrupção.

### Recomendação
**Evoluir para discovery e piloto controlado.** Não interromper a hipótese, mas também não escalar nem aumentar autonomia agora. O mercado interno já possui capacidades adjacentes em Serasa Recupera e Serasa Empresas/Descomplica; a hipótese do X precisa ser testada como orquestração transversal, experiência supervisionada e integração complementar, sem alegar superioridade antes de validação.

### Avaliação independente indicativa
A autoavaliação existente no repositório é 92/100, distribuída em: problema/visão de produto 24/25; solução agêntica/IA 22/25; execução/qualidade 18/20; confiabilidade/segurança/escala 14/15; comunicação/processo 14/15. **É uma simulação independente, não nota oficial, promessa ou garantia da banca.** A principal lacuna que pode derrubar a avaliação é a falta de validação E2E com modelo real e evidência de PMEs/valor medido.

## Fontes públicas utilizadas
1. Sebrae, “Pequenos negócios somam 24 milhões de empresas ativas” (26/06/2026): https://agenciasebrae.com.br/dados/pequenos-negocios-somam-24-milhoes-de-empresas-ativas/
2. Sebrae, Relatório de Gestão 2025: https://api-lai.sebrae.com.br/ArquivosPortalLai/Nacional/Presta%C3%A7%C3%A3o%20de%20Contas/20260323_Rel_GestaoSebraeNacional_2025_v13.pdf
3. Serasa Experian, Indicadores Econômicos — outubro/2026: https://www.serasaexperian.com.br/conteudos/indicadores-economicos/
4. Serasa Experian, Demanda das empresas por crédito em 2025 (25/02/2026): https://www.serasaexperian.com.br/sala-de-imprensa/indicadores/busca-das-empresas-por-credito-tem-alta-de-quase-10-em-2025-aponta-serasa-experian
5. Serasa Experian, agente IA Serasa Recupera (03/12/2026): https://www.serasaexperian.com.br/sala-de-imprensa/pmes/serasa-experian-lanca-agente-de-ia-que-recomenda-estrategia-de-cobranca-para-pmes/
6. Serasa Experian, app Serasa Empresas/Descomplica (15/12/2026): https://www.serasaexperian.com.br/sala-de-imprensa/pmes/serasa-experian-lanca-app-que-reune-gestao-financeira-e-negociacao-de-dividas-para-pmes/
7. Serasa Experian, Descomplica: https://empresas.serasaexperian.com.br/serasa-descomplica
8. Serasa Experian, Serasa Recupera: https://empresas.serasaexperian.com.br/serasa-recupera


## Anexo comercial — venda pela Serasa Experian, receita e operação

### Modelo de venda e monetização
- B2B2SMB: Serasa Experian é merchant/contratante/faturadora; PME contrata por CNPJ e utiliza o X.
- Distribuição prioritária: cross-sell no app Serasa Empresas, self-service, inside sales para PME de maior complexidade, inbound e parceiros/embedded homologados.
- X deve ser SKU integrado, add-on ou bundle, não uma oferta paralela que canibalize produtos já existentes. Validar attach rate, receita incremental e impacto em churn com o Product Line Owner.
- Monetização proposta: assinatura por CNPJ + franquia mensal de Tarefas Qualificadas X (TQX) + créditos pré-pagos opcionais; excedente pós-pago apenas com opt-in e teto de gasto.
- TQX é uma tarefa de valor definida por catálogo e critério de sucesso, não um token de LLM. Tarefa com erro, timeout, retry interno, duplicidade ou falha de provedor não deve ser faturada duas vezes.
- Não foi aprovada tabela comercial do X, preço unitário, volume de franquia ou comissão. Valores públicos atuais do Serasa Empresas são referência de portfólio, nunca preço atribuído a este novo produto.

### Billing, MLOps e LLMOps
A arquitetura-alvo inclui catálogo e entitlements, metering no backend, ledger imutável/idempotente, rating, invoice preview, integração corporativa de billing/ERP/fiscal/PSP, reconciliação, disputa/refund e cancelamento. Observabilidade deve distinguir métricas de serviço, custo interno e unidades faturáveis: tokens/latência/erros e custo por tenant/tarefa não são equivalentes a invoice.

MLOps/LLMOps requer dataset/model/prompt registry, eval set, tracing, qualidade online, versionamento de tools, budgets, routing, fallback transparente, canary/rollback, detecção de drift e revisão humana. Monitorar CAC, attach, conversão, ARPA, MRR/ARR, gross/contribution margin, CAC payback, GRR/NRR, churn, billing accuracy, revenue leakage, cost-to-serve, custo por tarefa, tokens, latência e qualidade.

### Limite real desta release
A aba **Comercial & Billing** implementada em Gestão & Performance é blueprint e simulador local de unit economics; **não** existe integração corporativa de faturamento, captura multi-tenant de consumo, ledger, emissão fiscal, gateway/PSP, cobrança, cancelamento ou dunning real. Não são realizadas cobranças nem armazenados dados de cartão. O desenho e os gates estão documentados em docs/commercial/GO_TO_MARKET_BILLING_MLOPS_LLMOPS.md. Billing real depende da plataforma corporativa aprovada e dos gates Financeiro/Pricing, Fiscal/Jurídico, Security/Privacy e Technology.

### Evidência pública de posicionamento e billing
- Planos pós-pagos Serasa Empresas: Essencial, Controle e Controle Total, valores exibidos na consulta pública de 18/12/2026. https://empresas.serasaexperian.com.br/planos-pos
- Ofertas PME e pacotes de créditos: https://empresas.serasaexperian.com.br/pme/melhores-ofertas
- AWS SaaS Lens — consumo por tenant e metering: https://docs.aws.amazon.com/wellarchitected/latest/saas-lens/tenant-activity-and-consumption.html
- OpenTelemetry GenAI token metrics: https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/gen-ai-token-metrics.md
- MLflow production tracing: https://mlflow.org/docs/latest/genai/tracing/prod-tracing

