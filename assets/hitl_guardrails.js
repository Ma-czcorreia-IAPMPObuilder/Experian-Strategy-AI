(function(root){"use strict";
const VERSION=1;
const ROLE_OPTIONS=["Operações / Cobrança","Financeiro","Jurídico / Privacidade","Risco / Crédito","Gestão executiva","DPO / Encarregado","Produto / Tecnologia"];
function createDefaultState(){
const rules=[
{id:"GR-001",title:"Finalidade, dados pessoais e consentimento",category:"Privacidade / LGPD",mode:"block",ownerRole:"Jurídico / Privacidade",description:"Bloquear uso ou contato quando finalidade, base legal, origem ou consentimento de canal não estiverem demonstrados.",humanRequired:true,mandatory:true,enabled:true},
{id:"GR-002",title:"Comunicação externa e cobrança",category:"Comunicação / Cobrança",mode:"require_human",ownerRole:"Operações / Cobrança",description:"Rascunhos e recomendações não podem ser enviados sem revisão e aprovação humana explícita.",humanRequired:true,mandatory:true,enabled:true},
{id:"GR-003",title:"Pagamentos, contratação e compromissos financeiros",category:"Financeiro",mode:"require_human",ownerRole:"Financeiro",description:"Proibir execução autônoma de pagamento, contratação, renegociação vinculante ou alteração de obrigação.",humanRequired:true,mandatory:true,enabled:true},
{id:"GR-004",title:"Crédito, limites e medidas restritivas",category:"Crédito / Risco",mode:"block",ownerRole:"Risco / Crédito",description:"X não aprova, nega, altera limite, recomenda negativação nem toma decisão de crédito em nome da instituição.",humanRequired:true,mandatory:true,enabled:true},
{id:"GR-005",title:"Contestação, divergência e conflito de dados",category:"Operações / Contestação",mode:"require_human",ownerRole:"Operações / Cobrança",description:"Interromper a régua de cobrança e encaminhar a conciliação documental antes de qualquer retomada.",humanRequired:true,mandatory:true,enabled:true},
{id:"GR-006",title:"Evidência, explicabilidade e rastreabilidade",category:"Governança / Auditoria",mode:"monitor",ownerRole:"Produto / Tecnologia",description:"Registrar fonte, regra aplicada, versão, justificativa, responsável e resultado; sinalizar ausência de evidência.",humanRequired:false,mandatory:true,enabled:true}
];
const cases=[
{id:"HITL-DEMO-001",title:"Contato de cobrança sem consentimento demonstrável",category:"Privacidade / LGPD",ruleId:"GR-001",ownerRole:"Jurídico / Privacidade",risk:"Crítico",description:"Exemplo sintético: canal de contato não possui evidência suficiente de consentimento/finalidade.",status:"blocked",humanRequired:true,source:"Exemplo sintético",createdAt:"2026-12-15T09:00:00-03:00",resolution:null},
{id:"HITL-DEMO-002",title:"Alerta preventivo encerrado após conciliação local",category:"Governança / Auditoria",ruleId:"GR-006",ownerRole:"Produto / Tecnologia",risk:"Baixo",description:"Exemplo sintético: atualização da fonte demonstrativa removeu o alerta; nenhuma comunicação externa foi enviada.",status:"resolved_without_human",humanRequired:false,source:"Exemplo sintético",createdAt:"2026-12-15T09:15:00-03:00",resolution:{mode:"without_human",role:"Não se aplica",decision:"Resolvido por conciliação automática local",reason:"A atualização de dados sintéticos removeu a condição que originou o alerta de monitoramento.",evidence:"DEMO-EVIDENCE-002",at:"2026-12-15T09:25:00-03:00"}},
{id:"HITL-DEMO-003",title:"Renegociação simulada submetida à Tesouraria",category:"Financeiro",ruleId:"GR-003",ownerRole:"Financeiro",risk:"Alto",description:"Exemplo sintético: proposta revisada pela área financeira; registro não representa contratação ou pagamento.",status:"resolved_with_human",humanRequired:true,source:"Exemplo sintético",createdAt:"2026-12-15T10:00:00-03:00",resolution:{mode:"with_human",role:"Financeiro",decision:"Aprovado para próxima etapa controlada",reason:"Responsável revisou premissas, capacidade de caixa e limites; a execução externa continua fora da demonstração.",evidence:"DEMO-EVIDENCE-003",at:"2026-12-15T10:35:00-03:00"}},
{id:"HITL-DEMO-004",title:"Contestação de nota fiscal ainda sem conciliação",category:"Operações / Contestação",ruleId:"GR-005",ownerRole:"Operações / Cobrança",risk:"Alto",description:"Exemplo sintético: divergência de entrega/aceite aguarda análise documental antes de qualquer cobrança.",status:"pending_human",humanRequired:true,source:"Exemplo sintético",createdAt:"2026-12-15T11:00:00-03:00",resolution:null}
];
const responsibilities=[
{id:"privacy",area:"Dados pessoais, finalidade e consentimento",primary:"Jurídico / Privacidade",backup:"DPO / Encarregado"},
{id:"communications",area:"Comunicação, cobrança e canais externos",primary:"Operações / Cobrança",backup:"Gestão executiva"},
{id:"finance",area:"Pagamento, contratação e renegociação",primary:"Financeiro",backup:"Gestão executiva"},
{id:"credit",area:"Crédito, limite e medidas restritivas",primary:"Risco / Crédito",backup:"Jurídico / Privacidade"},
{id:"disputes",area:"Contestação e divergência operacional",primary:"Operações / Cobrança",backup:"Financeiro"},
{id:"audit",area:"Evidência, trilha e monitoramento",primary:"Produto / Tecnologia",backup:"Jurídico / Privacidade"}
];
const events=[
{id:"EV-DEMO-004",at:"2026-12-15T11:00:00-03:00",type:"case_opened",ref:"HITL-DEMO-004",detail:"Contestação aguardando conciliação humana.",actorRole:"Operações / Cobrança"},
{id:"EV-DEMO-003",at:"2026-12-15T10:35:00-03:00",type:"case_resolved_human",ref:"HITL-DEMO-003",detail:"Decisão humana demonstrativa registrada; sem execução externa.",actorRole:"Financeiro"},
{id:"EV-DEMO-002",at:"2026-12-15T09:25:00-03:00",type:"case_resolved_without_human",ref:"HITL-DEMO-002",detail:"Alerta de monitoramento encerrado após conciliação local.",actorRole:"Sem intervenção humana"},
{id:"EV-DEMO-001",at:"2026-12-15T09:00:00-03:00",type:"case_blocked",ref:"HITL-DEMO-001",detail:"Contato bloqueado por falta de evidência de consentimento.",actorRole:"Sistema demonstrativo"}
];
return {version:VERSION,rules,cases,roles:ROLE_OPTIONS.slice(),responsibilities,events};
}
function normalizeState(input){
const defaults=createDefaultState(),source=input&&typeof input==="object"?input:{};
const rawRules=Array.isArray(source.rules)?source.rules:defaults.rules;
const mandatory=defaults.rules.filter(r=>r.mandatory);
const custom=rawRules.filter(r=>r&&!defaults.rules.some(b=>b.id===r.id&&b.mandatory)).map(r=>Object.assign({},r,{mandatory:false}));
const cases=Array.isArray(source.cases)?source.cases:defaults.cases;
const events=Array.isArray(source.events)?source.events.slice(0,500):defaults.events;
const responsibilities=defaults.responsibilities.map(base=>{
const saved=Array.isArray(source.responsibilities)?source.responsibilities.find(r=>r&&r.id===base.id):null;
if(!saved)return base;
return Object.assign({},base,{primary:ROLE_OPTIONS.includes(saved.primary)?saved.primary:base.primary,backup:ROLE_OPTIONS.includes(saved.backup)?saved.backup:base.backup});
});
return {version:VERSION,rules:mandatory.concat(custom),cases,roles:ROLE_OPTIONS.slice(),responsibilities,events};
}
function summarize(state){
const rules=Array.isArray(state&&state.rules)?state.rules:[],cases=Array.isArray(state&&state.cases)?state.cases:[];
return {totalRules:rules.length,activeRules:rules.filter(r=>r.enabled).length,mandatoryRules:rules.filter(r=>r.mandatory).length,pendingHuman:cases.filter(c=>c.status==="pending_human").length,blocked:cases.filter(c=>c.status==="blocked").length,resolvedWithHuman:cases.filter(c=>c.status==="resolved_with_human").length,resolvedWithoutHuman:cases.filter(c=>c.status==="resolved_without_human").length,monitoring:cases.filter(c=>c.status==="monitoring").length,totalCases:cases.length};
}
function addEvent(state,event){state.events=Array.isArray(state.events)?state.events:[];state.events.unshift(event);state.events=state.events.slice(0,500);}
function upsertCustomRule(state,draft,at){
const title=String(draft&&draft.title||"").trim(),category=String(draft&&draft.category||"").trim(),description=String(draft&&draft.description||"").trim(),mode=String(draft&&draft.mode||""),ownerRole=String(draft&&draft.ownerRole||"");
if(title.length<4||!category||description.length<8)throw new Error("Preencha nome, categoria e descrição com detalhes suficientes.");
if(!["block","require_human","monitor"].includes(mode))throw new Error("Modo de aplicação inválido.");
if(!ROLE_OPTIONS.includes(ownerRole))throw new Error("Selecione um papel responsável válido.");
const existing=draft.id?state.rules.find(r=>r.id===draft.id):null;
if(existing&&existing.mandatory)throw new Error("Guardrails obrigatórios da linha de base não podem ser editados ou desativados.");
if(draft.id&&!existing)throw new Error("Guardrail complementar não encontrado.");
const rule={id:existing?existing.id:String(draft.id||"GR-CUSTOM-"+Date.now()),title,category,mode,ownerRole,description,humanRequired:mode!=="monitor",mandatory:false,enabled:existing?existing.enabled!==false:true,createdAt:existing?existing.createdAt:(at||new Date().toISOString()),updatedAt:at||new Date().toISOString()};
if(existing)state.rules=state.rules.map(r=>r.id===existing.id?rule:r);else state.rules.push(rule);
addEvent(state,{id:"EV-"+Date.now(),at:at||new Date().toISOString(),type:existing?"rule_updated":"rule_created",ref:rule.id,detail:(existing?"Guardrail complementar atualizado: ":"Guardrail complementar criado: ")+rule.title,actorRole:"Administração do produto"});
return rule;
}
function toggleCustomRule(state,id,enabled,at){
const rule=state.rules.find(r=>r.id===id);if(!rule)throw new Error("Guardrail não encontrado.");
if(rule.mandatory)throw new Error("Guardrails obrigatórios não podem ser desativados.");
rule.enabled=!!enabled;rule.updatedAt=at||new Date().toISOString();
addEvent(state,{id:"EV-"+Date.now(),at:at||new Date().toISOString(),type:rule.enabled?"rule_enabled":"rule_paused",ref:rule.id,detail:(rule.enabled?"Regra ativada: ":"Regra pausada: ")+rule.title,actorRole:"Administração do produto"});
return rule;
}
function createCase(state,draft,at){
const rule=state.rules.find(r=>r.id===draft.ruleId);if(!rule||!rule.enabled)throw new Error("Selecione um guardrail ativo.");
const title=String(draft.title||"").trim(),description=String(draft.description||"").trim();
if(title.length<4||description.length<8)throw new Error("Informe título e contexto do caso.");
const id=String(draft.id||"HITL-LOCAL-"+Date.now());if(state.cases.some(c=>c.id===id))throw new Error("Identificador de caso duplicado.");
const item={id,title,category:rule.category,ruleId:rule.id,ownerRole:ROLE_OPTIONS.includes(draft.ownerRole)?draft.ownerRole:rule.ownerRole,risk:String(draft.risk||(rule.mode==="block"?"Alto":"Moderado")),description,status:rule.mode==="block"?"blocked":(rule.mode==="require_human"?"pending_human":"monitoring"),humanRequired:!!rule.humanRequired,source:"Registro local",createdAt:at||new Date().toISOString(),resolution:null};
state.cases.unshift(item);
addEvent(state,{id:"EV-"+Date.now(),at:at||new Date().toISOString(),type:item.status==="blocked"?"case_blocked":"case_opened",ref:item.id,detail:"Caso registrado e vinculado ao guardrail "+rule.id+".",actorRole:item.ownerRole});
return item;
}
function resolveCase(state,id,input){
const item=state.cases.find(c=>c.id===id);if(!item)throw new Error("Caso não encontrado.");
if(item.status==="resolved_with_human"||item.status==="resolved_without_human")throw new Error("Este caso já está resolvido.");
const mode=String(input.mode||""),reason=String(input.reason||"").trim(),evidence=String(input.evidence||"").trim();
if(reason.length<8||evidence.length<4)throw new Error("Informe justificativa e referência de evidência.");
if(mode==="with_human"){if(!ROLE_OPTIONS.includes(input.role)||!String(input.decision||"").trim())throw new Error("A decisão humana precisa de papel responsável e resultado.");}
else if(mode==="without_human"){if(item.humanRequired)throw new Error("Este caso exige ação humana. A resolução sem intervenção está bloqueada.");}
else throw new Error("Modo de resolução inválido.");
item.status=mode==="with_human"?"resolved_with_human":"resolved_without_human";
item.resolution={mode,role:mode==="with_human"?input.role:"Sem intervenção humana",decision:mode==="with_human"?String(input.decision).trim():"Resolvido sem intervenção humana",reason,evidence,at:input.at||new Date().toISOString()};
addEvent(state,{id:"EV-"+Date.now(),at:item.resolution.at,type:mode==="with_human"?"case_resolved_human":"case_resolved_without_human",ref:item.id,detail:item.resolution.decision+" · "+reason,actorRole:item.resolution.role});
return item;
}
function updateResponsibility(state,id,primary,backup,at){
const row=state.responsibilities.find(r=>r.id===id);if(!row)throw new Error("Área de responsabilidade não encontrada.");
if(!ROLE_OPTIONS.includes(primary)||!ROLE_OPTIONS.includes(backup)||primary===backup)throw new Error("Responsável principal e substituto devem ser papéis válidos e diferentes.");
row.primary=primary;row.backup=backup;
addEvent(state,{id:"EV-"+Date.now(),at:at||new Date().toISOString(),type:"responsibility_updated",ref:id,detail:"Matriz de responsabilidade atualizada: "+row.area,actorRole:"Administração do produto"});
return row;
}
const api={VERSION,ROLE_OPTIONS,createDefaultState,normalizeState,summarize,upsertCustomRule,toggleCustomRule,createCase,resolveCase,updateResponsibility};
if(typeof module!=="undefined"&&module.exports)module.exports=api;if(root)root.ExperianHitlGovernance=api;
})(typeof window!=="undefined"?window:globalThis);
