# Visão de Escala — Segurança, qualidade e operação

## Arquitetura
Web responsiva → BFF/API Gateway → autenticação OIDC/SSO e tenant context → Agent Harness (orquestração, estado, limites, tracing) → Policy Engine → LLM Gateway → ferramentas allowlisted e serviços de domínio. Cálculos financeiros e custos de canal continuam determinísticos. RAG pode ser usado apenas com ACL, fontes aprovadas, atualização, citação e defesa contra prompt injection. A2A só quando agentes independentes e contratos estáveis justificarem o custo operacional.

## LGPD e segurança
Minimização; segregação por tenant; finalidade e base legal documentadas; retenção e descarte; criptografia em trânsito/repouso; RBAC; trilha de auditoria; consentimento e opt-out para canais; gestão de segredos no Vercel; sanitização de logs; resposta a incidentes. Não usar dado de crédito real no protótipo. Score, rating e comportamento são simulados e não reproduzem produto oficial.

## HITL e autonomia
L0 consulta; L1 análise/simulação; L2 prepara mensagem/tarefa e aguarda aprovação humana; L3 eventual execução externa apenas após homologação, autenticação contextual, alçadas, limites, idempotência, janela de cancelamento e auditoria. Nesta versão, L3 está bloqueado: nenhuma comunicação ou cobrança externa é enviada.

## Qualidade e avaliação
Dataset sintético versionado; testes de regra e contrato; avaliação de grounding, relevância, factualidade, tom consultivo, viés e consistência; red-team contra prompt injection e exfiltração; regressão por modelo; aprovação do domínio e jurídico. Métricas: custo por sessão/ferramenta, latência p50/p95, fallback, erro de ferramenta, intervenção, edição/rejeição, resolução e resultado conciliado.

## Custos e escala
Budget guardrail por tenant e por sessão; modelos menores para classificação/roteamento; cache de consultas públicas; timeout, retry com backoff e circuit breaker; batch para avaliações; limites de tokens. O custo de canal da demo é hipótese ilustrativa, substituída por contratos e telemetria do fornecedor antes de produção.

## Riscos e mitigação
Alucinação → tools determinísticas, limites e fontes; recomendação enviesada → revisão humana, análise por segmento e explicabilidade; contato indevido → opt-in, quiet hours, supressão e HITL; vazamento → minimização, isolamento e logs redigidos; custos imprevisíveis → budgets e quotas; baixa adoção → UX mobile, suporte, treinamento e feedback in-product.

## Domínio financeiro e risco explicável nesta release
Os cálculos de fluxo, prestação e índice operacional são determinísticos no frontend, com premissas visíveis e dados sintéticos. O LLM não calcula juros, score, probabilidade de default ou risco. Evolução real deve mover regras para serviço testado no backend, usar conectores autorizados, versionar premissas e auditar alterações.
Crédito real requer CET/tarifas completas, política da instituição, explicação formal de negativa e revisão especializada. Risco exige validação estatística, calibração, drift, viés, explicabilidade, contestação e governança.

## Dashboard executivo e preferências
Os widgets usam cálculos determinísticos e estados existentes: carteira sintética, premissas de caixa, sinais de risco, planos e recomendações. A consulta de status do backend e BCB/SGS ocorre sob demanda; indisponibilidade é mostrada sem mascarar erro. Visibilidade/ordem ficam em localStorage no dispositivo, sem nova API. Para uso multiempresa real, perfil autenticado e preferências sincronizadas exigiriam autenticação, segregação por tenant, RBAC e retenção definida.


## Atualização — ingestão e qualidade de dados PME
A branch de revisão adiciona importação CSV local, prévia, confirmação e deduplicação por documento, ID externo combinado à origem e e-mail + nome. Conflitos de identidade são enviados para revisão. O ERP PME Demo é simulado; persistência local não substitui banco autenticado com tenant isolation, RBAC e auditoria.


## Fonte única e coerência do dataset
A demonstração usa data/demo_portfolio.json como fonte canônica versionada. O frontend carrega e valida o dataset antes de renderizar; api/agent.py e api/collections_strategy.py leem o mesmo arquivo. Dashboard, Financeiro, Cobrança, Riscos, Insights, Planos e Relatórios derivam dessa estrutura. O inicializador verifica quantidade mínima, unicidade de IDs e presença de campos essenciais; falha de carga é exposta sem substituir os dados por cópia hardcoded.

A carteira CSV adicional permanece separada em localStorage até existir mapeamento explícito por chave, autorização e conciliação. Os saldos da carteira não são alterados silenciosamente por importações locais.

## Cenários de diversidade
A amostra tem 24 PMEs fictícias de diferentes portes e setores e diferencia atraso, título a vencer, contestação, sazonalidade, repasse, glosa, entrega/aceite, concentração e baixo tíquete. A estratégia de canal somente considera canais permitidos e consentimentos declarados na amostra; tais flags são regras sintéticas de demonstração, não consentimento de titulares reais.

## Benchmark e estratégia de integração
O benchmark público cobre Serasa Experian (incluindo Serasa Recupera), SPC Brasil, Equifax BoaVista, Quod, Conta Azul, Omie, Nibo e Asaas. A direção de escala é complementar esses sistemas: ingestão autorizada e auditável em modo somente leitura, resolução de identidade, contexto operacional e recomendação explicável com HITL. Não replicar motor de score nem executar cobrança concorrente sem acordo contratual.
