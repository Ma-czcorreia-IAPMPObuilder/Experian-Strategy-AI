# Mapa de Entregáveis e Documentação — Experian Strategy AI

**Versão de referência:** PR da branch feat/executive-dashboard-product-performance-20261218 · 18/12/2026  
**Repositório:** https://github.com/Ma-czcorreia-IAPMPObuilder/Experian-Strategy-AI  
**Aplicação de produção atual (main):** https://experian-strategy-ai.vercel.app/  
**Vercel:** https://vercel.com/ma-czcorreia-iapmpo-builder/experian-strategy-ai

Este mapa identifica a organização lógica e os principais pontos de entrada do produto. O conteúdo da branch de atualização só estará disponível no link de PR/branch até ser aprovado e incorporado. Os links abaixo apontam para main ou para paths; para revisar esta versão, substituir /main/ por /tree/feat/executive-dashboard-product-performance-20261218/ nas URLs dos diretórios.

## 1. Mapa de navegação do produto

| Área da aplicação | Objetivo | Código principal | Próxima ação/detalhe |
|---|---|---|---|
| Tela Inicial | Cockpit de leitura rápida: KPIs, caixa, aging, carteira, risco, planos e integrações | index.html; assets/home_dashboard.js; assets/home_dashboard.css | Financeiro, Recebíveis, Riscos, Planos e Integrações |
| Converse com X | Conversação por texto/voz e orquestração de tools | index.html; api/agent.py; assets/voice_text.js | Análise, tool results, revisão humana |
| Financeiro | Saúde de caixa, compromissos, cenários e comparador educativo | index.html | Relatórios e Planos |
| Cobrança e Recebíveis | Carteira, envelhecimento, contexto de cliente e estratégia sintética | index.html; api/collections_strategy.py; data/demo_portfolio.json | Cliente, estratégia, canal elegível e rascunho |
| Análises de Riscos | Sinais operacionais explicáveis e mitigação | index.html; função riskSignal() | Análise por cliente e plano |
| Planos de Ações | Editar, revisar, aprovar/rejeitar e acompanhar histórico local | index.html | HITL e Insights |
| Guardrails HITL | Políticas protegidas, matriz de papéis, fila de casos e decisões | index.html; assets/hitl_guardrails.js | Governança e evidência local |
| Integrações | Health, BCB/SGS, BrasilAPI e teste de Tool Calling | index.html; api/health.py; endpoints de integração | Status, contingência e configuração |
| Relatórios | Consolidação, aging, exposição, caixa e exportação | index.html | CSV/impressão |
| Configurações | Importação CSV e preferências locais | index.html | Cadastro adicional, conflito e exportação |
| Gestão & Performance | OKRs, KPIs, North Star, metas, owners, IA, GTM, Go Live e sustentação | assets/product_performance.js; assets/home_dashboard.css; index.html | Visão executiva, OKRs, dicionário, lifecycle, experimentos, Comercial & Billing, MLOps & LLMOps |

## 2. Mapa técnico e de dados

### Frontend e experiência
- index.html: aplicação SPA e rotas/abas.
- assets/home_dashboard.js: composição de indicadores e links do cockpit.
- assets/home_dashboard.css: estilos responsivos da Tela Inicial e Gestão & Performance.
- assets/product_performance.js: módulo novo de gestão, OKRs e dicionário.
- assets/voice_text.js: normalização textual e suporte à pronúncia/fala.
- assets/hitl_guardrails.js: regras e máquina de estados do console HITL.
- assets/avatar_x/: avatares 2D/3D do agente.
- assets/Jornada_Avatar_X_5_Estados.png e Avatar_X_Model_Sheet_5_Estados.png: estados visuais e jornada.

### Backend e integrações
- api/agent.py: endpoint do agente, Responses API/Tool Calling, ferramentas allowlisted e fallback demonstrativo.
- api/collections_strategy.py: estratégia determinística de cobrança, elegibilidade e custos ilustrativos.
- api/health.py: status do backend e modo configurado.
- api/handoff.py: validação e encaminhamento humano via webhook configurado no servidor.
- server.py: runtime local compatível com contratos serverless.
- /api/selic: integração pública BCB/SGS 432 como contexto macroeconômico.
- /api/brasilapi: teste público de conectividade e amostra mínima de campos.

### Fonte de dados
- data/demo_portfolio.json: fonte canônica versionada de 24 PMEs fictícias.
- data/demo_portfolio.json contém 24 recebíveis; 18 vencidos (R$291.900), 6 a vencer (R$60.500), total R$352.400 e dois casos sinalizados com contestação.
- Contexto agregado de caixa (R$82.000), obrigações (R$98.000) e saídas de 30 dias (R$145.000) é separado dos 24 compradores e inteiramente fictício.
- CSV adicional fica no navegador e não é mesclado automaticamente à carteira financeira canônica.

### Testes e automação
- tests/: testes unitários de agente, estratégia, dataset, planos, guardrails, voz, relatórios e contratos.
- scripts/build_case_deliverables.py: geração do pacote versionado e apresentações de referência.
- .github/workflows/case-deliverables.yml: CI, testes, checagens Python/JavaScript e pacote ZIP como artifact.

## 3. Mapa de documentação e entregáveis

### Banca e produto
| Arquivo | Conteúdo / uso |
|---|---|
| docs/case/README.md | Índice do case |
| docs/case/01_documento_produto.md | Dor, persona, sizing, hipótese, impacto, escopo |
| docs/case/02_visao_de_escala.md | Arquitetura, segurança, LGPD, qualidade e operação |
| docs/case/03_registro_de_uso_ia.md | Registro de uso de IA e decisões humanas |
| docs/case/04_pitch_8_slides.md | Roteiro do pitch em oito partes |
| docs/case/05_roteiro_demo_10_min.md | Sequência de demonstração |
| docs/case/06_perguntas_da_banca.md | Perguntas e respostas |
| docs/case/07_avaliacao_independente.md | Scorecard indicativo e riscos |
| docs/case/08_arquitetura_e_guardrails.md | Diagrama e limites de autonomia |
| docs/case/09_checklist_de_entrega.md | Checklist de release |
| docs/case/10_respostas_banca_e_evidencias.md | Respostas estruturadas às oito perguntas e evidências |
| docs/management/GESTAO_E_PERFORMANCE_PM_IA_TECH.md | Framework integrado de gestão e performance |
| docs/management/MAPA_ENTREGAVEIS_E_DOCUMENTACAO.md | Este mapa de entregáveis |

### Produto e governança
- docs/product/CONSOLIDATED_PROJECT_HISTORY.md — consolidação dos dois projetos e evolução do X.
- docs/product/FINANCEIRO_E_RISCO_EXPLICAVEIS.md — caixa, cenários, Price e heurística operacional.
- docs/product/GUARDRAILS_HITL_GOVERNANCA.md — baseline de controles e governança.
- docs/product/JORNADA_COMPLETA_USUARIO_X.md — jornada, estados do agente e pontos de handoff.
- docs/product/METRICAS_PM_NORTH_STAR_KR_ROI.md — North Star, KRs, ROI e eventos.
- docs/product/REPORTS_AND_CLIENT_DATA_CONFIGURATION.md — fonte única, relatórios e CSV.
- docs/product/PROJECT_RELEASE_REPORTS_SETTINGS.md — histórico e validação de release.
- docs/product/ONE_PAGE_EXECUTIVO.html — síntese executiva.

### Comercial, Billing e Operações de IA
- docs/commercial/GO_TO_MARKET_BILLING_MLOPS_LLMOPS.md — estratégia de venda pela Serasa Experian, ICP, canais, packaging, pricing, TQX, billing, faturamento, cancelamento, unit economics, RevOps, metering, observabilidade, FinOps, MLOps e LLMOps.
- A aba Gestão & Performance possui as seções Comercial & Billing e MLOps & LLMOps, incluindo simulador local de unit economics sem envio ou persistência.
- A aplicação não cobra clientes nem mantém ledger multi-tenant; faturamento real depende de integração corporativa homologada e gates Financeiro/Fiscal/Jurídico/Segurança.

### Mercado e GTM
- docs/benchmark/BENCHMARK_MERCADO_PME_2026-12.md — bureaus, ERPs, cobrança e posicionamento.
- docs/gtm/GO_TO_MARKET_EXPERIAN_STRATEGY_AI.md — estratégia de GTM.
- A atualização contextualiza Serasa Recupera (anúncio 03/12/2026) e app Serasa Empresas/Descomplica (anúncio 15/12/2026) como capacidades adjacentes internas e hipóteses de complementaridade a validar.

### Suporte
- docs/support/: FAQ, critérios de handoff, suporte e materiais operacionais existentes.

## 4. Materiais de banca anexados nesta entrega

Os seguintes arquivos foram fornecidos nesta conversa e foram inspecionados:
- Experian_Strategy_AI_Pitch_Final_2026.pptx — apresentação anexada, oito páginas/slides, com speaker notes e capturas de telas.
- experian-strategy-ai-equis.mp4 — vídeo demonstrativo anexado, 31,0 segundos, 1280×720, H.264/AAC.

Os binários enviados estão incorporados ao pacote ZIP desta entrega local. Eles não são adicionados ao histórico Git nesta atualização; o repositório conserva documentação, aplicação, scripts e índice. O pitch é preservado como anexo de referência; as ressalvas e a reconciliação dos números de mercado estão descritas em 10_respostas_banca_e_evidencias.md.

## 5. Critérios de fonte de verdade

- Indicadores da amostra: data/demo_portfolio.json.
- Fórmulas operacionais: código determinístico e documentação de produto.
- OKRs/KPIs/targets: docs/management/GESTAO_E_PERFORMANCE_PM_IA_TECH.md, docs/commercial/GO_TO_MARKET_BILLING_MLOPS_LLMOPS.md e aba Gestão & Performance; targets e pricing propostos não são resultados nem tabela comercial aprovada.
- Adoção, NPS, churn, receita e ROI reais: ainda dependem de instrumentação, pilotos e fontes corporativas autorizadas.
- Estado de produção: Vercel deployment e monitoramento; status READY não equivale a teste E2E.
- Evidência de execução real do agente: POST autorizado com resposta e modo openai-responses-tool-calling; CI com mocks não prova isso.

## 6. Ambientes e política de release — estado em 18/12/2026

- Branch de implementação: feat/executive-dashboard-product-performance-20261218.
- Pull Request #15: MERGED em 18/12/2026 por squash.
- Main commit de produção: 04426781a0e40f27a632b4c7a08483899f8864f7.
- Vercel Root Directory: . (raiz do repositório); a pasta simulador_local não existe na estrutura efetiva.
- Preview validado: https://experian-strategy-dj7ut7ne3-ma-czcorreia-iapmpo-builder.vercel.app (HEAD da branch antes do merge).
- Produção: https://experian-strategy-ai.vercel.app/
- Deployment de produção: dpl_AkgpddvqM2ueFBPNpSy1tHT8xdgZ · READY · target production · alias oficial confirmado.
- GitHub Actions #175/#174 para HEAD 1fa509c: SUCCESS; 88 testes Python, py_compile, JS checks, build e upload do pacote.
- A release de produto/interface e os blueprints comerciais foram promovidos. Billing real, pagamentos, dunning, cancelamento integrado e ações externas continuam desativados e exigem gates corporativos e nova aprovação.
- Para releases futuras, manter Preview → testes → revisão do Product Owner → promoção explícita para produção.
- Validações ainda pendentes: E2E browser/interação, POST conversacional real com LLM autorizado, integração multi-tenant, ledger e billing homologados. READY não equivale a homologação dessas capacidades.
