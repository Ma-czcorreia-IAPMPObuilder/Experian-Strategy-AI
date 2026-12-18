# Case — Experian Strategy AI

Este diretório reúne os materiais para avaliação do desafio PM Tech Specialist IA. O produto é um protótipo independente e demonstrativo; não é uma funcionalidade oficial ou homologada da Serasa Experian.

## Entregáveis principais
1. Documento de Produto — dor, persona, sizing, hipótese, impacto, métricas e escopo.
2. Visão de Escala — arquitetura, LGPD, segurança, qualidade, custo e observabilidade.
3. Registro do Uso de IA — ferramentas, decisões humanas, validações e limitações.
4. Pitch em 8 slides — roteiro de apresentação na ordem obrigatória do desafio.
5. Roteiro de demonstração — sequência de dez minutos, incluindo cockpit, relatórios e importação.
6. Perguntas e respostas — preparação de Produto, Engenharia, IA, segurança e dados.
7. Avaliação independente indicativa — scorecard, ressalvas e gaps; não é nota oficial.
8. Arquitetura e guardrails — desenho, autonomia em fases e side effects bloqueados.
9. Checklist de entrega — estado e evidências da release.
10. Respostas à banca e evidências — oito questões do desafio, sizing transparente, arquitetura, aprendizados, riscos e próximos passos.

## Documentação consolidada do produto
- Histórico consolidado dos projetos: docs/product/CONSOLIDATED_PROJECT_HISTORY.md
- Especificação de Relatórios e Configurações: docs/product/REPORTS_AND_CLIENT_DATA_CONFIGURATION.md
- Registro desta release: docs/product/PROJECT_RELEASE_REPORTS_SETTINGS.md
- Finanças e riscos explicáveis: docs/product/FINANCEIRO_E_RISCO_EXPLICAVEIS.md
- Jornada completa do usuário com X: docs/product/JORNADA_COMPLETA_USUARIO_X.md
- Métricas PM: docs/product/METRICAS_PM_NORTH_STAR_KR_ROI.md
- One-page executivo em HTML: docs/product/ONE_PAGE_EXECUTIVO.html
- Sistema de Gestão & Performance: docs/management/GESTAO_E_PERFORMANCE_PM_IA_TECH.md
- Mapa de entregáveis e documentação: docs/management/MAPA_ENTREGAVEIS_E_DOCUMENTACAO.md
- Aba interativa Gestão & Performance: assets/product_performance.js
- Plano Comercial, Monetização, Billing, MLOps e LLMOps: docs/commercial/GO_TO_MARKET_BILLING_MLOPS_LLMOPS.md

## Entrega e anexos
- Pitch fornecido: Experian_Strategy_AI_Pitch_Final_2026.pptx (oito páginas, com speaker notes).
- Vídeo demonstrativo fornecido: experian-strategy-ai-equis.mp4 (31 segundos, 1280×720).
- Os binários anexados são incluídos no pacote ZIP de entrega local; o histórico Git desta branch preserva o código e a documentação, não os binários enviados nesta conversa.

## Dados e integridade
- Carteira, score, rating, perfil, comportamento e custos de cobrança são sintéticos.
- Score/rating sintéticos não equivalem ao Serasa Score nem ao Rating Experian.
- Nenhuma consulta a bases privadas Serasa Experian é feita pelo case.
- X prepara análise, simulação, mensagem e plano; não envia WhatsApp/e-mail/SMS, não faz pagamentos nem altera cadastros.
- Importação CSV e ERP PME Demo são locais e demonstrativos; não são conectores corporativos reais.
- Qualquer ação externa futura exige integração autorizada, base legal, consentimento aplicável e aprovação humana (HITL).
- A Serasa Experian é a vendedora/faturadora proposta; a PME é o cliente. Não há preço do X aprovado nem cobrança ativa nesta demonstração. Billing real exige catálogo, entitlements, metering multi-tenant, ledger, rating, invoice, PSP/ERP e homologação Financeira/Fiscal/Jurídica/Segurança.
- O simulador de unit economics e a aba Comercial & Billing são locais e não transmitem dados nem persistem cenários.

## Como executar
A aplicação e as funções serverless estão na raiz do repositório. Siga o README principal. O diretório raiz de deploy Vercel é o próprio repositório.


## Nova versão — carteira unificada e benchmark
- Dataset canônico de 24 PMEs sintéticas: data/demo_portfolio.json.
- Especificação da fonte única, campos, consentimento e cálculos: docs/product/REPORTS_AND_CLIENT_DATA_CONFIGURATION.md.
- Benchmark de players e posicionamento: docs/benchmark/BENCHMARK_MERCADO_PME_2026-12.md.
- Totais da amostra: R$ 291.900 vencidos, R$ 60.500 a vencer, R$ 352.400 no total.
- CSV local adicional permanece separado e não altera os saldos da carteira.
- Os principais players públicos mapeados incluem Serasa Experian/Serasa Recupera, SPC Brasil, Equifax BoaVista, Quod, Conta Azul, Omie, Nibo e Asaas.
