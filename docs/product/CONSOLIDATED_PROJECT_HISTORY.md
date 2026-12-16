# Consolidação dos projetos — Desenvolver case de IA PME + Evolução Experian Strategy AI / Agente X

**Data de consolidação:** 15/12/2026  
**Produto:** Experian Strategy AI  
**Agente:** X. A pronúncia “Équis” aplica-se à fala sintetizada; na interface e em documentos escreve-se somente X.

## 1. Fontes, escopo e transparência

Esta síntese consolida o briefing original do desafio PM Tech Specialist IA (03/12/2026), o pitch de oito slides fornecido, as referências visuais anexadas, a documentação atual do repositório, os registros de testes/deploy disponíveis e o histórico de evolução acessível nesta sessão.

**Limite de acesso:** os textos integrais dos chats antigos intitulados “Desenvolver case de IA PME” e “Evolução de Produto Experian Strategy IA - Agente X” não estão disponíveis como transcrições completas no índice de arquivos desta sessão. Portanto, esta é uma consolidação verificável dos materiais e registros consultados, não uma transcrição literal de todos os turnos desses chats. O que não foi comprovado está sinalizado como hipótese, simulação ou pendência.

## 2. Desafio original e critérios

O desafio pede transformar uma dor de PME em produto funcional, publicado na web, construído com IA e conectado a pelo menos uma API real pública ou de sandbox. Valoriza visão de produto, execução, uso significativo de IA e maturidade técnica. Determina dados públicos, fictícios ou sintéticos e que qualquer efeito externo seja simulado ou passe por confirmação humana.

As dores sugeridas no briefing foram saúde financeira, cobrança, vendas, marketing e onboarding. O case escolheu cobrança/recebíveis conectada à saúde financeira: a PME vende a prazo, convive com atrasos, prioriza manualmente e alterna entre ERP, planilhas e mensageria, com risco de prejudicar o relacionamento comercial.

**Pesos oficiais de avaliação:**
- Entendimento do problema e visão de produto: 25%.
- Solução agêntica e uso de IA: 25%.
- Execução e qualidade técnica: 20%.
- Confiabilidade, segurança e escala: 15%.
- Comunicação e processo: 15%.

**Entregáveis requeridos:** aplicação publicada; repositório Git e README; documento de produto de até duas páginas; registro do uso de IA; visão de escala de até uma página; pitch de oito slides. A apresentação foi definida como 10 minutos de pitch, 10 minutos de demonstração e 10 minutos de perguntas.

## 3. Decisão de produto

**Proposta:** copiloto financeiro e de cobrança para PMEs. X transforma intenção em plano: prioriza recebíveis, simula impacto no caixa, prepara rascunhos consultivos e organiza follow-up. A pessoa responsável revisa, ajusta, aprova ou rejeita.

**Persona primária:** proprietário, controller ou analista financeiro de PME com equipe enxuta e responsabilidade simultânea sobre faturamento, cobrança e caixa.

**Job to be done:** saber quem tratar primeiro, qual canal é elegível e que sequência tem melhor custo-benefício, sem tomar decisões financeiras no escuro nem prejudicar a relação comercial.

**Hipótese de valor:** reduzir o tempo até a primeira ação qualificada e melhorar a regularização de recebíveis sem elevar reclamações, contatos indevidos ou opt-out. Ainda precisa ser medida com PMEs reais e baseline; não há resultado comercial causal comprovado.

**North Star:** percentual de carteiras elegíveis com ao menos uma ação aprovada por pessoa responsável e resultado conciliado dentro da janela definida.

## 4. Evolução consolidada do produto

### 4.1 Agente X e orquestração
- Interface conversacional por texto e voz.
- Nome visual e escrito “X”; na fala sintetizada, pronúncia “Équis”.
- Avatar 2D para conversa/menus e avatar 3D para a experiência de voz, com estados visuais.
- Jornada de cinco estados: Ouvindo, Analisando, Orquestrando, Recomendando e Seguro/HITL.
- Backend Python serverless, Responses API / Function Calling no caminho configurado, ferramentas allowlisted, validação de schema, tratamento de rate limit e fallback determinístico explicitamente identificado.
- Quatro ferramentas locais/demonstrativas: priorizar recebíveis, simular impacto no caixa, preparar rascunho consultivo e criar follow-up local.

### 4.2 Cobrança e recebíveis
- Carteira demonstrativa com cinco recebíveis e exposição vencida ilustrativa de R$ 64,3 mil.
- Priorização operacional por valor e atraso.
- Recomendação explicável de canal, régua e custo ilustrativo.
- Mensagens consultivas preparadas como rascunho, sem envio.
- Score, rating, perfil e comportamento de pagamento são sintéticos; não equivalem ao Serasa Score nem ao Rating Experian.

### 4.3 Financeiro e crédito
- Saúde financeira demonstrativa, cobertura de caixa e compromissos.
- Cenários conservador, base e favorável para 30 dias.
- Concentração por cliente e impacto de atrasos.
- Comparador de prestação Price com taxas fictícias.
- Orientação educativa sobre hipóteses de negativa, sem afirmar o motivo real do credor.
- A simulação de crédito não inclui CET, IOF, tarifas, seguros ou garantias; não constitui oferta de crédito.

### 4.4 Análises de Riscos
- Índice operacional sintético com fatores e racional explicável.
- Mitigação por cliente e cenários qualitativos.
- O índice não é score de bureau, probabilidade de default calibrada, perda esperada ou base única para decisão adversa.

### 4.5 Planos, Insights e governança
- Planos de ação editáveis, múltiplos casos, histórico local, aprovação, rejeição e contraproposta.
- Insights IA com edição e encaminhamento ao plano.
- Human in the Loop obrigatório. A aprovação no protótipo registra uma decisão local, mas não executa comunicação, pagamento ou alteração externa.
- Métricas PM: North Star, funil, KRs, ROI ilustrativo e guardrails.

### 4.6 Tela Inicial
- A página de entrada tornou-se cockpit executivo personalizável.
- Oito painéis: saúde do caixa; clientes/recebíveis; risco prioritário; crédito/endividamento; planos; decisões pendentes; integrações; indicadores/governança.
- Cada painel contém contexto, orientação e CTA para a página de detalhamento.
- O usuário pode ocultar, reordenar e restaurar widgets; as preferências são locais ao navegador.

### 4.7 Relatórios e Configurações — release em preparação nesta branch
- Relatórios consolida indicadores das páginas Financeiro, Cobrança e Recebíveis, Análises de Riscos e Planos de Ações.
- Configurações adiciona importação CSV com prévia e deduplicação, base local de clientes e sincronização ERP demonstrativa.
- O conector ERP é simulação funcional, não conexão real com ERP ou banco SQL. Integração real exige backend, credenciais protegidas, OAuth/API, tenant, permissões e auditoria.

## 5. Arquitetura e integrações

- Frontend web responsivo em HTML/CSS/JavaScript.
- Backend Python serverless na Vercel.
- Agente via Responses API / Tool Calling quando o ambiente possui chave e quota; fallback determinístico sinalizado.
- Cálculos financeiros e de cobrança permanecem determinísticos e verificáveis.
- APIs públicas avaliadas: Banco Central/SGS 432 como contexto macroeconômico e BrasilAPI para teste público de conectividade/CNPJ.
- Endpoints de health e de negócio foram validados por smoke tests.
- Na última validação de produção conhecida, BCB/SGS respondeu HTTP 503 com código bcb_unavailable; a interface informa indisponibilidade e direciona para Integrações.

## 6. Segurança e limites permanentes

- Dados sintéticos; nenhuma consulta a bases privadas Serasa Experian.
- Sem envio de WhatsApp, e-mail ou SMS; sem pagamento, contratação, negativação ou alteração cadastral.
- Chaves e tokens apenas em variáveis protegidas do servidor.
- Preferências e planos demonstrativos ficam no navegador; tenant isolation, SSO, RBAC e auditoria multiempresa ainda não estão prontos para produção.
- E2E interativo em navegador e homologação física da voz em iOS/Android não foram executados na release anterior.
- Uma chamada real ao modelo com chave de produção não deve ser inferida de teste mock ou do modo demo determinístico.

## 7. Evidências de entrega conhecidas antes desta branch

- PR #9: melhorias Financeiro/Risco, contingência BCB e voz; mesclado.
- PR #10: cockpit executivo personalizável; mesclado.
- Produção: https://experian-strategy-ai.vercel.app/
- GitHub: https://github.com/Ma-czcorreia-IAPMPObuilder/Experian-Strategy-AI
- Branch principal antes desta release: main, commit 7b1dfe38b90af6742c8e99670fdc6692875ce315.
- Deployment de produção mais recente conhecido: dpl_Gkc9rKHwWS1FxBHt3a1JQARXqzqx, READY, com alias oficial.
- Suíte automatizada anterior: 52 testes aprovados; Python py_compile e Node check aprovados.
- Smoke tests HTTP anteriores: home 200, JS/CSS 200, health 200, collections 200 e agent demo 200.
- E2E visual e homologação física de voz permanecem pendentes.
- Scorecard independente anterior: 92/100, autoavaliação indicativa, não oficial e sem garantia de nota.

## 8. Direção consolidada

Apresentar o produto como **copiloto financeiro e de cobrança para PMEs**, não como mais um painel nem como produto oficial já homologado da Serasa Experian. A narrativa é: entender a dor → interpretar intenção → escolher ferramentas → calcular cenários → recomendar plano explicável → aguardar aprovação humana → medir resultado conciliado.

Prioridades de evolução: relatórios coerentes com os dados de domínio; qualidade de dados e deduplicação; conectores homologados; autenticação/tenant/auditoria; E2E e piloto controlado com baseline. A produção só deve receber novas alterações após Preview, evidências e aprovação explícita do Product Owner.


## 9. Estado final da branch de Relatórios/Configurações (16/12/2026)
- PR #11 permanece aberto em draft no branch feat/reporting-settings-data-hub-20261215; commit d4be18f3ff7f985b31140ca1f7ff2cb2335e541a.
- Preview Vercel READY: dpl_6wQjcDjFLYB8yDYgiHFLiMRb9kAM.
- CI #49692470487: 58/58 testes; py_compile; Node check do dashboard e script inline; gerador de pacote e upload de artifact passaram.
- Relatórios inclui o sinal por cliente por meio da mesma função riskSignal() da aba Análises de Riscos.
- Artifact versionado do CI: ID 16951466129, digest sha256:c399b5f135d4f1fa9883baf4b675ba937d648c48014e59de05eb74b27e8b12dc.
- Runtime logs não encontrados nos 30 minutos consultados e nenhum grupo de erro na última hora.
- Browser E2E, smoke HTTP direto do Preview e homologação física de voz continuam pendentes; não foram presumidos a partir do status READY.
- Produção anterior continua no main commit 7b1dfe38b90af6742c8e99670fdc6692875ce315; não houve merge nem promoção.
