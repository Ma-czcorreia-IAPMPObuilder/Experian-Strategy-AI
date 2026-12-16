# Status de validação — branch feat/x-agent-reliability-hitl-ui-2026-12

## Implementado no pacote de trabalho
- Backend Responses API + Function Calling e retry limitado HTTP 429.
- Diagnóstico específico quota/billing e rate limit.
- Fallback demo explícito, mensagens amigáveis e encaminhamento HITL.
- API de health e endpoint diagnóstico BrasilAPI.
- Interface de teste de APIs públicas e Tool Calling.
- Voz de navegador com pronúncia de `X` como “Équis”; interface preserva `X`.
- Animação do avatar do painel de voz durante síntese de fala.
- Central editável de Planos de Ações com múltiplos casos e contraproposta HITL.
- Documentação e histórico detalhados.

## Ainda não comprovado
- Chamada OpenAI real: sem credencial protegida do projeto Vercel neste ambiente.
- Modelo `gpt-6-luna`: a documentação oficial confirma suporte a Responses API e Function Calling; acesso efetivo da chave/projeto, quota e faturamento não foram validados por chamada real.
- Preview remoto e inspeção de logs: ferramenta de Vercel não foi disponibilizada pelo conector nesta sessão.
- E2E em navegador real não foi executado.


## Release 15/12/2026 — identidade vetorial, jornada e métricas PM
- Branch: feat/x-vector-brand-gtm-product-metrics-2026-12-15
- Frontend: logo SVG; avatar 2D vetorial em chat/menus; avatar 3D na voz; animação por estado.
- Converse com X: Insights IA com 3 recomendações editáveis, aprovação no plano, rejeição e contraproposta.
- Menu lateral: Métricas PM com North Star, funil, KRs, ROI ilustrativo e guardrails.
- Materiais: GTM, jornada end-to-end, one-pager executivo, métricas e FAQ de sete cenários.
- Dashboards e ROI são sintéticos. Preview e E2E pendentes.

- Smoke remoto (Preview e46bd47): /api/health 200; BrasilAPI 200; /api/agent com demo:true 200 e 4 ferramentas locais; /api/agent sem flag 200 em deterministic-demo porque OPENAI_API_KEY não está configurada no Preview.
- BCB SGS 432 retornou observação 27/01/2027, futura em relação à data da sessão; o guardrail agora responde 503 com code=bcb_future_date para não apresentar valor incorreto.
- A rota /api/agent/demo retornava 404 porque Vercel mapeia api/agent.py para /api/agent; frontend e handler foram corrigidos para demo:true no endpoint existente.


## Validação final — 15/12/2026
- Branch: `feat/x-vector-brand-gtm-product-metrics-2026-12-15`; PR #3 (rascunho) aberto para revisão.
- Commit avaliado: `c3fb8f25ad5621671ad9d482e22fc3c0c2a8a6ab`.
- Preview Vercel READY: https://experian-strategy-qe3uiw9bh-ma-czcorreia-iapmpo-builder.vercel.app
- Build Vercel concluído; aviso de submódulo Git não acessível; build terminou READY.
- Testes unitários: 27/27 passaram no sandbox Vercel.
- `py_compile server.py api/*.py tests/*.py`: passou.
- `node --check` do script inline de index.html: passou.
- Smoke Preview: página `/` HTTP 200; `/api/health` HTTP 200; BrasilAPI HTTP 200; `POST /api/agent` com `demo:true` HTTP 200 e 4 ferramentas determinísticas.
- Health Preview: model=`gpt-6-luna`; `openai_configured=false`; mode=`deterministic-demo`. Portanto, chamada real OpenAI/Tool Calling LLM não foi realizada.
- BCB SGS 432: serviço respondeu com data futura `27/01/2027`; endpoint agora recusa a observação com HTTP 503 / `bcb_future_date`, sem apresentá-la como vigente.
- Browser E2E não executado: Chromium/Playwright/Puppeteer não instalados no sandbox; revisão visual no navegador permanece pendente.
- Produção não foi alterada; PR #11 está aberto e pronto para revisão.


## Release — Central de Ajuda e Avatar X 2D (15/12/2026)
- O avatar 2D principal foi atualizado nas referências da aplicação para o asset `assets/avatar_x/Avatar_X_2D_Principal.png`; os estados de animação e o avatar 3D de voz permanecem.
- Central de Ajuda: dez FAQs, pesquisa, filtros, feedback de resolução e formulário HITL.
- Endpoint: `POST /api/handoff`, com consentimento explícito, validação, HTTPS, segredo server-side e idempotência.
- A integração humana depende de `HUMAN_SUPPORT_WEBHOOK_URL` e `HUMAN_SUPPORT_WEBHOOK_TOKEN` no Vercel. Sem essas variáveis, nenhum pedido é encaminhado; a interface informa que o protocolo está somente local.
- Testes específicos adicionados; validação de build e Preview será registrada no pipeline desta release.


## Release em revisão — cobrança, voz mobile e casepack
- Branch: `feat/collections-voice-quality-casepack-2026-12-15`.
- Score/rating/perfil/comportamento e custos de cobrança são sintéticos; não consultam bases privadas Serasa Experian nem equivalem a produtos oficiais.
- O endpoint prepara recomendações. Nenhuma comunicação, pagamento ou alteração cadastral externa é executada.
- Testes, compilação e Preview serão registrados após execução; produção permanece bloqueada até aprovação explícita do Product Owner.


## Evidências técnicas da release (15/12/2026)
- Suíte automatizada: 40 testes, todos passaram.
- Python: `python -m py_compile server.py api/*.py tests/*.py` passou.
- JavaScript: `node --check /tmp/index-inline.js` passou.
- Import do handler serverless `api.collections` passou após ajuste de pacote Python.
- Smoke local: `GET /api/health` e `POST /api/collections` passaram; ID inválido retorna HTTP 400.
- O primeiro Preview revelou `ModuleNotFoundError` por import relativo entre funções; corrigido com pacote `api` explícito e import absoluto.
- O frontend, servidor local e função serverless foram alinhados para `POST /api/collections`.
- Voz em aparelhos iOS/Android físicos: não testada; engine nativo e timbre dependem do sistema.
- Produção não foi modificada; aguardando aprovação de PR.


## Smoke tests remotos do Preview final
- Preview (commit de aplicação antes desta atualização documental): `https://experian-strategy-ld3ib50wj-ma-czcorreia-iapmpo-builder.vercel.app`.
- Página inicial: HTTP 200; HTML contém menu Cobrança e Recebíveis, Ajuda, chunks de fala e chamada para `POST /api/collections`.
- `GET /api/health`: HTTP 200, Responses Tool Calling configurado; sem segredo exposto.
- `POST /api/collections` R-001: HTTP 200, criticidade Crítica, canal WhatsApp Business (com opt-in), custo estimado R$ 6,24; `sent=false`, HITL obrigatório.
- `POST /api/collections` R-003: HTTP 200, contestação priorizada para resolução e conciliação.
- ID inválido: HTTP 400 `receivable_not_found`.
- `GET /api/handoff`: HTTP 405, método não permitido conforme contrato POST-only.
- Avatar PNG: HTTP 200.
- Nenhuma comunicação externa foi enviada; nenhum dado proprietário foi consultado.

## Release candidata — orientação financeira e risco explicável (15/12/2026)
- Branch: feat/finance-risk-advisory-bcb-voice-2026-12-15.
- Financeiro: cenários de caixa em 30 dias, liquidez, atraso, concentração, comparação de crédito fictício e plano educativo para hipóteses de negativa.
- Risco: índice operacional sintético com fórmula, mitigação por caso e cenários qualitativos.
- BCB/SGS: falha oferece mensagem amigável e navegação para Integrações.
- Voz: rate 0,94 e pitch 0,92.
- Raiz correta de deploy: . ; simulador_local não existe.
- Testes desta release ainda precisam ser executados sobre o commit e Preview. Testes anteriores não validam esta alteração.
- Validação iOS/Android físicos pendente; timbre depende do sistema/navegador.
- Produção permanece sem alteração até aprovação explícita do Product Owner.

## Verificação do Preview — 15/12/2026
- PR: #9 (aberto para revisão; não mesclado).
- Commit inspecionado: 0035711d67abbd67f24bf0d2dd94f9d7de00732a.
- Preview Vercel: https://experian-strategy-nx800ck64-ma-czcorreia-iapmpo-builder.vercel.app
- Deployment: dpl_8xuqGutpKBmEowMfjYmbgjuBJCn8 — READY.
- Build: concluído em 5s; aviso não bloqueante de submódulo Git não encontrado.
- Logs de runtime: nenhuma linha retornada para o deployment na janela consultada de 30 min.
- Erros de runtime: nenhum grupo retornado na janela consultada de 30 min.
- Verificação estática: 20 assertions de presença de componentes/cópias foram confirmadas por leitura do conteúdo da branch. Isto não equivale à execução dos testes automatizados.
- PENDENTE: executar python -m unittest discover -s tests -v, py_compile e node --check; smoke HTTP dos endpoints e interação real no navegador; teste de voz em aparelhos iOS/Android.
- Produção: permanece no commit c9dff94; nenhum merge ou promoção foi realizado nesta release.


## Validação final do Preview — release financeira e risco (15/12/2026)
- PR #9; branch \`feat/finance-risk-advisory-bcb-voice-2026-12-15\`; commit de código validado: \`e6fc0e7b26de9d7f83103454ac144b47a5c21099\`.
- Preview: https://experian-strategy-7ngu8mrou-ma-czcorreia-iapmpo-builder.vercel.app
- Deployment Vercel: \`dpl_EJj6hn9AqxYe6jU1tpCbnaU1QqWz\` — READY.
- Build Vercel: concluído; aviso não bloqueante de submódulo Git não encontrado.
- Testes automatizados: 46/46 PASSOU — \`python -m unittest discover -s tests -v\`.
- Compilação Python: PASSOU — \`python -m py_compile server.py api/*.py tests/*.py\`.
- Sintaxe JavaScript: PASSOU — extração do script inline + \`node --check\`.
- Smoke HTTP: home 200; /api/health 200; POST /api/collections (R-001) 200; POST /api/agent com demo:true 200.
- /api/health: status ok; modo OpenAI Responses Tool Calling configurado; nenhuma ação externa habilitada.
- /api/collections: estratégia sintética R-001 retornou criticidade crítica e canal sugerido; \`sent=false\`, \`requires_human_approval=true\`.
- /api/agent demo: \`deterministic-demo\`, 4 ferramentas locais, sem efeitos externos.
- BCB/SGS: GET /api/selic respondeu 503 \`bcb_future_date\` porque a série pública retornou 27/01/2027, data futura em relação à sessão de 15/12/2026. O backend bloqueou corretamente a taxa. Fallback UI e CTA para Integrações foram verificados estaticamente; a interação presencial no navegador não foi automatizada.
- Logs de runtime: nenhuma linha de log retornada na janela de 30 min consultada.
- Erros de runtime: nenhum grupo retornado na janela de 30 min consultada.
- Não executado: teste E2E com navegador interativo, teste de fala em aparelho iOS/Android físico e validação do timbre em diferentes sistemas.
- Produção não alterada: main permanece no commit \`c9dff94\`; PR #9 continua aberto e sem merge.

## Release Tela Inicial executiva — validação da candidata
- Tela Inicial passa a ser a página de entrada.
- Oito painéis com orientação, dados do produto e CTA para páginas laterais.
- Personalização por visibilidade e ordenação; preferências em localStorage.
- Atualização sob demanda de /api/health e /api/selic; contingência BCB explícita.
- Dados sintéticos; nenhuma ação externa; HITL preservado.
- Testes automatizados: 52/52 PASSOU (46 existentes + 6 novos testes do dashboard).
- py_compile: PASSOU; node --check: PASSOU para assets/home_dashboard.js e para o script inline principal.
- E2E interativo em navegador e homologação física de voz mobile: pendentes.
- Merge e promoção de produção autorizados pelo Product Owner após validação do Preview desta revisão.


## Preview validado — PR #10 Tela Inicial executiva
- PR #10 aberto para revisão; branch feat/home-dashboard-executive-2026-12-15.
- Commit candidato: b118bfc5cecbb8d9075b74404872135df39566c7.
- Preview Vercel READY: https://experian-strategy-fte4k5dbz-ma-czcorreia-iapmpo-builder.vercel.app
- Deployment: dpl_4vEdi4jE35hqqYC9LMfVizotsu6S.
- Build Vercel concluído; aviso de submódulos Git não encontrados permanece não bloqueante.
- Testes automatizados: 52/52 PASSOU.
- Python py_compile: PASSOU.
- JavaScript: node --check passou para assets/home_dashboard.js e para o script inline.
- Smoke HTTP: home 200; assets JS/CSS 200; /api/health 200; POST /api/collections 200; POST /api/agent com demo:true 200.
- /api/collections: sent=false e requires_human_approval=true.
- /api/agent: deterministic-demo, quatro ferramentas determinísticas.
- /api/selic: 503 bcb_unavailable durante o teste; UI apresenta status e direciona para Integrações.
- Runtime errors: nenhum grupo encontrado na janela consultada.
- E2E visual/interativo em navegador e teste físico mobile ainda não executados.
- PR #9 e PR #10 mesclados; versão completa em produção no commit main 1f36b084.


## Produção concluída — 15/12/2026
- PR #9: merged; Financeiro, Riscos, contingência BCB/SGS e voz do agente publicados.
- PR #10: merged; Tela Inicial executiva personalizável publicada.
- Main: 1f36b084a1e868a84f7f04b04f5b14e0ba4cbfc0.
- Deployment de produção: dpl_2agfvhcub5bKmCFVL3wQ8qFy8Unm — READY.
- Domínio oficial: https://experian-strategy-ai.vercel.app/
- Aliases do deployment incluem o domínio oficial e o alias principal do projeto.
- Smoke HTTP em produção: home 200; assets home_dashboard.js e home_dashboard.css 200; /api/health 200; POST /api/collections 200; POST /api/agent demo 200.
- /api/collections continua sem disparo (sent=false) e exige aprovação humana (requires_human_approval=true).
- /api/agent demo respondeu deterministic-demo com quatro ferramentas locais; sem ações externas.
- /api/selic retornou 503 bcb_unavailable nas consultas finais; indisponibilidade é exposta e direciona o usuário para Integrações.
- Logs de produção: requests esperados com HTTP 200/503 conforme endpoint; nenhum grupo de erro de runtime encontrado.
- Validações automatizadas da release candidata: 52/52 testes; py_compile; node --check do módulo dashboard e do script principal.
- Não executado: E2E visual interativo em navegador e homologação de voz em dispositivos físicos iOS/Android.


## Release em revisão — Relatórios e Configurações (15/12/2026)
- Branch: feat/reporting-settings-data-hub-20261215.
- Relatórios: consolidação de fontes compartilhadas de Financeiro, carteira, planos, integrações e base de clientes; aging; exposição; cenários e exportação.
- Configurações: importação CSV local com prévia + confirmação; deduplicação por documento, ID externo por origem e e-mail + nome; conflitos encaminhados para revisão.
- ERP PME Demo: sincronização sintética/idempotente no navegador; nenhuma conexão real a ERP/CRM/SQL.
- Persistência da base importada: localStorage; sem envio do arquivo ao backend.
- Testes, build, Preview e smoke HTTP desta branch: a executar e registrar antes de qualquer aprovação de merge.
- Produção permanece no commit 7b1dfe38b90af6742c8e99670fdc6692875ce315 até aprovação explícita do Product Owner.


## Validação final da branch — PR #11 (16/12/2026)
- Branch: feat/reporting-settings-data-hub-20261215.
- Commit validado: d4be18f3ff7f985b31140ca1f7ff2cb2335e541a.
- PR #11: pronto para revisão, sem merge: https://github.com/Ma-czcorreia-IAPMPObuilder/Experian-Strategy-AI/pull/11.
- Preview Vercel READY: https://experian-strategy-4hf7hu8fp-ma-czcorreia-iapmpo-builder.vercel.app/.
- Deployment: dpl_6wQjcDjFLYB8yDYgiHFLiMRb9kAM; inspector: https://vercel.com/ma-czcorreia-iapmpo-builder/experian-strategy-ai/6wQjcDjFLYB8yDYgiHFLiMRb9kAM.
- CI GitHub Actions run #49692470487: SUCESSO; 58/58 testes; python -m py_compile server.py api/*.py tests/*.py scripts/*.py passou; node --check assets/home_dashboard.js passou; script inline do index.html passou em node --check.
- Geração do pacote passou e artifact foi publicado: Experian-Strategy-AI-Entregaveis-d4be18f3ff7f985b31140ca1f7ff2cb2335e541a (artifact ID 16951466129; digest sha256:c399b5f135d4f1fa9883baf4b675ba937d648c48014e59de05eb74b27e8b12dc; expira em 16/03/2027).
- Runtime logs: nenhum log encontrado nos últimos 30 minutos do deployment consultado; erros de runtime: nenhum grupo encontrado na última hora.
- Smoke HTTP direto e navegação browser do Preview: NÃO CONFIRMADOS nesta sessão; a URL não foi acessível pela ferramenta de navegação. Não equivaler a ausência de erros.
- E2E interativo para chat, relatórios, importação, reimportação/deduplicação e conflitos: NÃO EXECUTADO.
- Voz em dispositivos físicos iOS/Android: NÃO EXECUTADA.
- Produção permanece inalterada no main 7b1dfe38b90af6742c8e99670fdc6692875ce315 até aprovação explícita do Product Owner.


## Nova versão — carteira unificada de 24 PMEs + benchmark (15/12/2026)
- Branch: `feat/portfolio-20plus-clients-benchmark-20261215`.
- Dataset canônico: `data/demo_portfolio.json`, 24 empresas fictícias; 18 recebíveis vencidos (R$ 291.900), 6 a vencer (R$ 60.500), total R$ 352.400.
- Cada empresa tem setor, porte, persona, região, contexto, comportamento de pagamento, perfil/score/rating sintéticos, preferências e consentimento de canal; a amostra não contém identificadores ou contatos.
- Financeiro, Dashboard, Cobrança, Riscos, Insights, Planos e Relatórios derivam dos mesmos registros; backend do agente e estratégia de cobrança lê o mesmo JSON.
- Configurações mantém CSV local separado da carteira financeira. ERP PME Demo continua sendo simulação; não há conexão real.
- Benchmark documental: bureaus Serasa Experian/SPC/Equifax/Quod; ERPs Conta Azul/Omie/Nibo; cobrança/pagamentos Asaas; atenção ao agente de IA do Serasa Recupera anunciado em 03/12/2026.
- Diferencial proposto do X é uma hipótese: camada operacional transversal de contexto, caixa, recebíveis, risco e planos com HITL. Não há comprovação de superioridade, ROI ou recuperação comercial.
- CI desta branch, build, Preview e E2E ainda devem ser executados e registrados após o último commit. Não reutilizar resultados da PR #11 como evidência desta nova versão.
- Produção permanece inalterada; Root Directory não foi alterado. Estrutura observada no repo é raiz `.`; pasta `simulador_local` não existe na branch main consultada.


## Validação técnica — carteira unificada de 24 PMEs (16/12/2026)
- HEAD validada: `8b296a1af2abc09ac48d74e0c1213a4b73aa5f13`.
- GitHub Actions run #49699336396: SUCESSO.
- Testes Python: 71/71 OK.
- `python -m py_compile server.py api/*.py tests/*.py scripts/*.py`: sucesso.
- `node --check assets/home_dashboard.js`: sucesso.
- Script inline de `index.html` em Node: sucesso.
- Gerador de entregáveis: sucesso; artifact publicado (ID 16955155927; 35.098.526 bytes; SHA256 `eecd271061910d377211fb412ff08524cd01c02d813bfbb427889bf9f568f7c0`; expira 16/03/2027).
- ZIP baixado e verificado com `unzip -t`: sem erros de integridade.
- Dataset: 24 IDs únicos; 18 vencidos/R$291.900; 6 a vencer/R$60.500; total R$352.400; dois casos com contestação.
- PR #12: aberto, cumulativo, branch dedicada; pronto para revisão depois da validação desta documentação.
- Preview exato do HEAD: NÃO DISPONÍVEL. A busca Vercel não encontrou deployment para o SHA `8b296a1...`; criação manual respondeu HTTP 402 `api-deployments-free-per-day` (limite de mais de 100 deployments no dia; retryAfter 86400 segundos). Não foi contornado nem alterada configuração.
- Último Preview READY disponível nesta branch pertence ao commit anterior `f7045bb6...`; ele não contém as alterações posteriores da conversa X e não deve ser usado como evidência de homologação do HEAD final. Smoke HTTP e E2E do HEAD não foram executados.
- Nenhum grupo de erros de runtime foi encontrado na última consulta, mas isso não substitui smoke/E2E.
- Produção permanece inalterada. Sem merge, promoção ou alteração de Root Directory.
- Configuração Vercel consultada via API não expôs `rootDirectory`. Estrutura do GitHub tem `index.html`, `api/`, `assets/` e `data/` na raiz; não foi encontrada pasta `simulador_local` na branch main consultada. O Root Directory do projeto deve ser confirmado no painel Vercel antes de produção.
