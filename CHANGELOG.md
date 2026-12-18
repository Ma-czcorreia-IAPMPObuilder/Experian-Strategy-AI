## 2026-12-18 — comercialização Serasa PME, billing, Revenue Ops, MLOps e LLMOps
- Explicitado o modelo B2B2SMB: Serasa Experian comercializa/contrata/fatura; PME é o cliente e usuário por CNPJ/tenant.
- Nova aba Gestão & Performance: Comercial & Billing e MLOps & LLMOps, com ICP, canal, packaging, assinatura + franquia TQX, créditos pré-pagos, overage opt-in, funil, faturamento, cancelamento e expansion.
- Adicionado simulador local de unit economics (MRR, ARR run-rate, COGS, gross margin, contribution e CAC payback), sem persistência ou envio.
- Ampliado o dicionário de KPIs com MRR, gross margin, attach rate, billing accuracy, revenue leakage, metering reconciliation gap, CAC payback, logo churn, NRR e cost per successful TQX.
- Documentado plano de billing: catálogo/entitlements, metering server-side, ledger append-only/idempotente, rating, invoice preview, ERP/fiscal/PSP, conciliação, dunning, disputa, refund e cancelamento.
- Documentados MLOps/LLMOps: registries, eval sets, traces, OpenTelemetry GenAI, budgets, roteamento, fallback, canary/rollback, drift, qualidade e alertas FinOps.
- Reforçados gates: não faturar clientes a partir do protótipo; billing real depende de integração corporativa homologada e aprovação Financeira, Pricing, Fiscal/Jurídico, Security/Privacy e Tecnologia.
- Referências atualizadas de Serasa Empresas/planos, Asaas, AWS SaaS Lens, OpenTelemetry, MLflow e Receita Federal; valores de planos existentes não são apresentados como preço do X.

## 2026-12-16 — Guardrails HITL e simplificação da página de Riscos
- Removido o cabeçalho genérico redundante da página Análises de Riscos; permanece o painel específico “Risco por cliente: sinais, impacto e mitigação” com o avatar X.
- Substituída a navegação Métricas PM por Guardrails HITL.
- Adicionado catálogo com seis guardrails obrigatórios e protegidos para LGPD/consentimento, comunicação externa, pagamentos/contratação, crédito/medidas restritivas, contestações e rastreabilidade.
- Adicionado gerenciamento de regras complementares com modos bloquear, exigir ação humana e monitorar; edição e ativação/pausa de regras não obrigatórias.
- Adicionada matriz de papéis responsáveis e substitutos, fila de casos, registro de decisão humana com justificativa/evidência e classificação de resolução com ou sem intervenção humana.
- Adicionada trilha local de eventos e exportação JSON. Casos iniciais são exemplos sintéticos, identificados como demonstração.
- Testes unitários da máquina de estados HITL e validações Node incluídos. Nenhum efeito externo foi habilitado.

## 2026-12-15 — fala do X: clareza de valores e perfil vocal grave
- Normalização de moeda brasileira e pontos percentuais para leitura por extenso na camada de fala, preservando o texto e os números exibidos na interface.
- Pronúncia do nome isolado do agente como “Équis”, sem substituir a letra X em outros contextos.
- Ritmo mais ágil, pausas menores entre trechos e perfil padrão de pitch mais grave.
- Preferências locais de timbre e seleção manual de vozes pt-BR instaladas; preferência masculina/neutra é aproximada e depende do catálogo do navegador/sistema.
- Testes automatizados da conversão de R$ 64.300, +5 p.p. e R$ 3.215, além de centavos e preservação do X em outros contextos.

# Histórico de evolução — Experian Strategy AI

## 2026-12-15 — confiabilidade do agente, experiência X, integrações e HITL
- Migração do caminho do agente para Responses API com Function Calling no pacote de referência.
- Retry limitado para 429 transitório, usando `Retry-After` e backoff; quota/billing separado de rate limit.
- Mensagens de erro amigáveis com código rastreável e fallback demonstrativo explícito, usando o mesmo helper no servidor local e no handler Vercel.
- Inclusão de `POST /api/agent/demo` e `GET /api/brasilapi`.
- Health check expõe modelo e configuração sem revelar segredo.
- Voz usa `Équis` apenas na camada de fala, mantendo `X` escrito na interface; voz do navegador configurada com pitch mais lúdico.
- Avatar X atualiza estado no painel de conversa e no painel de voz durante fala; layout reserva área de imagem para evitar sobreposição.
- Menu Integrações apresenta teste de Tool Calling e APIs públicas com retorno de valores/latência.
- Planos de Ações: três casos sintéticos, edição de ações, adição/remoção, duplicação, aprovação, rejeição com motivo e contraproposta, reavaliação e histórico local.
- Mantidos dados sintéticos, guardrails e bloqueio de efeitos externos.

## Limitações registradas
- Disponibilidade de `gpt-6-luna` depende da conta/projeto OpenAI e precisa de teste real com as variáveis protegidas no Vercel.
- `429 insufficient_quota` exige correção de billing/quota fora do código.
- Persistência dos planos permanece local ao navegador; produção requer backend autenticado, tenant, RBAC e auditoria.
- Voz usa Web Speech API, cuja voz e qualidade dependem das vozes instaladas no navegador/OS.


## 2026-12-15 — identidade vetorial, GTM e maturidade de produto
- Logo vetorial interpretativo e avatar X 2D SVG adicionados; assets raster 2D/3D preservados.
- Chat usa avatar vetorial 2D; painel de voz usa modelo 3D, com estados de animação durante fala.
- Aba Insights IA com três recomendações, edição, aprovação para plano, rejeição justificada e contraproposta.
- Menu Métricas PM com North Star, funil, KRs, ROI e guardrails; números sintéticos.
- Materiais GTM, jornada, one-pager, métricas e FAQ de sete cenários adicionados.
- Aprovação é demonstrativa; sem envio externo ou pagamento.

- Ajuste visual final: o ícone Serasa foi redesenhado como símbolo vetorial quadrado, com assinatura tipográfica separada no cabeçalho e no one-pager para evitar distorção do asset de referência.
- Correção de integração Preview: fallback determinístico usa POST /api/agent com demo:true, compatível com o roteamento serverless da Vercel.
- Proteção BCB: observação futura em relação à data de São Paulo é marcada indisponível (bcb_future_date), nunca apresentada como taxa vigente.


## 2026-12-15 — Avatar X 2D principal e Central de Ajuda HITL
- Atualizadas todas as referências 2D do avatar principal no frontend para `Avatar_X_2D_Principal.png`; estados animados e versão 3D de voz preservados.
- Adicionada Central de Ajuda com dez FAQs, busca, filtros e acessibilidade básica com status de pesquisa anunciado.
- Adicionado feedback de resolução após respostas do agente e transição para suporte humano com a pergunta original pré-preenchida.
- Adicionado endpoint `POST /api/handoff` com validação, consentimento, webhook HTTPS, token server-side e Idempotency-Key.
- Protocolo local e status explícito impedem afirmar que o atendimento foi encaminhado sem confirmação do canal.


## 2026-12-15 — estratégia de cobrança, voz mobile e casepack
- Adicionada API determinística `POST /api/collections/strategy` com criticidade, score/rating/perfil simulados, canal elegível, régua, custo ilustrativo e mensagem consultiva.
- Adicionada interface responsiva em Cobrança e Recebíveis para simular e revisar a melhor estratégia por título.
- Voz do X segmentada em blocos curtos e serializados, com preferência por voz pt-BR, opção de parar e parâmetros expressivos.
- Corrigido o vocabulário das métricas para “corte de análise” e instrução de execução para a raiz real do repositório.
- Adicionado pacote organizado do case, pitch em 8 slides, roteiro de demo, Q&A, arquitetura, scale e avaliação independente indicativa.

## 2026-12-15 — orientação financeira, risco por cliente e voz natural
- Financeiro: saúde financeira, cobertura de caixa, projeção conservadora/base/favorável e concentração de clientes.
- Crédito: ofertas fictícias comparadas por prestação Price e custo nominal, sem CET/IOF/tarifas.
- Orientação educativa para possíveis razões de negativa, sem inferir o motivo real da instituição.
- Risco: índice operacional sintético, fórmula visível, mitigação e impactos qualitativos.
- BCB/SGS: fallback amigável e CTA para Integrações.
- Voz: pitch 0,92, rate 0,94 e pausa de 140 ms entre blocos.
- Documentação do case e jornada atualizadas; nenhum dado privado, contratação, envio ou decisão automatizada.

## 2026-12-15 — Tela Inicial executiva e personalizável
- Tela Inicial se torna o ponto de entrada do produto com oito widgets integrando caixa, clientes, risco, crédito, planos, decisões, integrações e governança.
- Painéis mostram contexto, orientação e atalhos para a página lateral correspondente.
- Personalização de visibilidade e ordenação, restauração do padrão e persistência local.
- Status de backend e BCB/SGS atualizado sob demanda; indisponibilidade exposta explicitamente.
- Indicadores calculados a partir dos estados sintéticos já usados nas páginas de domínio; sem ações externas.


## 2026-12-15 — Relatórios consolidados e Central de dados PME (branch de revisão)
- Relatórios passa a reunir saúde financeira, fluxo de caixa em cenários, aging de recebíveis, exposição por cliente, risco operacional, planos de ação, qualidade de dados e integrações.
- Exportação CSV detalhada e impressão / salvar como PDF.
- Configurações passa a aceitar CSV UTF-8 com prévia e confirmação, validação de registros, deduplicação e revisão de conflitos.
- ERP PME Demo usa identificadores externos estáveis para simular sincronização idempotente; não acessa sistemas externos.
- Documentação do histórico, especificação, roteiro de demo, Q&A, pitch e scorecard atualizados. Publicação em produção não realizada nesta branch.


## 2026-12-15 — Portfólio unificado de 24 PMEs e benchmark de mercado (branch de revisão)
- Dataset canônico versionado em `data/demo_portfolio.json`, com 24 PMEs sintéticas, diferentes setores/portes/personas/contextos, comportamento e perfis fictícios, consentimento de canal e recebíveis.
- Totais reconciliados: 18 títulos vencidos / R$ 291.900; 6 a vencer / R$ 60.500; total R$ 352.400.
- APIs de agente e estratégia de cobrança passaram a ler o mesmo dataset; estratégias de cobrança avaliam consentimento e distinguem contestação/vencimento futuro.
- Dashboard, Financeiro, Cobrança, Riscos, Insights, Planos, Relatórios e Configurações foram alinhados à fonte canônica; importações CSV ficam separadas da carteira até conciliação.
- Relatórios exportam os 24 clientes, contextos, valores, status, scores sintéticos e planos; métricas de adoção/ROI não instrumentadas são apresentadas como não medidas.
- Benchmark documenta Serasa Experian/Serasa Recupera, SPC Brasil, Equifax BoaVista, Quod, Conta Azul, Omie, Nibo e Asaas, separando fontes públicas, sobreposição e hipótese de diferenciação do X.
- Atualizados pitch de oito slides, roteiro de demonstração, Q&A e documentos de produto/escala/IA.
- Gerador de entregáveis passa a incluir código-fonte seguro, dataset e benchmark; artifact é reconstruído em todo push e PR para main. Preview primeiro; sem promoção para produção.
