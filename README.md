# Experian Strategy AI — atualização técnica do agente X

Aplicação demonstrativa em português brasileiro, com frontend web, funções Python serverless para Vercel, Tool Calling, dados sintéticos, integrações públicas e fallback demonstrativo explícito.

## Execução local

```bash
cd .
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\Activate.ps1
cp .env.example .env
# Configure OPENAI_API_KEY e OPENAI_MODEL no ambiente local, nunca no frontend.
python server.py
```

Abra `http://127.0.0.1:8000`. Sem chave, o endpoint `/api/agent` informa `deterministic-demo`. O endpoint `/api/agent/demo` força o fallback local, mesmo quando a chave está configurada.

## OpenAI Tool Calling

O backend usa Responses API com ferramentas allowlisted. `OPENAI_MODEL` é lido do ambiente; o valor padrão do pacote é `gpt-6-luna` para refletir a configuração solicitada. No Vercel, a variável existente prevalece. O código não pode habilitar um modelo que não esteja autorizado na conta/projeto OpenAI.

- `OPENAI_API_KEY`: variável privada no Vercel (Preview primeiro; Production somente após aprovação).
- `OPENAI_MODEL`: nome/alias de modelo habilitado no projeto.
- `OPENAI_BASE_URL`: opcional, somente para endpoint compatível com Responses API.
- `OPENAI_429_RETRIES`: tentativas adicionais para rate limit transitório (padrão 2; máximo 4).
- `OPENAI_REASONING_EFFORT`: `none`, `low`, `medium`, `high`, `xhigh` ou `max` (padrão `low`).
- `OPENAI_MAX_OUTPUT_TOKENS`: teto de saída (padrão 2048; máximo 8192).

429 transitório respeita `Retry-After` ou backoff limitado. Erros de quota/billing/spend limit não são repetidos: recebem códigos específicos como `openai_credit_balance_exhausted` ou `openai_project_spend_limit_exceeded`. Rate limit persistente recebe `openai_rate_limit_exceeded`; se o `Retry-After` exceder a janela síncrona segura, recebe `openai_rate_limit_wait_required`. A interface oferece fallback explícito; não mascara erro como resposta de IA.

## Endpoints

- `POST /api/collections`: calcula estratégia de cobrança, criticidade, perfil sintético, canal elegível, régua e custo ilustrativo; não envia contatos.

- `GET /api/health`: status do runtime, modelo configurado e presença de chave (não revela segredo).
- `POST /api/agent`: conversa com OpenAI quando configurado; caso contrário usa demonstração determinística.
- `POST /api/agent/demo`: força demonstração determinística local.
- `GET /api/selic`: consulta pública BCB/SGS 432; contexto macroeconômico, não score ou previsão.
- `GET /api/brasilapi`: teste público de conectividade BrasilAPI/CNPJ; exibe status, latência e amostra mínima de campos públicos, sem persistir dados.

## Segurança e limites

As ferramentas `rank_receivables`, `simulate_cash_impact`, `draft_collection_action` e `create_followup_plan` usam dados sintéticos. Rascunhos e tarefas são locais. Nenhuma mensagem é enviada, pagamento é executado, cadastro é alterado ou decisão de crédito é tomada. HITL permanece obrigatório antes de qualquer ação externa futura.

## Voz do agente

A grafia visual permanece `X`; na fala, o nome do agente é pronunciado `Équis`, sem alterar usos da letra X em outros contextos. Antes da síntese, valores em reais são convertidos para palavras (por exemplo, `R$ 64.300` vira “sessenta e quatro mil e trezentos reais”) e `+5 p.p.` vira “mais cinco pontos percentuais”; centavos também são preservados. A fala usa blocos serializados com pausas menores, velocidade padrão 1,04 e pitch 0,78 no perfil mais grave. O painel permite preferir timbre mais grave/masculino ou unissex, escolher uma voz pt-BR instalada e alternar para perfil neutro. A preferência masculina/neutra é heurística: Web Speech não fornece metadado de gênero padronizado e o timbre final depende do navegador, do sistema operacional e das vozes instaladas. Testes automatizados verificam a normalização textual, não substituem a validação auditiva em dispositivos reais.

## Testes

```bash
python -m unittest discover -s tests -v
python -m py_compile server.py api/*.py
```

Os testes de Tool Calling usam mock; eles não comprovam conectividade real com OpenAI. Para validação real, execute o teste na página Integrações de um Preview com variáveis protegidas configuradas e confira `mode=openai-responses-tool-calling`.

## Deploy Vercel

Root Directory: `.` (raiz do repositório; o caminho `simulador_local` não existe na branch `main` atual). Não há `package.json`: o deploy é Python serverless + HTML/CSS/JS estático.. Configure as variáveis em Settings → Environment Variables para Preview primeiro. Faça deploy Preview, valide endpoints e logs e só promova para Production após aprovação humana. Nunca versione `.env` ou chaves.


## Identidade vetorial, insights e métricas PM
- Símbolo vetorial interpretativo baseado no ícone quadrado anexado: assets/branding/Serasa_Experian_Logo_Horizontal.svg; no cabeçalho, o nome Serasa Experian é renderizado como texto separado para preservar proporção.
- Avatar X 2D principal no chat/menus; modelo 3D na experiência de voz.
- Aba Insights IA com três recomendações editáveis, aprovação no plano, rejeição e contraproposta.
- Menu Guardrails HITL com políticas obrigatórias, regras complementares administráveis, matriz de papéis, fila de revisão, resoluções com/sem ação humana e exportação JSON local.
- Materiais adicionais em docs/gtm, docs/product e docs/support.


## Estratégia de cobrança

O simulador recomenda canal, cadência e custo por título. Score de pagamento, rating e comportamento são sintéticos; não equivalem ao Serasa Score ou Rating Experian e não consultam bases privadas Serasa Experian. Não há endereço de e-mail/telefone real disponível; a interface mostra somente canal recomendado e rascunho. Nenhuma mensagem é enviada.

## Central de Ajuda e atendimento humano (HITL)
- A navegação lateral inclui Ajuda e Atendimento com FAQ pesquisável, dez respostas e filtros por assunto.
- Após a resposta do X, o usuário pode informar se resolveu; em caso negativo, a dúvida é levada ao formulário de suporte humano.
- O formulário exige e-mail, descrição e consentimento explícito; guarda protocolo e histórico apenas no navegador.
- `POST /api/handoff` usa webhook HTTPS e bearer token configurados apenas no servidor. Sem confirmação HTTP 2xx, o pedido permanece marcado como “salvo localmente — ainda não enviado”.
- Configure `HUMAN_SUPPORT_WEBHOOK_URL` e `HUMAN_SUPPORT_WEBHOOK_TOKEN` em Vercel Preview e Production somente após aprovar o destino oficial. Nunca grave tokens no Git.
- Avatar 2D principal da interface: `assets/avatar_x/Avatar_X_2D_Principal.png`. O avatar 3D e os estados específicos da animação são preservados.


## Gestão & Performance, Comercial e Operações de IA

A aplicação inclui a aba **Gestão & Performance**, com visão executiva, OKRs trimestrais propostos, dicionário de KPIs/fórmulas/owners, ciclo POC → MVP → piloto → rollout → sustentação, gates Go Live e experimentos. As novas seções **Comercial & Billing** e **MLOps & LLMOps** descrevem o modelo de venda do X pela Serasa Experian para PMEs, packaging, pricing como hipótese, funil, bilhetagem TQX, assinatura + franquia, billing/faturamento, cancelamento, unit economics, observabilidade, FinOps e governança de modelos/agentes. Consulte [docs/management](docs/management/README.md) e [Plano Comercial, Billing, MLOps e LLMOps](docs/commercial/GO_TO_MARKET_BILLING_MLOPS_LLMOPS.md).

**Limite desta release:** a aba é blueprint comercial/operacional e simulador local de unit economics. O protótipo não registra consumo real por tenant, não possui usage ledger multi-tenant, não emite invoice, não integra gateway/ERP/PSP, não cobra clientes nem cancela contratos. Essas integrações são gates de produto empresarial e dependem de sistemas corporativos homologados e aprovação Financeira/Fiscal/Jurídica/Segurança. Indicadores sem telemetria aparecem como “A medir”; preços e metas são hipóteses, não tabela oficial nem resultados.

## Contexto comercial — produto Serasa Experian para PMEs

O Agente X é proposto como oferta do catálogo PME da Serasa Experian, preferencialmente integrada ao ecossistema Serasa Empresas e complementar a Descomplica/Serasa Recupera. O modelo comercial deverá ser validado com o Product Line Owner para evitar duplicidade ou canibalização. A estratégia proposta é assinatura por CNPJ + franquia de tarefas qualificadas + créditos pré-pagos e excedente somente com opt-in/teto. Nenhum preço do X foi aprovado; preços públicos dos planos atuais Serasa são apenas referência competitiva interna.

## Case para avaliação

Materiais organizados para a banca estão em [docs/case](docs/case/README.md): documento de produto, visão de escala, registro de IA, pitch de 8 slides, roteiro de demonstração, Q&A, respostas às oito questões com evidências, arquitetura, checklist e scorecard indicativo. Mapa do código e dos entregáveis: [docs/management/MAPA_ENTREGAVEIS_E_DOCUMENTACAO.md](docs/management/MAPA_ENTREGAVEIS_E_DOCUMENTACAO.md).

## Release 2026-12-15 — orientação financeira, risco explicável e contingência BCB
- Financeiro ampliado com saúde financeira demonstrativa, projeção de caixa em cenários de 30 dias, recebíveis por cliente, cobertura de obrigações e prioridades.
- Comparador de crédito com prestação Price e taxas fictícias; não inclui CET, IOF ou tarifas.
- Guia educativo para hipóteses de negativa e evidências a organizar; o motivo real deve ser obtido com o credor.
- Análises de Riscos por cliente com índice operacional explicável, mitigação e cenários favorável/adverso.
- Falha BCB/SGS apresenta mensagem amigável e atalho para Integrações.
- Voz do X ajustada (rate 0,94; pitch 0,92), ainda dependente do mecanismo pt-BR do dispositivo.
- Dados sintéticos; sem consulta privada ou decisão automática de crédito.

## Tela Inicial — cockpit executivo personalizável
A página inicial passa a concentrar oito módulos de leitura: saúde do caixa, clientes/recebíveis, risco prioritário, crédito/endividamento, planos de ações, decisões pendentes, integrações e governança. Cada painel oferece orientação e CTA para a página lateral de detalhamento. O usuário pode mostrar/ocultar widgets, reordenar e restaurar o layout padrão. Preferências ficam apenas no navegador (localStorage). Os indicadores usam os dados sintéticos existentes; status de /api/health e /api/selic são consultados sob demanda.


## Release — Relatórios consolidados e Configurações de dados PME

- A página Relatórios consolida indicadores de Financeiro, Cobrança e Recebíveis, Análises de Riscos, Planos e base local de clientes. Inclui detalhamento de envelhecimento, exposição por cliente, cenários, governança, exportação CSV e impressão/PDF.
- Configurações inclui importação CSV local com prévia e confirmação explícita, validação, deduplicação por documento / ID externo+origem / e-mail+nome, revisão de conflitos, exportação e limpeza da base.
- ERP PME Demo simula sincronização idempotente com dados sintéticos. Não conecta a ERP, CRM ou banco de dados real.
- Os dados importados ficam no localStorage do navegador. Não usar dados pessoais reais ou informações financeiras confidenciais nesta demonstração.
- Documentação consolidada: docs/product/CONSOLIDATED_PROJECT_HISTORY.md e docs/product/REPORTS_AND_CLIENT_DATA_CONFIGURATION.md.
- Pacote de entregáveis: gerado pelo script scripts/build_case_deliverables.py e publicado como artifact do GitHub Actions a cada atualização de main, quando o workflow concluir com sucesso.


## Release — carteira sintética unificada e benchmark competitivo (15/12/2026)

### Fonte única de dados
- Dataset canônico: `data/demo_portfolio.json`, versão 2026.12.15.1.
- Contém 24 PMEs fictícias, sem CNPJ/CPF, e-mail, telefone ou endereço; cada registro tem setor, porte, persona, região, contexto, comportamento de pagamento, perfil/rating sintético, preferências/consentimentos de canal e um recebível.
- Totais da amostra: 18 títulos vencidos (R$ 291.900), 6 a vencer (R$ 60.500), total R$ 352.400.
- A base é carregada e validada antes da renderização. Dashboard, Financeiro, Cobrança, Riscos, Insights, Planos e Relatórios derivam suas informações da mesma estrutura. API de agente e estratégia de cobrança lê o mesmo JSON.
- Contexto agregado de caixa é separado dos clientes da carteira: caixa inicial R$ 82.000; obrigações de curto prazo R$ 98.000; saídas operacionais de 30 dias R$ 145.000. São premissas fictícias da PME agregada, não saldos individuais de cada comprador.
- CSV importado em Configurações permanece como cadastro local separado; não altera automaticamente saldos ou perfis da carteira canônica.

### Cenários e guardrails
Amostra inclui distribuidora, varejo, materiais de construção, serviços, atacado, tecnologia, clínica, energia solar, alimentação, automotivo, educação, agronegócio, moda, logística, indústria, pet, construção, gráfica, e-commerce e transporte. Os cenários distinguem atraso recorrente/pontual, contestação, título a vencer, sazonalidade, repasse, glosa, aceite, concentração e baixo tíquete.
Os canais da estratégia são filtrados por autorização e consentimento presentes no dataset. A mensagem é rascunho: não há envio, negativação, pagamento, contratação ou alteração cadastral.

### Heurística operacional
O sinal por cliente é demonstrativo: atraso (até 40 pontos) + exposição (até 20) + concentração (até 30) + sinal adicional de contestação (até 10). Não é Serasa Score, Rating Experian, probabilidade de default, perda esperada ou decisão de crédito. Score/rating da amostra são sintéticos e não consultam bases privadas.

### Benchmark de mercado
Documento completo: `docs/benchmark/BENCHMARK_MERCADO_PME_2026-12.md`. Principais categorias: bureaus (Serasa Experian, SPC Brasil, Equifax BoaVista, Quod), ERPs financeiros (Conta Azul, Omie, Nibo) e cobrança/pagamentos (Asaas). O benchmark identifica o agente de IA do Serasa Recupera, anunciado em 03/12/2026, como comparável direto para recomendação de estratégia de cobrança. Diferenciação proposta do X: camada operacional que conecta contexto, caixa, recebíveis, contestação, risco e planos com HITL; hipótese ainda sem validação prática ou resultados comerciais.

### Estrutura técnica da nova versão
- `data/demo_portfolio.json`: dataset único versionado.
- `api/agent.py` e `api/collections_strategy.py`: consomem o mesmo dataset.
- `index.html` e `assets/home_dashboard.js`: carregam/derivam a experiência da carteira canônica.
- `tests/test_demo_portfolio.py`: integridade, totais, privacidade e coerência entre páginas.
- A aplicação falha explicitamente se o JSON não existir ou não passar na validação; não substitui a fonte por valores fixos.

### Execução e Vercel
A estrutura verificada do repositório tem `index.html`, `api/`, `assets/` e `data/` na raiz. O README registra Root Directory `.`; a pasta `simulador_local` indicada em uma configuração anterior não aparece na branch principal consultada. Não alterar Root Directory sem confirmar a configuração efetiva do projeto Vercel. Manter Preview primeiro e produção apenas após aprovação explícita.

### Pacote de entregáveis
O workflow `.github/workflows/case-deliverables.yml` executa testes, validação de sintaxe e geração de pacote em todo push (qualquer branch), PR para main e acionamento manual. O ZIP agora inclui apresentação, documentos, benchmark, dataset e código-fonte seguro; não inclui arquivos de segredo, .env real ou credenciais.


## Guardrails HITL

A área **Guardrails HITL** substitui a antiga tela de Métricas PM. Ela reúne a linha de base obrigatória de segurança, regras complementares configuráveis, responsáveis principal/substituto, fila de casos, registro de decisão humana e acompanhamento de encerramento com ou sem intervenção humana. Guardrails obrigatórios não podem ser desativados; casos que exigem revisão humana não podem ser encerrados como resolvidos sem ação humana.

O console desta versão é demonstrativo: regras, matriz, casos e eventos são salvos no armazenamento local do navegador e podem ser exportados em JSON. Isso não equivale a RBAC, segregação de funções, trilha imutável, SSO ou workflow corporativo. Nenhuma comunicação, cobrança, pagamento, contratação ou decisão de crédito é executada. Consulte docs/product/GUARDRAILS_HITL_GOVERNANCA.md.



## Release comercial e operacional — Serasa PME (18/12/2026)

A release foi integrada ao main e publicada em produção. O Agente X passa a apresentar, no produto, o blueprint de comercialização B2B2SMB pela Serasa Experian para PMEs, junto com plano de vendas, packaging, billing, Revenue Operations, MLOps/LLMOps, FinOps, observabilidade de consumo/custos/qualidade e KPIs de retenção/expansão.

**Produção:** https://experian-strategy-ai.vercel.app/  
**Main commit:** 04426781a0e40f27a632b4c7a08483899f8864f7  
**PR #15:** https://github.com/Ma-czcorreia-IAPMPObuilder/Experian-Strategy-AI/pull/15 (merged)  
**Vercel deployment:** dpl_AkgpddvqM2ueFBPNpSy1tHT8xdgZ · READY.

**Importante:** o modelo de preço/franquia do X é hipótese e não está aprovado. A seção Comercial & Billing contém blueprint e simulador local; não implementa faturamento, metering multi-tenant, usage ledger, invoice, PSP/ERP, emissão fiscal, cobrança ou cancelamento real. Nenhuma PME é faturada. A ativação financeira exige homologação e aprovação de Product Line/Pricing, Finanças, Fiscal/Jurídico, Billing Ops, Security/Privacy e Tecnologia. Ações externas permanecem sujeitas a HITL.

Ver:
- [Plano Comercial, Billing, MLOps e LLMOps](docs/commercial/GO_TO_MARKET_BILLING_MLOPS_LLMOPS.md)
- [Sistema de Gestão & Performance](docs/management/GESTAO_E_PERFORMANCE_PM_IA_TECH.md)
- [Mapa de Entregáveis e Documentação](docs/management/MAPA_ENTREGAVEIS_E_DOCUMENTACAO.md)
- [Checklist de entrega e gates pendentes](docs/case/09_checklist_de_entrega.md)

Evidência técnica da HEAD promovida (antes do squash): GitHub Actions #175/#174, 88 testes Python aprovados, py_compile, JavaScript checks, pacote gerado e upload. Browser E2E e POST conversacional real seguem como gates específicos; status READY confirma deployment, não validação E2E.
