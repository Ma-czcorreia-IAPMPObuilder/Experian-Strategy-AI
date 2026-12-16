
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
  const coverage=snap.openingCash/snap.shortTermPayables;
  const overduePct=snap.overdue/snap.totalReceivables*100;
  const ranked=portfolio.map(r=>({item:r,signal:riskSignal(r)})).sort((a,b)=>b.signal.score-a.signal.score);
  const topClients=portfolio.slice().sort((a,b)=>b.amount-a.amount).slice(0,3);
  const top=topClients[0],risk=ranked[0];
  const actionCount=actionPlans.reduce((n,p)=>n+(p.actions||[]).filter(a=>!/conclu|feito|cancelado/i.test(a.status||"")).length,0);
  const pending=insightRecommendations.filter(x=>/aguardando|revisão|pendente/i.test(x.status||""));
  const plans=actionPlans.slice().sort((a,b)=>({Crítica:0,Alta:1,Média:2,Baixa:3}[a.priority]??4)-({Crítica:0,Alta:1,Média:2,Baixa:3}[b.priority]??4));
  const widgets={
    cash:homeDashWidget("cash","Saúde do caixa",coverage<1?"Atenção":"Acompanhar",
      '<div class="home-dash-pair"><div><small>Caixa inicial</small><strong>'+money(snap.openingCash)+'</strong></div><div><small>Cobertura de obrigações</small><strong class="'+(coverage<1?"bad":"good")+'">'+coverage.toFixed(2).replace(".",",")+'x</strong></div></div>'+
      '<p>A cobertura considera compromissos dos próximos 15 dias. Recebíveis vencidos representam '+overduePct.toFixed(1).replace(".",",")+'% da carteira total.</p>'+
      '<div class="home-dash-guidance"><b>Orientação:</b> confirme recebimentos, negocie prazos e revise o cenário conservador antes de assumir novas parcelas.</div>',
      "finance","Analisar fluxo de caixa"),
    customers:homeDashWidget("customers","Clientes e recebíveis",portfolio.length+" PMEs sintéticas na amostra",
      '<div class="home-dash-leader"><div><small>Maior exposição vencida</small><b>'+esc(top.client)+'</b></div><strong>'+money(top.amount)+'</strong></div>'+
      topClients.map(r=>'<div class="list-row"><span>'+esc(r.client)+' · '+esc(portfolioTimingLabel(r))+'</span><b>'+money(r.amount)+'</b></div>').join("")+
      '<p class="small">Saldo vencido total: '+money(snap.overdue)+'. Dados sintéticos.</p>',
      "receivables","Ver carteira de clientes"),
    risk:homeDashWidget("risk","Risco prioritário",risk.signal.level+" · sinal operacional",
      '<div class="home-dash-leader"><div><small>Cliente para revisar</small><b>'+esc(risk.item.client)+'</b></div><strong>'+risk.signal.score+'/100</strong></div>'+
      '<p>'+esc(portfolioTimingLabel(risk.item))+' · exposição de '+money(risk.item.amount)+'. Índice operacional demonstrativo, não score ou probabilidade de inadimplência.</p>'+
      '<div class="home-dash-guidance"><b>Orientação:</b> '+(risk.item.dispute?"validar documentos e resolver a contestação antes de retomar cobrança.":risk.item.days>=21?"validar entrega, aceite e eventuais disputas antes de novo contato.":risk.item.days===0?"acompanhar vencimento e evitar contato antecipado.":"confirmar previsão de pagamento e registrar compromisso de forma consultiva.")+'</div>',
      "risk","Abrir análise de riscos"),
    credit:homeDashWidget("credit","Crédito e endividamento","Decisão financeira",
      '<p>Compare a parcela com o fluxo conservador e avalie CET, IOF, tarifas, seguros, garantias e prazo antes de contratar ou renegociar.</p>'+
      '<div class="home-dash-guidance"><b>Ponto de atenção:</b> a menor taxa nominal não garante o menor custo total. Preserve uma reserva operacional.</div>',
      "finance","Comparar cenários de crédito"),
    actions:homeDashWidget("actions","Planos de ações",actionCount+" ações pendentes",
      '<div class="home-dash-kpi">'+actionPlans.length+'<small>planos acompanháveis</small></div>'+
      '<p><b>Plano prioritário:</b> '+esc(plans[0]?plans[0].title:"Nenhum plano cadastrado")+'</p>'+
      '<p>Revise responsáveis, prazos e valores. Aprovação demonstrativa não executa ações externas.</p>',
      "plans","Revisar planos"),
    decisions:homeDashWidget("decisions","Decisões e recomendações",pending.length+" aguardando revisão",
      '<div class="home-dash-kpi">'+pending.length+'<small>recomendações para revisão humana</small></div>'+
      '<p><b>Próxima recomendação:</b> '+esc(pending[0]?pending[0].title:"Nenhuma pendente")+'</p>'+
      '<p>Edite, aprove, rejeite ou solicite contraproposta antes de transformar recomendações em planos.</p>',
      "chat","Revisar com X"),
    integrations:homeDashWidget("integrations","Integrações e disponibilidade","Status consultado sob demanda",
      '<div class="home-dash-status"><span>Backend / agente</span><b id="homeDashHealth">'+esc(homeDashRuntime.health)+'</b></div>'+
      '<div class="home-dash-status"><span>Banco Central / SGS</span><b id="homeDashBcb">'+esc(homeDashRuntime.bcb)+'</b></div>'+
      '<p class="small">A SGS oferece contexto macroeconômico. Se estiver indisponível, o sistema não inventa uma taxa.</p>',
      "integrations","Ver integrações"),
    metrics:homeDashWidget("metrics","Indicadores e governança","Controle humano",
      '<div class="home-dash-pair"><div><small>Ações externas executadas</small><strong class="good">0</strong></div><div><small>Revisões pendentes</small><strong>'+(pending.length+actionCount)+'</strong></div></div>'+
      '<p>Acompanhe adoção, qualidade das recomendações, esforço operacional e guardrails. ROI e resultados são demonstrativos.</p>',
      "metrics","Abrir métricas")
  };
  const body=homeDashConfig.order.filter(id=>homeDashConfig.visible[id]).map(id=>widgets[id]).join("");
  const headline=coverage<1?
    "Atenção ao capital de giro: o caixa demonstrativo cobre "+coverage.toFixed(2).replace(".",",")+"x dos compromissos considerados. Priorize entradas confirmadas e revise o cenário conservador.":
    actionCount+" ações aguardam acompanhamento. Confira prazos, responsáveis e recebimentos prioritários.";
  return '<div class="page-hero home-dash-hero"><div><span class="home-dash-overline">PAINEL EXECUTIVO DA PME</span>'+
    '<h2>Bom dia! Vamos organizar as prioridades do negócio?</h2><p>'+headline+'</p>'+
    '<div class="actions-row"><button class="btn" data-go="'+(coverage<1?"finance":"plans")+'">'+(coverage<1?"Revisar saúde financeira":"Acompanhar plano prioritário")+'</button>'+
    '<button class="btn secondary home-dash-hero-secondary" data-go="chat">Conversar com X</button></div></div>'+
    '<img src="/assets/avatar_x/Avatar_X_2D_Principal.png" alt="Agente X"></div>'+
    '<div class="home-dash-toolbar"><div><b>Visão de hoje</b><span id="homeDashUpdatedAt" class="small">Indicadores calculados a partir da amostra demonstrativa.</span></div>'+
    '<div class="actions-row"><button class="btn secondary" id="homeDashToggle">⚙ Personalizar painéis</button><button class="btn" id="homeDashRefresh">↻ Atualizar indicadores</button></div></div>'+
    renderDashboardSettings()+
    '<div class="home-dash-grid">'+(body||'<div class="card">Todos os painéis estão ocultos. Use Personalizar painéis para restaurar os indicadores.</div>')+'</div>'+
    '<p class="small">Dados sintéticos. Recomendações apoiam a análise; decisões financeiras e de crédito permanecem sob responsabilidade humana. Preferências salvas somente neste navegador.</p>';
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
