/* Experian Strategy AI — Product Management & Performance */
let pmPerfTab="executive";
const PM_PERF_TABS=[
 {id:"executive",label:"Visão executiva"},
 {id:"okrs",label:"OKRs trimestrais"},
 {id:"dictionary",label:"Dicionário de KPIs"},
 {id:"lifecycle",label:"Go Live & operação"},
 {id:"experiments",label:"GTM & experimentos"}
];
const PM_PERF_KPIS=[
 {id:"NSM",name:"North Star — resultado conciliado",area:"Valor do cliente",formula:"Carteiras elegíveis com ≥1 ação aprovada e resultado real conciliado na janela ÷ carteiras elegíveis analisadas × 100",owner:"PM + Financeiro/Operações",cadence:"Mensal por coorte",target:"Definir após baseline",status:"A medir",note:"Não contar simulação como resultado real."},
 {id:"ACT",name:"Activation Rate",area:"Produto",formula:"Empresas elegíveis que concluem primeira tarefa de valor ÷ empresas elegíveis que iniciaram onboarding × 100",owner:"PM + Product Analytics",cadence:"Semanal",target:"≥ 60% (proposta)",status:"Proposta",note:"Definir evento de ativação antes do piloto."},
 {id:"TTV",name:"Time to Value",area:"Produto",formula:"Mediana do tempo entre primeiro acesso e primeira ação qualificada aprovada",owner:"PM + UX",cadence:"Semanal",target:"Reduzir ≥ 30% vs. baseline (proposta)",status:"A medir",note:"Reportar mediana e P75, não apenas média."},
 {id:"TASK",name:"Task Completion Rate",area:"Produto/IA",formula:"Tarefas concluídas com critério de aceite ÷ tarefas iniciadas × 100",owner:"PM + AI Lead",cadence:"Semanal",target:"≥ 80% (proposta)",status:"A medir",note:"A resposta gerada não equivale a tarefa concluída."},
 {id:"ADOPT",name:"Feature Adoption",area:"Produto",formula:"Usuários elegíveis que utilizaram a funcionalidade no período ÷ usuários elegíveis × 100",owner:"PM + Analytics",cadence:"Mensal",target:"Baseline + evolução",status:"A medir",note:"Separar por jornada, plano e coorte."},
 {id:"NPS",name:"NPS",area:"Cliente",formula:"% promotores (9–10) − % detratores (0–6)",owner:"CX + PM",cadence:"Trimestral e por marco",target:"Baseline; meta após amostra",status:"A medir",note:"Reportar n, taxa de resposta e mix de respondentes."},
 {id:"CSAT",name:"CSAT",area:"Cliente",formula:"Respostas positivas ÷ respostas válidas × 100",owner:"CX + PM",cadence:"Após tarefa",target:"≥ 4,3/5 ou ≥ 85% (proposta; escolher escala)",status:"A medir",note:"Não misturar escala 1–5 e percentual."},
 {id:"CES",name:"Customer Effort Score",area:"Cliente",formula:"Média da escala de esforço (ex.: 1–5), com sentido da escala documentado",owner:"CX + UX",cadence:"Após jornada crítica",target:"Melhora vs. baseline",status:"A medir",note:"Acompanhar onboarding, importação e plano."},
 {id:"LOGO",name:"Logo Churn",area:"Receita",formula:"Clientes cancelados no período ÷ clientes ativos no início do período × 100",owner:"Comercial + CS + Financeiro",cadence:"Mensal",target:"Definir após base paga",status:"Não aplicável ainda",note:"Antes de contratos pagos, reportar retenção do piloto."},
 {id:"NRR",name:"Net Revenue Retention",area:"Receita",formula:"(MRR inicial − churn − contração + expansão) ÷ MRR inicial × 100",owner:"Financeiro + Comercial",cadence:"Mensal",target:"≥ 100% (referência proposta)",status:"Não aplicável ainda",note:"Exclui nova receita de clientes adquiridos no período."},
 {id:"ROI",name:"ROI do produto",area:"Financeiro",formula:"(Benefício incremental atribuível − investimento total) ÷ investimento total × 100",owner:"PM + Finanças + Sponsor",cadence:"Mensal/trimestral",target:"Business case aprovado",status:"A medir",note:"Separar ROI do fornecedor e benefício do cliente PME."},
 {id:"CAC",name:"CAC Payback",area:"Financeiro",formula:"CAC ÷ margem de contribuição mensal por cliente",owner:"Financeiro + Marketing/Vendas",cadence:"Trimestral",target:"Definir com unit economics",status:"Não aplicável ainda",note:"Não estimar sem custos de aquisição e margem reais."},
 {id:"AICOST",name:"Cost per Successful AI Task",area:"IA",formula:"Custo total de inferência + ferramentas + infraestrutura atribuível ÷ tarefas concluídas corretamente",owner:"AI Lead + FinOps",cadence:"Diário/mensal",target:"Dentro do budget por tarefa",status:"A medir",note:"Separar custo do fallback determinístico e custo LLM."},
 {id:"AITS",name:"AI Task Success",area:"IA",formula:"Tarefas aprovadas no conjunto de avaliação por critérios de qualidade ÷ tarefas avaliadas × 100",owner:"AI Lead + Domain SMEs",cadence:"Por release",target:"≥ 95% (proposta)",status:"A medir",note:"Avaliar factualidade, grounding, tool use, segurança e tom."},
 {id:"TOOL",name:"Tool Calling Success",area:"IA/Engenharia",formula:"Chamadas válidas concluídas com resultado esperado ÷ chamadas iniciadas × 100",owner:"AI Engineer + Tech Lead",cadence:"Diário",target:"≥ 99% (proposta)",status:"A medir",note:"Separar falha de schema, timeout, quota e erro de negócio."},
 {id:"FALL",name:"Fallback Rate",area:"IA/Operação",formula:"Sessões elegíveis atendidas pelo fallback ÷ sessões elegíveis para LLM × 100",owner:"AI Lead + SRE",cadence:"Diário",target:"Tendência decrescente; 100% identificável",status:"A medir",note:"Fallback deve ser explicitamente comunicado, nunca mascarado como LLM."},
 {id:"LAT",name:"Latency P50/P95/P99",area:"Engenharia",formula:"Percentis de tempo entre requisição e resposta, segmentados por endpoint e modo",owner:"Tech Lead + SRE",cadence:"Contínua/semanal",target:"SLO por jornada",status:"A medir",note:"Separar latência de modelo, ferramenta e resposta completa."},
 {id:"AVAIL",name:"Availability / SLO",area:"Engenharia",formula:"Minutos de serviço elegível disponível ÷ minutos elegíveis da janela × 100",owner:"Tech Lead + SRE",cadence:"Mensal",target:"99,9% (proposta a validar)",status:"A medir",note:"Não confundir SLO proposto com SLA contratado."},
 {id:"DORA",name:"DORA delivery metrics",area:"Engenharia",formula:"Deployment frequency, change lead time, change failure rate, failed deployment recovery time e deployment rework rate",owner:"Tech Lead / DevEx",cadence:"Mensal",target:"Tendência por serviço/equipe",status:"A medir",note:"Usar conjunto atual DORA; contextualizar por serviço."},
 {id:"MTTR",name:"MTTR operacional",area:"Sustentação",formula:"Tempo total até restauração ÷ incidentes restaurados",owner:"Operações + SRE",cadence:"Por incidente/mensal",target:"Por severidade e SLA",status:"A medir",note:"Separar MTTA, restauração e resolução definitiva."},
 {id:"GUARD",name:"Ações externas sem aprovação",area:"Risco/Compliance",formula:"Contagem de ações externas executadas sem aprovação humana válida",owner:"Security + Product + Operations",cadence:"Contínua",target:"0 (guardrail absoluto)",status:"Bloqueio obrigatório",note:"Qualquer ocorrência exige interrupção, incidente e escalonamento."}
];
function pmPerfMoney(v){return typeof money==="function"?money(v):Number(v||0).toLocaleString("pt-BR",{style:"currency",currency:"BRL",maximumFractionDigits:0});}
function pmPerfEsc(v){return typeof esc==="function"?esc(v):String(v??"");}
function pmPerfStatus(text,kind){return '<span class="pm-perf-status '+(kind||"neutral")+'">'+pmPerfEsc(text)+'</span>';}
function pmPerfTabs(){return '<div class="pm-perf-tabs" role="tablist">'+PM_PERF_TABS.map(x=>'<button class="pm-perf-tab '+(pmPerfTab===x.id?"active":"")+'" type="button" role="tab" aria-selected="'+(pmPerfTab===x.id)+'" data-pmperf-tab="'+x.id+'">'+x.label+'</button>').join("")+'</div>';}
function pmPerfPortfolioSnapshot(){
 const rows=Array.isArray(portfolio)?portfolio:[];
 const overdue=rows.filter(r=>Number(r.days)>0);
 const current=rows.filter(r=>Number(r.days)<=0);
 return {count:rows.length,overdueCount:overdue.length,currentCount:current.length,overdue:overdue.reduce((s,r)=>s+Number(r.amount||0),0),current:current.reduce((s,r)=>s+Number(r.amount||0),0),total:rows.reduce((s,r)=>s+Number(r.amount||0),0),disputes:rows.filter(r=>r.dispute).length};
}
function pmPerfExecutive(){
 const p=pmPerfPortfolioSnapshot();
 const cards=[
  ["PMEs na amostra",String(p.count),"Dataset sintético versionado","demo"],
  ["Recebíveis modelados",pmPerfMoney(p.total),p.overdueCount+" vencidos · "+p.currentCount+" a vencer","demo"],
  ["Exposição vencida",pmPerfMoney(p.overdue),p.total?((p.overdue/p.total)*100).toFixed(1).replace(".",",")+"% da carteira":"—","demo"],
  ["Indicadores comerciais reais","A medir","Ativação · NPS · Churn · ROI","measure"]
 ];
 const funnel=[["Onboarding/ativação","A instrumentar"],["Primeira análise","A instrumentar"],["Recomendação apresentada","A instrumentar"],["Ação aprovada pelo responsável","A instrumentar"],["Resultado conciliado","A instrumentar"]];
 return '<section class="pm-perf-hero"><div><span class="pm-perf-eyebrow">PRODUCT MANAGEMENT · AI TECH · ENGINEERING</span><h2>Gestão & Performance</h2><p>Um sistema de gestão de resultados, qualidade da IA, experiência do cliente, engenharia, Go Live e sustentação — com níveis de leitura para operação, gestão, diretoria e alta gestão.</p></div><img src="/assets/avatar_x/Avatar_X_2D_Principal.png" alt="Agente X"></section>'+
 '<div class="pm-perf-callout"><b>Como ler este painel:</b> números da carteira são demonstração sintética; metas são propostas de planejamento; métricas sem telemetria ou piloto real aparecem como <b>A medir</b>. Não há NPS, churn, ROI ou adoção de clientes reais comprovados nesta versão.</div>'+
 '<div class="pm-perf-stat-grid">'+cards.map(c=>'<div class="pm-perf-stat"><small>'+c[0]+'</small><strong>'+c[1]+'</strong><span>'+c[2]+'</span>'+pmPerfStatus(c[3]==="demo"?"Dado demonstrativo":c[3]==="measure"?"Sem baseline":"",c[3])+'</div>').join("")+'</div>'+
 '<div class="pm-perf-layout">'+
 '<section class="card"><h2>North Star do produto</h2><div class="pm-perf-northstar"><strong>Carteira com ação aprovada e resultado real conciliado</strong><div class="pm-perf-formula">Carteiras elegíveis com ≥1 ação aprovada e resultado real conciliado na janela ÷ carteiras elegíveis analisadas × 100</div><p>Uma resposta da IA, uma recomendação aprovada ou uma simulação não contam como resultado conciliado. A conciliação precisa vir de fonte de pagamento/ERP autorizada e auditável.</p></div></section>'+
 '<section class="card"><h2>Funil de valor a instrumentar</h2>'+funnel.map((x,i)=>'<div class="pm-perf-funnel-row"><b>'+("0"+(i+1)).slice(-2)+'</b><span>'+x[0]+'</span>'+pmPerfStatus(x[1],"measure")+'</div>').join("")+'</section>'+
 '</div>'+
 '<section class="card pm-perf-section"><div class="pm-perf-section-head"><div><h2>Visão por público</h2><p class="small">Uma fonte de verdade, diferentes níveis de profundidade e decisão.</p></div></div><div class="pm-perf-audience-grid">'+[
 ["Operação · diário/semanal","Falhas de API e tools, fallback, latência, incidentes, backlog, testes e filas HITL."],
 ["Gestão · semanal/mensal","KRs, roadmap, ativação, TTV, uso, qualidade da IA, capacidade, custos e riscos."],
 ["Diretoria · mensal","Adoção, satisfação, retenção, receita, unit economics, SLO, risco e previsão."],
 ["Alta gestão · trimestral","Tese de mercado, crescimento, ROI, margem, risco material, investimento e decisão de escala."]
 ].map(x=>'<article><b>'+x[0]+'</b><p>'+x[1]+'</p></article>').join("")+'</div></section>'+
 '<div class="pm-perf-actions"><button class="btn" data-pmperf-tab="okrs">Ver OKRs trimestrais →</button><button class="btn secondary" data-pmperf-tab="dictionary">Consultar KPIs e fórmulas →</button></div>';
}
function pmPerfOkrs(){
 const okrs=[
  {o:"O1 · Provar valor para PMEs",why:"Transformar carteira e contexto em ação útil, com resultado observado.",krs:[["KR1","Ativação após onboarding concluída","≥ 60%","Proposta"],["KR2","Reduzir TTV vs. baseline","≥ 30%","Proposta"],["KR3","Tarefas de ponta a ponta concluídas com critério de aceite","≥ 80%","Proposta"],["KR4","Carteiras com ação aprovada e resultado real conciliado","Medir baseline e evolução","A medir"]]},
  {o:"O2 · Tornar a IA confiável e econômica",why:"Qualidade medida por caso de teste, decisões explicáveis e custo por tarefa.",krs:[["KR1","Task success no conjunto de avaliação","≥ 95%","Proposta"],["KR2","Tool Calling Success","≥ 99%","Proposta"],["KR3","Fallback identificado e comunicado","100%","Guardrail"],["KR4","Ações externas sem aprovação humana","0","Guardrail"]]},
  {o:"O3 · Operar com qualidade empresarial",why:"Release com evidência de teste, observabilidade, segurança e resposta operacional.",krs:[["KR1","Fluxos críticos com testes de aceite aprovados","100%","Gate"],["KR2","Defeitos P0/P1 abertos no Go Live","0","Gate"],["KR3","Gates obrigatórios de Go/No-Go concluídos","100%","Gate"],["KR4","SLO, runbook, rollback, suporte e ownership aprovados","100%","Gate"]]},
  {o:"O4 · Validar mercado e GTM",why:"Descobrir onde o X complementa o portfólio PME e se o fluxo melhora a jornada.",krs:[["KR1","Entrevistas estruturadas com PMEs","5–10 discovery","Proposta"],["KR2","Piloto com baseline, coortes e grupo comparável","Desenho aprovado","A medir"],["KR3","Tarefas comparadas com fluxo atual e produtos adjacentes","Benchmark controlado","A medir"],["KR4","Business case atualizado com custo e benefício observados","Finanças aprovam","A medir"]]}
 ];
 return '<section class="pm-perf-section"><div class="pm-perf-section-head"><div><h2>OKRs trimestrais — proposta Q1/2027</h2><p class="small">Metas iniciais para calibrar com sponsor, Produto, Engenharia, Comercial e Finanças. Não são resultados atuais nem metas corporativas aprovadas.</p></div>'+pmPerfStatus("Planejamento proposto","proposal")+'</div>'+
 okrs.map(o=>'<article class="pm-perf-okr"><h3>'+o.o+'</h3><p>'+o.why+'</p><div class="pm-perf-kr-list">'+o.krs.map(k=>'<div class="pm-perf-kr"><div><b>'+k[0]+' · '+k[1]+'</b><strong>'+k[2]+'</strong></div>'+pmPerfStatus(k[3],k[3]==="Guardrail"?"block":"proposal")+'</div>').join("")+'</div></article>').join("")+
 '<div class="pm-perf-callout"><b>Ritual:</b> check-in semanal de KRs pela squad; revisão mensal com gestão; revisão trimestral com diretoria. Cada KR deve ter owner, fonte de dados, baseline, target, tendência, confiança e plano de correção.</div></section>';
}
function pmPerfDictionary(){
 const areas=[...new Set(PM_PERF_KPIS.map(x=>x.area))];
 return '<section class="pm-perf-section"><div class="pm-perf-section-head"><div><h2>Dicionário de KPIs e métricas</h2><p class="small">'+PM_PERF_KPIS.length+' indicadores com fórmula, owner, frequência, meta e ressalvas.</p></div><input id="pmPerfKpiSearch" class="pm-perf-search" placeholder="Buscar indicador, área ou responsável..." aria-label="Buscar KPI"></div>'+
 '<div class="pm-perf-filter-row"><label>Dimensão <select id="pmPerfKpiArea"><option value="">Todas</option>'+areas.map(a=>'<option>'+a+'</option>').join("")+'</select></label><label>Status <select id="pmPerfKpiStatus"><option value="">Todos</option><option>A medir</option><option>Proposta</option><option>Não aplicável ainda</option><option>Bloqueio obrigatório</option></select></label></div>'+
 '<div class="pm-perf-table-wrap"><table class="pm-perf-table"><thead><tr><th>KPI</th><th>Fórmula / definição</th><th>Responsável</th><th>Cadência</th><th>Meta / referência</th><th>Status</th></tr></thead><tbody id="pmPerfKpiRows">'+pmPerfKpiRows(PM_PERF_KPIS)+'</tbody></table></div>'+
 '<p class="small">Para NPS, reportar n e taxa de resposta. Para churn/NRR, só usar base comercial contratada. Para ROI, separar benefício da PME e retorno financeiro da Serasa Experian. Para IA, usar conjunto de avaliação versionado por release.</p></section>';
}
function pmPerfKpiRows(rows){
 if(!rows.length)return '<tr><td colspan="6">Nenhum KPI encontrado.</td></tr>';
 return rows.map(k=>'<tr data-pmperf-row data-area="'+pmPerfEsc(k.area)+'" data-status="'+pmPerfEsc(k.status)+'" data-search="'+pmPerfEsc((k.id+" "+k.name+" "+k.area+" "+k.owner+" "+k.formula).toLowerCase())+'"><td><b>'+pmPerfEsc(k.name)+'</b><small>'+pmPerfEsc(k.area)+' · '+k.id+'</small></td><td>'+pmPerfEsc(k.formula)+'<small>'+pmPerfEsc(k.note)+'</small></td><td>'+pmPerfEsc(k.owner)+'</td><td>'+pmPerfEsc(k.cadence)+'</td><td>'+pmPerfEsc(k.target)+'</td><td>'+pmPerfStatus(k.status,k.status==="Bloqueio obrigatório"?"block":k.status==="Proposta"?"proposal":"measure")+'</td></tr>').join("");
}
function pmPerfLifecycle(){
 const phases=[
 ["1. Discovery","Entrevistas, JTBD, dor, concorrência, baseline e critérios de sucesso.","Saída: problema priorizado, persona validada e hipótese mensurável."],
 ["2. POC","Provar risco técnico/IA com casos controlados, dados sintéticos ou autorizados e métricas de qualidade.","Saída: viabilidade, limitações, segurança e custo conhecidos."],
 ["3. MVP","Jornada mínima completa, telemetria, HITL, API contratual e documentação operacional.","Saída: UAT, observabilidade, critérios de aceite e owner."],
 ["4. Piloto controlado","5–10 PMEs para discovery e piloto, mediante consentimento, base legal, contrato e ambiente aprovado.","Saída: baseline vs. piloto, coortes, feedback e resultados conciliados."],
 ["5. Release e rollout","Feature flags, canary/coortes, aumento gradual, rollback e hypercare.","Saída: cada coorte atinge guardrails e SLO antes da expansão."],
 ["6. Scale & sustain","Multi-tenant, SSO/RBAC, auditoria append-only, integrações homologadas, FinOps, suporte e model governance.","Saída: operação previsível e unit economics sustentável."]
 ];
 const gates=[
 ["Produto/negócio","Escopo, hipótese, owner, aceite, pricing/modelo comercial, comunicação e suporte aprovados."],
 ["Dados e integração","Origem autorizada, contrato/API, identidade, qualidade, conciliação, minimização e retenção."],
 ["IA e agentes","Eval set, groundedness, tool schema, fallback, prompt-injection tests, limites, modelo e versão."],
 ["Engenharia","CI verde, testes unitários/integração/contrato/E2E, carga, latência, rollback e health checks."],
 ["Segurança/LGPD","Threat model, privacy review, base legal, DPIA/RIPD quando aplicável, segredos, RBAC, isolamento e logs redigidos."],
 ["Operação","SLO/alertas, dashboards, runbook, plantão, severidade, SLA, backup/restore e handover."],
 ["Go/No-Go","P0/P1=0, evidências anexadas, aprovações registradas, plano de comunicação e rollback testado."]
 ];
 return '<section class="pm-perf-section"><div class="pm-perf-section-head"><div><h2>POC → MVP → Piloto → Release → Rollout → Sustentação</h2><p class="small">Gates de maturidade e evidências exigidas por fase.</p></div></div>'+
 '<div class="pm-perf-phase-grid">'+phases.map((x,i)=>'<article><span>FASE 0'+(i+1)+'</span><h3>'+x[0]+'</h3><p>'+x[1]+'</p><b>'+x[2]+'</b></article>').join("")+'</div>'+
 '<h3 class="pm-perf-subtitle">Checklist Go Live / Go-No-Go</h3><div class="pm-perf-gates">'+gates.map((x,i)=>'<div><span>'+("0"+(i+1)).slice(-2)+'</span><div><b>'+x[0]+'</b><p>'+x[1]+'</p></div>'+pmPerfStatus("Gate obrigatório","block")+'</div>').join("")+'</div>'+
 '<div class="pm-perf-callout"><b>Hypercare proposto:</b> acompanhamento diário após cada rollout, revisão de incidentes/feedbacks, triagem rápida e transferência formal para sustentação quando estabilidade, documentação, ownership e alertas estiverem confirmados. Definir duração e escalas com a operação responsável.</div></section>';
}
function pmPerfExperiments(){
 const experiments=[
 ["E1 · Jornada atual vs. X","Comparar tarefa equivalente usando o processo atual (ERP/planilha/mensageria) e o fluxo X.","Tempo até ação qualificada; conclusão de tarefa; esforço (CES).","Qualidade da decisão, erros, reclamações e esforço não podem piorar."],
 ["E2 · Painel executivo A/B","Versão A: cards/KPIs. Versão B: gráficos de composição, aging e cenários com CTA para detalhes.","Compreensão da informação; tempo para identificar prioridade; navegação para detalhe.","Acessibilidade, leitura em mobile, nenhum número sintético interpretado como real."],
 ["E3 · X vs. produtos adjacentes","Benchmark de tarefas comparáveis com Serasa Empresas/Descomplica e Serasa Recupera, além do processo atual e soluções de ERP/cobrança, somente quando acesso, autorização e escopo estiverem disponíveis.","Task success independente, TTV, qualidade explicável, custo e satisfação.","Não inferir superioridade; comparar mesma tarefa, perfil, dados, condições e datas."],
 ["E4 · Recomendação com explicação","Testar apresentação curta vs. explicação com fatores, premissas, riscos e opções.","Compreensão, confiança calibrada, edição/aprovação e correção humana.","Aprovação não equivale a recuperação; monitorar viés e falso senso de confiança."]
 ];
 return '<section class="pm-perf-section"><div class="pm-perf-section-head"><div><h2>Go-to-market, posicionamento e experimentos</h2><p class="small">Benchmark competitivo como hipótese de complementaridade; testar com tarefa equivalente e dados comparáveis.</p></div></div>'+
 '<div class="pm-perf-market-alert"><b>Contexto competitivo confirmado em dezembro/2026:</b> Serasa Recupera já anunciou agente de IA para recomendar estratégia de cobrança (03/12/2026). Em 15/12/2026, Serasa Experian anunciou Serasa Empresas, reunindo app, Descomplica, agentes para caixa e cobrança e negociação de dívidas. Portanto, “IA para cobrança” ou “dashboard financeiro” isoladamente não é diferenciação exclusiva. A tese a testar é X como camada transversal de orquestração supervisionada e de contexto — potencialmente complementar ao portfólio, não substituta. <a href="https://www.serasaexperian.com.br/sala-de-imprensa/pmes/serasa-experian-lanca-app-que-reune-gestao-financeira-e-negociacao-de-dividas-para-pmes/" target="_blank" rel="noopener">Serasa Empresas</a> · <a href="https://www.serasaexperian.com.br/sala-de-imprensa/pmes/serasa-experian-lanca-agente-de-ia-que-recomenda-estrategia-de-cobranca-para-pmes/" target="_blank" rel="noopener">Agente Serasa Recupera</a>.</div>'+
 '<div class="pm-perf-experiment-grid">'+experiments.map(x=>'<article><h3>'+x[0]+'</h3><p>'+x[1]+'</p><div><b>Métrica primária</b><p>'+x[2]+'</p></div><div><b>Guardrails</b><p>'+x[3]+'</p></div></article>').join("")+'</div>'+
 '<h3 class="pm-perf-subtitle">Desenho de experimento</h3><ol class="pm-perf-experiment-steps"><li>Definir hipótese, segmento PME, tarefa e unidade de randomização (usuário/empresa).</li><li>Registrar baseline e versão, modelo, prompt, dataset, custo e ambiente.</li><li>Calcular amostra e duração com Analytics/Estatística após baseline e efeito mínimo relevante; não inventar significância.</li><li>Randomizar quando possível; se não for possível usar concorrente diretamente, executar benchmark de tarefas com avaliadores independentes e declarar limites.</li><li>Medir resultado primário, guardrails, intervalo de confiança, segmentos e efeitos adversos.</li><li>Decidir: escalar, iterar, reposicionar ou interromper; registrar a decisão.</li></ol>'+
 '<p class="small">Produtos adjacentes a mapear: Serasa Empresas/Descomplica, Serasa Recupera, ERPs financeiros (ex.: Conta Azul, Omie, Nibo) e plataformas de cobrança/pagamento (ex.: Asaas). Benchmark documental não substitui teste prático, contratação ou avaliação técnica.</p></section>';
}
function renderProductPerformance(){
 const selected=PM_PERF_TABS.find(x=>x.id===pmPerfTab)||PM_PERF_TABS[0];
 let body=pmPerfTab==="okrs"?pmPerfOkrs():pmPerfTab==="dictionary"?pmPerfDictionary():pmPerfTab==="lifecycle"?pmPerfLifecycle():pmPerfTab==="experiments"?pmPerfExperiments():pmPerfExecutive();
 return '<div class="topline"><div><h1>Gestão & Performance</h1><span class="small">Product Manager IA Tech Specialist · Tech Lead · Builder</span></div>'+pmPerfStatus(selected.label,"proposal")+'</div>'+pmPerfTabs()+'<div id="pmPerfContent">'+body+'</div>'+
 '<p class="small pm-perf-foot">Documento vivo de gestão · versão proposta · indicadores reais dependem de instrumentação, piloto, fonte financeira reconciliada e validação das áreas responsáveis.</p>';
}
function bindProductPerformance(){
 document.querySelectorAll("[data-pmperf-tab]").forEach(btn=>btn.addEventListener("click",()=>{pmPerfTab=btn.dataset.pmperfTab;render();}));
 const search=document.getElementById("pmPerfKpiSearch"),area=document.getElementById("pmPerfKpiArea"),status=document.getElementById("pmPerfKpiStatus");
 const apply=()=>{
  const q=(search?.value||"").trim().toLowerCase(),a=area?.value||"",s=status?.value||"";
  const rows=PM_PERF_KPIS.filter(k=>(!q||(k.id+" "+k.name+" "+k.area+" "+k.owner+" "+k.formula).toLowerCase().includes(q))&&(!a||k.area===a)&&(!s||k.status===s));
  const target=document.getElementById("pmPerfKpiRows");if(target)target.innerHTML=pmPerfKpiRows(rows);
 };
 search?.addEventListener("input",apply);area?.addEventListener("change",apply);status?.addEventListener("change",apply);
}
