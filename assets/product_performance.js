/* Experian Strategy AI — Product Management & Performance */
let pmPerfTab="executive";
const PM_PERF_TABS=[
 {id:"executive",label:"Visão executiva"},
 {id:"okrs",label:"OKRs trimestrais"},
 {id:"dictionary",label:"Dicionário de KPIs"},
 {id:"lifecycle",label:"Go Live & operação"},
 {id:"experiments",label:"GTM & experimentos"},
 {id:"commercial",label:"Comercial & billing"},
 {id:"opsai",label:"MLOps & LLMOps"}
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
PM_PERF_KPIS.push(
 {id:"MRR",name:"Monthly Recurring Revenue",area:"Receita",formula:"Σ mensalidades recorrentes contratadas e add-ons recorrentes no período",owner:"Finance + RevOps",cadence:"Mensal",target:"Plano aprovado",status:"A medir",note:"Separar receita contratada, faturada, recebida e reconhecida."},
 {id:"GM",name:"Gross Margin",area:"Financeiro",formula:"(Receita líquida − COGS) ÷ Receita líquida × 100",owner:"Finanças + FinOps",cadence:"Mensal",target:"Meta aprovada após custo real",status:"A medir",note:"Incluir modelo, dados, infra variável, canal e suporte variável."},
 {id:"ATTACH",name:"Attach Rate do X",area:"Comercial",formula:"CNPJs elegíveis que contratam X ÷ CNPJs elegíveis apresentados × 100",owner:"Product Line + Sales Ops",cadence:"Mensal",target:"Baseline por canal",status:"A medir",note:"Monitorar canibalização e incrementalidade no portfólio Serasa."},
 {id:"BILLACC",name:"Billing Accuracy",area:"Billing",formula:"Linhas faturadas corretamente ÷ linhas de invoice auditadas × 100",owner:"Billing Operations",cadence:"Cada fechamento",target:"≥ 99,9% (proposta)",status:"Proposta",note:"Erro crítico deve bloquear fechamento e iniciar reconciliação."},
 {id:"LEAK",name:"Revenue Leakage",area:"Billing",formula:"Consumo faturável validado sem linha de invoice ÷ consumo faturável validado × 100",owner:"Billing Ops + Finanças",cadence:"Diário/mensal",target:"0% não explicado",status:"A medir",note:"Trace não é ledger; reconciliar evento, rating, invoice e pagamento."},
 {id:"METER",name:"Metering Reconciliation Gap",area:"Billing",formula:"Eventos faturáveis não reconciliados no ledger ÷ eventos faturáveis recebidos × 100",owner:"Billing Engineering",cadence:"Contínua",target:"0% após fechamento",status:"A medir",note:"Fail-closed para excedente quando ledger está incompleto."},
 {id:"CACPB",name:"CAC Payback",area:"Comercial/Financeiro",formula:"CAC por novo CNPJ ÷ contribuição mensal por CNPJ",owner:"Marketing + Finance",cadence:"Trimestral",target:"Calibrar por segmento",status:"A medir",note:"Cohort-based; separar canal self-service, inside sales e parceiros."},
 {id:"LOGOCH",name:"Logo Churn",area:"Retenção",formula:"CNPJs cancelados ÷ CNPJs pagantes ativos no início do período × 100",owner:"CS + RevOps",cadence:"Mensal",target:"Baseline por plano/coorte",status:"A medir",note:"Separar churn voluntário, involuntário, downgrade e pausa."},
 {id:"NRR2",name:"Net Revenue Retention",area:"Receita",formula:"(MRR inicial − churn − contração + expansão) ÷ MRR inicial × 100",owner:"Finance + CS",cadence:"Mensal",target:"Meta após baseline",status:"A medir",note:"Exclui receita de novos logos; analisar coortes e planos."},
 {id:"COSTTQX",name:"Cost per Successful TQX",area:"FinOps/IA",formula:"COGS técnico atribuível ÷ tarefas qualificadas concluídas e elegíveis",owner:"AI Lead + FinOps",cadence:"Diário/mensal",target:"Dentro do budget aprovado",status:"A medir",note:"Incluir tokens, dados, tool calls, retries, infra e custo de observabilidade."}
);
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
 let body=pmPerfTab==="okrs"?pmPerfOkrs():pmPerfTab==="dictionary"?pmPerfDictionary():pmPerfTab==="lifecycle"?pmPerfLifecycle():pmPerfTab==="experiments"?pmPerfExperiments():pmPerfTab==="commercial"?pmPerfCommercial():pmPerfTab==="opsai"?pmPerfOpsAI():pmPerfExecutive();
 return '<div class="topline"><div><h1>Gestão & Performance</h1><span class="small">Product Manager IA Tech Specialist · Tech Lead · Builder</span></div>'+pmPerfStatus(selected.label,"proposal")+'</div>'+pmPerfTabs()+'<div id="pmPerfContent">'+body+'</div>'+
 '<p class="small pm-perf-foot">Documento vivo de gestão · metas e modelo comercial são hipóteses a validar; faturamento, telemetria real e billing dependem de backend, integração corporativa e aprovação Financeira/Jurídica.</p>';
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
 ["price","accounts","llm","data","infra","fixed","cac"].forEach(id=>document.getElementById("pmPerfUnit_"+id)?.addEventListener("input",pmPerfUnitEconomics));
 pmPerfUnitEconomics();
}


/* Commercial model, Revenue Operations, billing and FinOps — strategy specification, not live billing */
function pmPerfCommercial(){
 const refs=[
  ["Serasa Empresas · planos mensais públicos","A página pública apresenta Essencial, Controle e Controle Total como planos mensais; valores exibidos no momento da consulta: R$ 130, R$ 323 e R$ 390/mês. São preços de produtos existentes, não tabela de preço do Agente X.","https://empresas.serasaexperian.com.br/planos-pos"],
  ["Serasa Empresas · pacotes de crédito","A oferta pública combina planos/serviços e pacotes de créditos para consultas avulsas, com validade indicada na página. Referência para testar assinatura + pacote, sem copiar mecânica ou preço automaticamente.","https://empresas.serasaexperian.com.br/pme/melhores-ofertas"],
  ["Asaas · consumo/transação","Referência externa de billing por uso: preço por serviço/uso e tarifas publicadas conforme evento/serviço contratado. Não é recomendação de fornecedor nem benchmark direto de preço de software.","https://www.asaas.com/precos-e-taxas"]
 ];
 const cards=[
  ["Aquisição","Self-service no app Serasa Empresas; cross-sell contextual na base; inside sales para PMEs de maior complexidade; parcerias/contadores/ERPs quando homologados."],
  ["Ativação","Onboarding guiado por CNPJ/tenant; importação segura; primeiro insight; primeira ação revisada; integração com sucesso e medição do time-to-value."],
  ["Retenção","Health score de adoção/valor; onboarding assistido; alertas de baixa utilização; revisão de resultados; suporte e recuperação de conta em risco."],
  ["Expansão","Mais usuários, entidades/CNPJs, integrações autorizadas, capacidade de análise e módulos avançados; oferecer aumento de plano só com valor percebido."]
 ];
 const tiers=[
  ["Essencial · Start","Entrada no ecossistema e visibilidade básica","Assinatura por CNPJ/mês + franquia incluída de tarefas qualificadas","Limite conservador; jornada de cockpit, análises básicas e histórico curto."],
  ["Gestão · Plus","Rotina financeira/recebíveis e preparação de planos","Assinatura + franquia média + pacotes pré-pagos adicionais","Mais usuários, relatórios, cenários, maior cota e integrações elegíveis."],
  ["Avançado · Pro","Operação recorrente com governança e múltiplos fluxos","Assinatura + franquia alta + overage com opt-in","Permissões avançadas, trilha, SLA e integrações/volumes conforme contrato."],
  ["Corporate / parceiro","Redes, franquias, contabilidades e embedded","Contrato anual/mínimo de consumo + volume negociado","Multi-entidade, SSO/RBAC, suporte dedicado, API e governança empresarial."]
 ];
 return '<section class="pm-perf-section"><div class="pm-perf-section-head"><div><h2>Modelo comercial Serasa Experian para PMEs</h2><p class="small">B2B2SMB: Serasa Experian comercializa, fatura e atende; PME é cliente, usuário e titular dos dados. O X deve ser posicionado como add-on/benefício integrado à jornada Serasa Empresas, sujeito a validação de portfólio e pricing.</p></div>'+pmPerfStatus("Modelo proposto · sem contrato","proposal")+'</div>'+
 '<div class="pm-perf-market-alert"><b>Guardrail de portfólio:</b> Serasa Experian já publica planos mensais Essencial, Controle e Controle Total, além de pacotes de créditos para serviços pontuais. A decisão de go-to-market deve considerar bundling, attach rate e canibalização com Descomplica, Recupera e demais ofertas; não lançar uma tabela paralela sem alinhamento do Product Line Owner. Os valores públicos dos planos existentes não são preço sugerido do X. <a href="https://empresas.serasaexperian.com.br/planos-pos" target="_blank" rel="noopener">Planos pós-pagos</a> · <a href="https://empresas.serasaexperian.com.br/pme/melhores-ofertas" target="_blank" rel="noopener">Ofertas PME</a>.</div>'+
 '<div class="pm-perf-audience-grid">'+cards.map(x=>'<article><b>'+x[0]+'</b><p>'+x[1]+'</p></article>').join("")+'</div>'+
 '<h3 class="pm-perf-subtitle">Arquitetura de empacotamento e monetização — hipótese para teste</h3><div class="pm-perf-table-wrap"><table class="pm-perf-table"><thead><tr><th>Pacote</th><th>Job to be done</th><th>Modelo de cobrança</th><th>Entitlement / limites</th></tr></thead><tbody>'+tiers.map(x=>'<tr><td><b>'+x[0]+'</b></td><td>'+x[1]+'</td><td>'+x[2]+'</td><td>'+x[3]+'</td></tr>').join("")+'</tbody></table></div>'+
 '<div class="pm-perf-callout"><b>Recomendação de pricing:</b> testar assinatura fixa por CNPJ/tenant + franquia transparente de tarefas de valor + pacote adicional pré-pago e, apenas com opt-in, excedente pós-pago com teto de gasto. Não cobrar tokens diretamente da PME; traduzir consumo em unidades de tarefa/crédito compreensíveis. Cobrar somente uma tarefa concluída e elegível à cobrança. Erro, timeout, duplicidade, retry interno e fallback não solicitado não geram dupla cobrança. Não vincular preço à negativação, decisão de crédito ou valor recuperado sem revisão jurídica, regulatória e de incentivos.</div>'+
 '<h3 class="pm-perf-subtitle">Funil comercial e Revenue Operations</h3><div class="pm-perf-phase-grid">'+[
 ["Pré-venda","Lead source/UTM, ICP, segmentação por porte/setor, necessidade, consentimento, lead score não discriminatório, qualificação, demonstração e proposta."],
 ["Conversão","Trial/piloto com escopo, owner, critérios de ativação, contrato, preço, franquia, limites, forma de pagamento e política de cancelamento."],
 ["Onboarding","Ativar CNPJ, verificar identidade e papéis, conectar fonte autorizada, tutorial, primeira análise e primeira ação de valor com HITL."],
 ["CS e retenção","Health score, adoção por coorte, uso da franquia, tickets, incidentes, ROI validado e motivos de cancelamento; playbook de recuperação sem dark patterns."],
 ["Expansão","Attach rate, cross-sell elegível, upgrade voluntário, novo CNPJ/unidade, mais seats, integrações e expansão de franquia com consentimento."],
 ["Parceiros","Contadores, ERP e canais; contrato de indicação/revenda, split de receita, atribuição, treinamento, auditoria e suporte L1/L2."]
 ].map((x,i)=>'<article><span>ETAPA 0'+(i+1)+'</span><h3>'+x[0]+'</h3><p>'+x[1]+'</p></article>').join("")+'</div>'+
 '<h3 class="pm-perf-subtitle">Billing, faturamento e cobrança</h3><div class="pm-perf-gates">'+[
 ["Entitlements e catálogo","SKU versionado por plano, limites por CNPJ/tenant, seats, feature flags, franquias, validade, upgrade/downgrade e trial."],
 ["Metering e ledger","Evento de consumo assinado no backend, idempotency key, tenant, SKU, quantidade, timestamp, status, rate card e referência de evidência; ledger imutável e reversões por crédito/estorno."],
 ["Rating e invoice preview","Agrupar consumo por período; aplicar franquia, pacote, excedente permitido, descontos, impostos/tributos e arredondamentos conforme contrato. Exibir prévia antes do fechamento."],
 ["Faturamento e pagamento","Conectar ao billing/ERP homologado da Serasa; gerar documento fiscal e cobrança, conciliar Pix/boleto/cartão ou meio contratado; não armazenar dados de cartão."],
 ["Dunning e inadimplência","Notificação adequada e graduada, grace period, retry com limites, suporte, bloqueio proporcional e política de reativação; não efetuar cobrança duplicada."],
 ["Disputa e cancelamento","Extrato de uso inteligível, contestação, SLA, crédito/estorno, downgrade/encerramento, exportação e retenção conforme contrato/LGPD."]
 ].map((x,i)=>'<div><span>'+('0'+(i+1)).slice(-2)+'</span><div><b>'+x[0]+'</b><p>'+x[1]+'</p></div>'+pmPerfStatus("Controle obrigatório","block")+'</div>').join("")+'</div>'+
 '<div class="pm-perf-callout"><b>Fiscal/contratual:</b> validar emissão de NFS-e, classificação do serviço, tributos, retenção, termos de renovação, reajuste, reembolso e cancelamento com Fiscal/Jurídico. A Receita Federal comunicou em 14/08/2026 obrigatoriedade da NFS-e nacional para ME/EPP do Simples a partir de 01/11/2026 e efeitos de CBS/IBS em 01/01/2027; o emissor e o enquadramento da Serasa precisam de validação própria. <a href="https://www.gov.br/receitafederal/pt-br/assuntos/noticias/2026/agosto/simples-nacional-nfs-e-nacional-sera-obrigatoria-para-me-e-epp-a-partir-de-1o-de-novembro-de-2026/" target="_blank" rel="noopener">Receita Federal · NFS-e nacional</a>.</div>'+
 '<h3 class="pm-perf-subtitle">Simulador de unit economics — preencher com dados aprovados</h3><p class="small">Não contém preço ou custo real. Insira hipóteses do Financeiro/FinOps; valores não são enviados nem persistidos.</p>'+
 '<div class="pm-perf-calculator">'+[
  ["price","Preço mensal por CNPJ (R$)","0"],["accounts","CNPJs ativos pagantes","0"],["llm","Custo IA/LLM por CNPJ/mês (R$)","0"],["data","Dados, API e canais por CNPJ/mês (R$)","0"],["infra","Infra + suporte variável por CNPJ/mês (R$)","0"],["fixed","Opex fixo mensal do produto (R$)","0"],["cac","CAC por novo CNPJ (R$)","0"]
 ].map(x=>'<label>'+x[1]+'<input type="number" min="0" step="0.01" inputmode="decimal" id="pmPerfUnit_'+x[0]+'" value="'+x[2]+'"></label>').join("")+'</div>'+
 '<div class="pm-perf-calculator-results" id="pmPerfUnitResults" aria-live="polite"><b>Preencha os campos com dados reais.</b><p>MRR, ARR, margem bruta, contribuição e CAC payback serão calculados localmente.</p></div>'+
 '<div class="pm-perf-callout"><b>Decisão de preço:</b> medir willingness-to-pay por segmento com pesquisa e experimento; validar valor percebido, elasticidade, attach rate e custo marginal por tarefa. A tabela de planos deve refletir o portfólio completo Serasa e evitar canibalização.</div></section>';
}
function pmPerfUnitEconomics(){
 const get=id=>Math.max(0,Number(document.getElementById("pmPerfUnit_"+id)?.value)||0);
 const price=get("price"),accounts=get("accounts"),llm=get("llm"),data=get("data"),infra=get("infra"),fixed=get("fixed"),cac=get("cac");
 const variable=llm+data+infra, mrr=price*accounts, cogs=variable*accounts, gross=mrr-cogs, gm=mrr>0?gross/mrr*100:null, contribution=gross-fixed, contributionPerAccount=accounts?contribution/accounts:0;
 const payback=contributionPerAccount>0?cac/contributionPerAccount:null;
 const moneyFmt=n=>pmPerfMoney(n);
 const result=document.getElementById("pmPerfUnitResults");if(!result)return;
 result.innerHTML='<div class="pm-perf-result-grid">'+[
  ["MRR",moneyFmt(mrr)],["ARR run-rate",moneyFmt(mrr*12)],["COGS mensal",moneyFmt(cogs)],["Margem bruta",gm===null?"A medir":gm.toFixed(1).replace(".",",")+"%"],["Contribuição após Opex fixo",moneyFmt(contribution)],["CAC payback",payback===null?"A medir":payback.toFixed(1).replace(".",",")+" meses"]
 ].map(x=>'<article><small>'+x[0]+'</small><b>'+x[1]+'</b></article>').join("")+'</div><p class="small">COGS considera IA/LLM + dados/APIs/canais + infraestrutura/suporte variável. Contribuição = receita − COGS − Opex fixo. CAC payback usa contribuição por CNPJ e é apenas uma aproximação; incluir margem, impostos, descontos, inadimplência, comissões e coortes antes de decidir preço.</p>';
}
function pmPerfOpsAI(){
 const domains=[
 ["MLOps · ciclo de modelos","Data/feature lineage; dataset e label versionados; model registry; validação de drift, bias e performance por segmento; shadow/canary; rollback por model ID; champion/challenger e aprovação de domínio."],
 ["LLMOps · camada de agente","Prompt registry/versionamento; model/provider routing; tool schema e allowlist; RAG/data lineage; eval sets por tarefa/risco; red team; guardrails de entrada/saída; fallback explícito; cache; budgets e rate limits."],
 ["Observabilidade ponta a ponta","Trace único correlaciona API → agente → modelo → tools → banco → HITL → outcome. Métricas por tenant/plan/feature/model/prompt/version/environment, sem PII em labels de alta cardinalidade."],
 ["FinOps e chargeback interno","Tokens input/output/cached/reasoning quando disponíveis; tool calls, embeddings, storage, egress, data provider, retries, infra e suporte; preço vigente por modelo e região; alocação por tarefa bem-sucedida e tenant."],
 ["Qualidade online","Amostragem de traces, annotation humana, groundedness, factualidade, task success, tool success, prompt injection, refusals, overrides e reclamações; revisão de incidentes e atualização do eval set."],
 ["Governança e privacidade","Minimização, pseudonimização, retenção, criptografia, RBAC, segregação tenant, consentimento/base legal, DPA, fornecedores, transferência internacional, opt-out e RIPD quando aplicável."]
 ];
 const alerts=[
 ["Custo por tarefa acima do budget","Throttle/rotear modelo mais econômico, limitar contexto, cache autorizado, rever prompt e avaliar qualidade antes de trocar modelo."],
 ["Latência P95/P99 ou erro acima do SLO","Circuit breaker, timeout, retry limitado e idempotente, fallback claramente identificado e status para o cliente."],
 ["Qualidade / groundedness degradou","Pausar rollout do prompt/modelo, rever traces, fazer replay offline, regressão e aprovação de SMEs."],
 ["Tenant com consumo fora do perfil","Anomaly detection, rate limit, revisão de abuso/credencial e contato proativo; nunca interromper sem policy e grace period."],
 ["Falha de metering ou ledger","Fail closed para faturamento variável: registrar em buffer seguro e reconciliation; não emitir cobrança baseada em evento incompleto/duplicado."],
 ["Incidente de dados ou guardrail HITL","Bloquear função afetada, preservar evidência redigida, acionar Security/Privacy e processo de incident response."]
 ];
 return '<section class="pm-perf-section"><div class="pm-perf-section-head"><div><h2>MLOps, LLMOps, observabilidade e FinOps</h2><p class="small">Arquitetura alvo para produção multi-tenant da Serasa Experian. Instrumentação de consumo real ainda requer backend, eventos, data platform e conectores corporativos.</p></div>'+pmPerfStatus("Blueprint de produção","proposal")+'</div>'+
 '<div class="pm-perf-market-alert"><b>Separar três razões de medir:</b> (1) qualidade/serviço para o cliente; (2) custo e uso por tenant para FinOps; (3) unidades de cobrança para faturamento. Um evento pode alimentar os três, mas suas regras, arredondamentos, retenção e reconciliação não podem ser confundidos.</div>'+
 '<div class="pm-perf-phase-grid">'+domains.map((x,i)=>'<article><span>DOMÍNIO 0'+(i+1)+'</span><h3>'+x[0]+'</h3><p>'+x[1]+'</p></article>').join("")+'</div>'+
 '<h3 class="pm-perf-subtitle">Pipeline técnico de dados e billing</h3>'+
 '<div class="pm-perf-pipeline">'+["API Gateway / Agent Runtime","OpenTelemetry traces + usage events","Event stream / durable queue","Usage ledger imutável + deduplicação","Rating / entitlement / invoice preview","Data warehouse / FinOps / BI","Billing ERP / fiscal / cobrança"].map((x,i)=>'<div><span>'+(i+1)+'</span><b>'+x+'</b></div>').join("")+'</div>'+
 '<div class="pm-perf-callout"><b>Campos mínimos do evento:</b> event_id, idempotency_key, tenant_id pseudonimizado, contract_id, plan/SKU, feature, operation, request/trace_id, timestamp, status, billable flag/reason, input/output/cached tokens quando retornados, model/provider/version, prompt version, tool name/version, retry count, duration, cost currency/value and pricing table version. Nunca colocar prompt bruto, CNPJ/CPF, nome, e-mail ou conteúdo de recebíveis em labels métricas; evidências detalhadas ficam em repositório restrito, redigido e com retenção.</div>'+
 '<h3 class="pm-perf-subtitle">Monitoramento e gestão de incidentes</h3><div class="pm-perf-gates">'+alerts.map((x,i)=>'<div><span>'+("0"+(i+1)).slice(-2)+'</span><div><b>'+x[0]+'</b><p>'+x[1]+'</p></div>'+pmPerfStatus("Alerta/runbook","measure")+'</div>').join("")+'</div>'+
 '<h3 class="pm-perf-subtitle">Métricas operacionais e de qualidade</h3><div class="pm-perf-audience-grid">'+[
 ["Consumo","Tokens reais e billable, requests, tool calls, retries, cache hit, tokens por tarefa e consumo por CNPJ/tenant."],
 ["Custo","R$/tarefa concluída, R$/sessão, R$/tenant, custo por modelo/provider, custo de dados, infra, observabilidade e suporte."],
 ["Performance","P50/P95/P99 end-to-end, time-to-first-token, duração por tool, erro, timeout, throughput e disponibilidade."],
 ["Qualidade","Task success, groundedness, factualidade, tool selection, override, fallback, reclamação, resposta sem fonte e risco."],
 ["Financeiro","MRR/ARR, gross/contribution margin, ARPA, CAC payback, churn, GRR/NRR, desconto, crédito/estorno e revenue leakage."],
 ["Cliente","Ativação, TTV, uso de franquia, renovação, CSAT/NPS/CES, cancelamento, motivo, reativação e expansão."]
 ].map(x=>'<article><b>'+x[0]+'</b><p>'+x[1]+'</p></article>').join("")+'</div>'+
 '<h3 class="pm-perf-subtitle">Maturidade e rollout de modelos</h3><ol class="pm-perf-experiment-steps"><li>Offline: datasets de referência, avaliação determinística, SMEs, segurança, custo e qualidade baseline.</li><li>Shadow: executar versão candidata sem afetar recomendação/decisão, comparar outcomes e consumo.</li><li>Canary: pequena coorte interna/PME autorizada com feature flag, budget e rollback.</li><li>Gradual rollout: aumentar grupos somente quando SLO, custo por tarefa e guardrails se mantiverem estáveis.</li><li>Post-release: traces amostrados, revisão humana, monitoramento de drift, feedback, incidentes e retraining/re-prompt sob controle de versão.</li></ol>'+
 '<p class="small">Referências técnicas: OpenTelemetry GenAI semantic conventions para token usage e duração; MLflow Tracing/Evaluation para traces e avaliação contínua; AWS SaaS Lens para separar consumo por tenant de billing/usage events. Consultar fontes e versões na documentação comercial.</p></section>';
}
