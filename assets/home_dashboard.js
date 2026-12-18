
const HOME_DASH_STORE = "experian_strategy_ai_dashboard_v1";
const HOME_DASH_DEFAULTS = ["cash","customers","risk","credit","actions","decisions","integrations","metrics"];
const HOME_DASH_LABELS = {
  cash:"Saúde do caixa", customers:"Clientes e recebíveis", risk:"Risco prioritário",
  credit:"Crédito e endividamento", actions:"Planos de ações", decisions:"Decisões pendentes",
  integrations:"Integrações", metrics:"Indicadores e governança"
};
let homeDashRuntime = {health:"Ainda não verificado",bcb:"Ainda não verificado",checked:false};
function homeDashLoad(){
  try {
    const saved=JSON.parse(localStorage.getItem(HOME_DASH_STORE)||"null");
    const order=Array.isArray(saved && saved.order)?saved.order.filter(x=>HOME_DASH_DEFAULTS.includes(x)):[];
    HOME_DASH_DEFAULTS.forEach(x=>{if(!order.includes(x))order.push(x);});
    const visible={};
    HOME_DASH_DEFAULTS.forEach(x=>{visible[x]=saved && saved.visible && typeof saved.visible[x]==="boolean"?saved.visible[x]:true;});
    return {order:order,visible:visible};
  } catch(e) {
    return {order:HOME_DASH_DEFAULTS.slice(),visible:Object.fromEntries(HOME_DASH_DEFAULTS.map(x=>[x,true]))};
  }
}
let homeDashConfig=homeDashLoad();
function homeDashSave(){
  try { localStorage.setItem(HOME_DASH_STORE,JSON.stringify(homeDashConfig)); return true; }
  catch(e) { toast("Não foi possível salvar as preferências neste navegador."); return false; }
}
function homeDashWidget(id,title,tag,body,route,cta){
  return '<article class="home-dash-widget card" data-home-widget="'+id+'">'+
    '<div class="home-dash-widget-head"><div><h2>'+title+'</h2><span class="home-dash-tag">'+tag+'</span></div></div>'+
    '<div class="home-dash-body">'+body+'</div>'+
    '<div class="home-dash-footer"><button type="button" class="btn secondary" data-go="'+route+'">'+cta+' →</button></div></article>';
}
function renderDashboardSettings(){
  const rows=homeDashConfig.order.map((id,i)=>
    '<div class="home-dash-setting" data-home-setting="'+id+'">'+
    '<label><input type="checkbox" data-home-visible="'+id+'" '+(homeDashConfig.visible[id]?'checked':'')+'> '+HOME_DASH_LABELS[id]+'</label>'+
    '<span><button class="btn secondary" type="button" data-home-move="up" '+(i===0?'disabled':'')+'>↑</button> '+
    '<button class="btn secondary" type="button" data-home-move="down" '+(i===homeDashConfig.order.length-1?'disabled':'')+'>↓</button></span></div>'
  ).join("");
  return '<section id="homeDashSettings" class="card home-dash-settings hidden"><h2>Personalizar seus painéis</h2>'+
    '<p class="small">Selecione os módulos e organize a ordem de leitura. As preferências ficam salvas somente neste navegador.</p>'+
    rows+'<div class="actions-row"><button class="btn" id="homeDashSave">Salvar personalização</button>'+
    '<button class="btn secondary" id="homeDashReset">Restaurar padrão</button></div></section>';
}
function renderDashboard(){
  const snap=financeSnapshot();
  const total=Math.max(1,snap.totalReceivables);
  const overdueRows=portfolio.filter(r=>r.days>0);
  const currentRows=portfolio.filter(r=>r.days===0);
  const overdue=overdueRows.reduce((sum,r)=>sum+r.amount,0);
  const current=currentRows.reduce((sum,r)=>sum+r.amount,0);
  const overdueShare=overdue/total*100;
  const coverage=snap.shortTermPayables>0?snap.openingCash/snap.shortTermPayables:0;
  const pct=(value,base)=>base>0?Math.max(0,Math.min(100,value/base*100)):0;
  const fmtPct=value=>Number(value||0).toFixed(1).replace(".",",")+"%";
  const bar=(value,max,kind="")=>'<div class="hd-bar '+kind+'"><span style="width:'+pct(value,max).toFixed(1)+'%"></span></div>';
  const aging=[
    {label:"1–15 dias",rows:overdueRows.filter(r=>r.days<=15)},
    {label:"16–30 dias",rows:overdueRows.filter(r=>r.days>15&&r.days<=30)},
    {label:"31+ dias",rows:overdueRows.filter(r=>r.days>30)}
  ].map(x=>({label:x.label,count:x.rows.length,value:x.rows.reduce((s,r)=>s+r.amount,0)}));
  const sectorTotals={};
  portfolio.forEach(r=>{const key=r.sector||"Outros";sectorTotals[key]=(sectorTotals[key]||0)+r.amount;});
  const sectors=Object.entries(sectorTotals).sort((a,b)=>b[1]-a[1]).slice(0,5);
  const maxSector=Math.max(1,...sectors.map(x=>x[1]));
  const ranked=portfolio.map(r=>({item:r,signal:riskSignal(r)})).sort((a,b)=>b.signal.score-a.signal.score);
  const topRisk=ranked.slice(0,4);
  const plans=Array.isArray(actionPlans)?actionPlans:[];
  const pendingPlans=plans.filter(p=>!/aprovad|rejeitad|conclu|encerrad/i.test(p.status||""));
  const approvedPlans=plans.filter(p=>/aprovad/i.test(p.status||""));
  const rejectedPlans=plans.filter(p=>/rejeitad/i.test(p.status||""));
  const openActions=actionPlans.reduce((n,p)=>n+(Array.isArray(p.actions)?p.actions.filter(a=>!/conclu|feito|cancelado/i.test(a.status||"")).length:0),0);
  const pendingInsights=insightRecommendations.filter(x=>/aguardando|revisão|pendente/i.test(x.status||""));
  const disputes=portfolio.filter(r=>r.dispute);
  const scenarios=[
    {name:"Conservador",value:snap.openingCash+current*.72+overdue*.15-snap.operatingOutflows*1.08,caption:"72% vincendos · 15% vencidos"},
    {name:"Base",value:snap.openingCash+current*.90+overdue*.35-snap.operatingOutflows,caption:"90% vincendos · 35% vencidos"},
    {name:"Favorável",value:snap.openingCash+current*.97+overdue*.55-snap.operatingOutflows*.96,caption:"97% vincendos · 55% vencidos"}
  ];
  const maxScenario=Math.max(1,...scenarios.map(x=>Math.abs(x.value)));
  const statusLabel=homeDashRuntime.checked?homeDashRuntime.health:"Ainda não verificado";
  const bcbLabel=homeDashRuntime.checked?homeDashRuntime.bcb:"Ainda não verificado";
  const widgets={
    cash:homeDashWidget("cash","Caixa e cenários","Premissas · 30 dias",
      '<div class="hd-scenario-list">'+scenarios.map((x,i)=>'<div class="hd-scenario"><div class="hd-scenario-head"><b>'+x.name+'</b><strong class="'+(x.value>=0?"good":"bad")+'">'+money(x.value)+'</strong></div>'+bar(Math.abs(x.value),maxScenario,i===1?"proposed":"")+'<small>'+x.caption+'</small></div>').join("")+'</div>'+
      '<div class="hd-note"><b>Cobertura imediata:</b> '+coverage.toFixed(2).replace(".",",")+'x · caixa inicial dividido por obrigações de curto prazo.</div>'+
      '<p class="small">Cenários determinísticos e sintéticos; não são previsão, liquidez observada ou oferta de crédito.</p>',
      "finance","Abrir Financeiro"),
    customers:homeDashWidget("customers","Carteira de recebíveis",portfolio.length+" PMEs sintéticas",
      '<div class="hd-kpi-pair"><div><small>Valor total</small><strong>'+money(total)+'</strong></div><div><small>Em atraso</small><strong class="bad">'+money(overdue)+'</strong></div></div>'+
      '<div class="hd-stacked"><span style="width:'+overdueShare.toFixed(1)+'%"></span><i style="width:'+(100-overdueShare).toFixed(1)+'%"></i></div>'+
      '<div class="hd-legend"><span><i class="overdue"></i> Vencidos '+fmtPct(overdueShare)+'</span><span><i class="current"></i> A vencer '+fmtPct(100-overdueShare)+'</span></div>'+
      '<div class="hd-subtitle">Envelhecimento dos vencidos</div>'+aging.map(x=>'<div class="hd-aging-row"><span>'+x.label+' <small>('+x.count+')</small></span>'+bar(x.value,Math.max(1,overdue))+'<b>'+money(x.value)+'</b></div>').join("")+
      '<div class="hd-subtitle">Concentração por setor · carteira completa</div>'+sectors.map(([sector,value])=>'<div class="hd-aging-row"><span>'+esc(sector)+'</span>'+bar(value,maxSector,"proposed")+'<b>'+money(value)+'</b></div>').join("")+
      '<p class="small">'+overdueRows.length+' títulos vencidos · '+currentRows.length+' a vencer. A amostra não representa uma carteira real.</p>',
      "receivables","Explorar recebíveis"),
    risk:homeDashWidget("risk","Risco operacional","Sinais explicáveis · não é score de crédito",
      topRisk.map(({item:r,signal},i)=>'<div class="hd-risk-row"><div class="hd-risk-index">'+(i+1)+'</div><div class="hd-risk-main"><b>'+esc(r.client)+'</b><small>'+esc(signal.level)+' · '+(r.dispute?"contestação aberta":portfolioTimingLabel(r))+'</small>'+bar(signal.score,100,signal.score>=70?"risk-high":"")+'</div><strong>'+signal.score+'/100</strong></div>').join("")+
      '<div class="hd-note">'+disputes.length+' caso(s) com contestação: conciliar evidências antes de retomar cobrança.</div>',
      "risk","Abrir Análises de Riscos"),
    credit:homeDashWidget("credit","Crédito e endividamento",coverage<1?"Cobertura abaixo de 1x":"Cobertura de caixa",
      '<div class="hd-kpi-pair"><div><small>Caixa inicial</small><strong>'+money(snap.openingCash)+'</strong></div><div><small>Obrigações curtas</small><strong>'+money(snap.shortTermPayables)+'</strong></div></div>'+
      '<div class="hd-coverage"><div><span>Índice de cobertura</span><b class="'+(coverage<1?"bad":"good")+'">'+coverage.toFixed(2).replace(".",",")+'x</b></div>'+bar(Math.min(coverage,1),1,coverage<1?"risk-high":"proposed")+'</div>'+
      '<p class="small">Compare capacidade de pagamento e custo total antes de assumir compromissos. O simulador não inclui CET, IOF, tarifas ou seguros.</p>',
      "finance","Comparar cenários financeiros"),
    actions:homeDashWidget("actions","Planos e execução",plans.length+" planos locais",
      '<div class="hd-kpi-pair"><div><small>Ações em aberto</small><strong>'+openActions+'</strong></div><div><small>Planos aguardando</small><strong>'+pendingPlans.length+'</strong></div></div>'+
      '<div class="hd-decision-strip"><span><b>'+approvedPlans.length+'</b><small>Aprovados</small></span><span><b>'+pendingPlans.length+'</b><small>Em revisão</small></span><span><b>'+rejectedPlans.length+'</b><small>Rejeitados</small></span></div>'+
      '<p><b>Plano prioritário:</b> '+esc(pendingPlans[0]?.title||plans[0]?.title||"Nenhum plano selecionado")+'</p>'+
      '<p class="small">Aprovações e histórico desta versão são locais; não disparam tarefas ou comunicações externas.</p>',
      "plans","Gerenciar planos"),
    decisions:homeDashWidget("decisions","Decisões pendentes",pendingInsights.length+" recomendações para revisão",
      '<div class="hd-highlight-number">'+pendingInsights.length+'</div>'+
      '<p><b>Próxima recomendação:</b> '+esc(pendingInsights[0]?.title||"Nenhuma pendente")+'</p>'+
      '<div class="hd-note">X recomenda e prepara. A pessoa responsável edita, aprova, rejeita ou solicita contraproposta. HITL permanece obrigatório.</div>',
      "chat","Revisar com X"),
    integrations:homeDashWidget("integrations","Integrações e disponibilidade","Verificação sob demanda",
      '<div class="hd-integration"><span>Backend / agente</span><b>'+esc(statusLabel)+'</b></div><div class="hd-integration"><span>Banco Central / SGS 432</span><b>'+esc(bcbLabel)+'</b></div>'+
      '<p class="small">BrasilAPI é teste público de conectividade. SGS é contexto macroeconômico; a taxa não é usada como score ou previsão.</p>',
      "integrations","Ver integrações"),
    metrics:homeDashWidget("metrics","Indicadores e governança","Demonstração · sem telemetria de clientes",
      '<div class="hd-kpi-pair"><div><small>Dados de clientes reais</small><strong>0</strong></div><div><small>Ações externas</small><strong class="good">0</strong></div></div>'+
      '<p>O piloto deve instrumentar ativação, tempo até primeira ação, aprovação, resultado conciliado, NPS/CSAT, custo por tarefa e reclamações.</p>'+
      '<div class="hd-note"><b>North Star:</b> carteiras elegíveis com ação aprovada e resultado conciliado na janela.</div>',
      "performance","Abrir Gestão & Performance")
  };
  const body=homeDashConfig.order.filter(id=>homeDashConfig.visible[id]).map(id=>widgets[id]).join("");
  const heroHeadline=coverage<1
    ?"Atenção: o caixa demonstrativo cobre "+coverage.toFixed(2).replace(".",",")+"x das obrigações de curto prazo. Revise os recebimentos previstos e o cenário conservador."
    :"A carteira contém "+overdueRows.length+" títulos vencidos. Priorize por valor, atraso, contestação e contexto antes de qualquer contato.";
  const kpis=
    '<section class="hd-kpi-strip">'+
    '<div class="hd-stat"><small>PMEs na amostra</small><strong>'+portfolio.length+'</strong><em>100% sintéticas</em></div>'+
    '<div class="hd-stat"><small>Recebíveis totais</small><strong>'+money(total)+'</strong><em>'+currentRows.length+' títulos a vencer</em></div>'+
    '<div class="hd-stat attention"><small>Exposição vencida</small><strong>'+money(overdue)+'</strong><em>'+fmtPct(overdueShare)+' da carteira</em></div>'+
    '<div class="hd-stat"><small>Decisões pendentes</small><strong>'+(pendingPlans.length+pendingInsights.length)+'</strong><em>'+openActions+' ações em acompanhamento</em></div>'+
    '</section>';
  return '<div class="page-hero home-dash-hero"><div><span class="home-dash-overline">EXPERIAN STRATEGY AI · COCKPIT EXECUTIVO</span>'+
    '<h2>Da carteira à decisão, com X.</h2><p>'+heroHeadline+'</p>'+
    '<div class="actions-row"><button class="btn" data-go="'+(coverage<1?"finance":"receivables")+'">'+(coverage<1?"Revisar saúde financeira":"Priorizar recebíveis")+'</button>'+
    '<button class="btn secondary home-dash-hero-secondary" data-go="chat">Conversar com X</button></div></div>'+
    '<img src="/assets/avatar_x/Avatar_X_2D_Principal.png" alt="Agente X"></div>'+
    kpis+
    '<div class="home-dash-toolbar"><div><b>Leitura executiva da carteira</b><span id="homeDashUpdatedAt" class="small">Indicadores calculados da fonte sintética compartilhada.</span></div>'+
    '<div class="actions-row"><button class="btn secondary" id="homeDashToggle">⚙ Personalizar painéis</button><button class="btn" id="homeDashRefresh">↻ Atualizar integrações</button></div></div>'+
    renderDashboardSettings()+
    '<div class="home-dash-grid">'+(body||'<div class="card">Todos os painéis estão ocultos. Use Personalizar painéis para restaurar os indicadores.</div>')+'</div>'+
    '<div class="hd-footer-note">Fonte: data/demo_portfolio.json · versão '+esc(portfolioMetadata?.version||"demo")+'. Todos os valores são sintéticos. Indicadores de adoção, receita, NPS, churn e ROI aguardam telemetria e piloto real.</div>';
}
function bindHomeDashboard(){
  const toggle=document.getElementById("homeDashToggle");
  if(toggle)toggle.onclick=()=>document.getElementById("homeDashSettings")?.classList.toggle("hidden");
  document.querySelectorAll("[data-home-move]").forEach(btn=>btn.onclick=()=>{
    const row=btn.closest("[data-home-setting]"),dir=btn.dataset.homeMove;
    if(dir==="up"&&row.previousElementSibling)row.parentNode.insertBefore(row,row.previousElementSibling);
    if(dir==="down"&&row.nextElementSibling)row.parentNode.insertBefore(row.nextElementSibling,row);
    const rows=[...document.querySelectorAll("[data-home-setting]")];
    rows.forEach((r,i)=>r.querySelectorAll("[data-home-move]").forEach(b=>b.disabled=(b.dataset.homeMove==="up"&&i===0)||(b.dataset.homeMove==="down"&&i===rows.length-1)));
  });
  const save=document.getElementById("homeDashSave");
  if(save)save.onclick=()=>{
    const rows=[...document.querySelectorAll("[data-home-setting]")];
    homeDashConfig.order=rows.map(r=>r.dataset.homeSetting);
    homeDashConfig.visible={};
    rows.forEach(r=>homeDashConfig.visible[r.dataset.homeSetting]=!!r.querySelector("[data-home-visible]")?.checked);
    homeDashSave();render();toast("Painel personalizado salvo neste navegador.");
  };
  const reset=document.getElementById("homeDashReset");
  if(reset)reset.onclick=()=>{homeDashConfig={order:HOME_DASH_DEFAULTS.slice(),visible:Object.fromEntries(HOME_DASH_DEFAULTS.map(x=>[x,true]))};homeDashSave();render();toast("Painel padrão restaurado.");};
  const refresh=document.getElementById("homeDashRefresh");
  if(refresh)refresh.onclick=()=>refreshHomeDashRuntime(true);
}
async function refreshHomeDashRuntime(announce=false){
  homeDashRuntime.checked=true;
  const btn=document.getElementById("homeDashRefresh");
  if(btn){btn.disabled=true;btn.textContent="Atualizando…";}
  const [h,b]=await Promise.allSettled([
    fetch("/api/health").then(r=>r.json().then(data=>({ok:r.ok,data}))),
    fetch("/api/selic").then(async r=>({ok:r.ok,data:await r.json().catch(()=>({}))}))
  ]);
  homeDashRuntime.health=h.status==="fulfilled"&&h.value.ok&&h.value.data.status==="ok"?"Backend operacional":"Backend indisponível";
  if(b.status==="fulfilled"&&b.value.ok&&b.value.data.available)homeDashRuntime.bcb="Consulta pública disponível";
  else homeDashRuntime.bcb=b.status==="fulfilled"&&b.value.data.code==="bcb_future_date"?"Indisponível · dado futuro bloqueado":"Indisponível · consultar Integrações";
  const hs=document.getElementById("homeDashHealth"),bs=document.getElementById("homeDashBcb");
  if(hs)hs.textContent=homeDashRuntime.health;if(bs)bs.textContent=homeDashRuntime.bcb;
  const stamp=document.getElementById("homeDashUpdatedAt");
  if(stamp)stamp.textContent="Última verificação: "+new Date().toLocaleString("pt-BR");
  if(btn){btn.disabled=false;btn.textContent="↻ Atualizar indicadores";}
  if(announce)toast("Indicadores e status das integrações atualizados.");
}
