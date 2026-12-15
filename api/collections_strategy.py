"""Synthetic, deterministic collections strategy. No bureau data or external sends."""
from typing import Any

# Fully fictional profiles. Not Serasa Experian or bureau records.
PROFILES: dict[str, dict[str, Any]] = {
 "R-001":{"score":38,"rating":"D","behavior":"Atrasos recorrentes; regularização concentrada no fim do mês","profile":"Relacionamento recorrente com necessidade de negociação","preferred":"whatsapp","allowed":["whatsapp","email","phone"],"dispute":False,"amount":24500.0,"days":28,"client":"Alfa Distribuidora"},
 "R-002":{"score":82,"rating":"A","behavior":"Regularização após lembrete digital (padrão sintético)","profile":"Pagador de boa recorrência com atraso pontual","preferred":"email","allowed":["email","whatsapp","sms"],"dispute":False,"amount":12300.0,"days":18,"client":"Beta Comércio"},
 "R-003":{"score":61,"rating":"C","behavior":"Variação sazonal e divergência comercial em aberto (sintética)","profile":"Conta com contestação; priorizar resolução antes da cobrança","preferred":"email","allowed":["email","phone"],"dispute":True,"amount":8700.0,"days":21,"client":"Gama Materiais"},
 "R-004":{"score":73,"rating":"B","behavior":"Boa resposta a contato consultivo digital (padrão sintético)","profile":"Cliente recorrente com atraso moderado","preferred":"whatsapp","allowed":["whatsapp","email","sms"],"dispute":False,"amount":7200.0,"days":15,"client":"Delta Serviços"},
 "R-005":{"score":89,"rating":"A","behavior":"Histórico pontual; atraso recente isolado (sintético)","profile":"Cliente de baixo risco operacional na amostra","preferred":"email","allowed":["email","sms"],"dispute":False,"amount":11600.0,"days":12,"client":"Épsilon Atacado"},
}
CHANNELS = {
 "email":{"label":"E-mail consultivo","unit_cost":0.04,"fit":0.55},
 "whatsapp":{"label":"WhatsApp Business (com opt-in)","unit_cost":0.22,"fit":0.86},
 "sms":{"label":"SMS","unit_cost":0.18,"fit":0.58},
 "phone":{"label":"Ligação por analista","unit_cost":5.80,"fit":0.72},
}
def _criticality(p: dict[str, Any]) -> tuple[str,str,int]:
 amount,days=float(p["amount"]),int(p["days"])
 score=min(100,int(days*1.35+amount/1000*0.75))
 if p["dispute"]: return "alta","Alta — contestação exige tratamento prioritário",score
 if days>=30 or amount>=20000: return "critica","Crítica — atraso ou exposição relevante",score
 if days>=20 or amount>=12000: return "alta","Alta — atraso ou exposição acima do limite operacional",score
 if days>=10: return "moderada","Moderada — atuar preventivamente",score
 return "baixa","Baixa — acompanhamento preventivo",score
def build_collection_strategy(receivable_id: str | None) -> dict[str, Any]:
 rid=str(receivable_id or "").strip().upper()
 if rid not in PROFILES: raise ValueError("receivable_not_found")
 p=PROFILES[rid]; criticality,reason,priority_score=_criticality(p)
 allowed=[k for k in p["allowed"] if k in CHANNELS]
 if not allowed: raise ValueError("no_eligible_contact_channel")
 options=[]
 for channel in allowed:
  meta=CHANNELS[channel]; preference_bonus=0.16 if channel==p["preferred"] else 0
  cost_fit=1-(meta["unit_cost"]/6.0)
  fit=round(min(0.99,meta["fit"]*0.68+cost_fit*0.16+preference_bonus),3)
  options.append({"channel":channel,"label":meta["label"],"unit_cost_brl":meta["unit_cost"],"synthetic_fit_score":fit})
 options.sort(key=lambda x:(-x["synthetic_fit_score"],x["unit_cost_brl"]))
 best=options[0]["channel"]
 if p["dispute"]:
  steps=[
   {"day":0,"action":"Resolver contestação antes de insistir na cobrança","channel":best,"cost":CHANNELS[best]["unit_cost"]},
   {"day":2,"action":"Revisar evidências e retornar com posição conciliada","channel":"phone" if "phone" in allowed else best,"cost":CHANNELS["phone" if "phone" in allowed else best]["unit_cost"]},
   {"day":5,"action":"Reavaliar régua somente após resolução humana","channel":best,"cost":0.0}]
  next_action="Tratar contestação e reconciliar o título antes de retomar a cobrança."
  message=f"Olá, equipe {p['client']}. Identificamos uma divergência relacionada ao título em aberto. Queremos entender o ponto e apoiar a conciliação antes de qualquer próximo contato de cobrança. Podemos revisar juntos?"
 elif criticality=="critica":
  escalation="phone" if "phone" in allowed else best
  steps=[
   {"day":0,"action":"Contato consultivo prioritário","channel":best,"cost":CHANNELS[best]["unit_cost"]},
   {"day":2,"action":"Revisão por analista e proposta de negociação","channel":escalation,"cost":CHANNELS[escalation]["unit_cost"]},
   {"day":5,"action":"Revisar acordo, prazo e capacidade de regularização","channel":best,"cost":CHANNELS[best]["unit_cost"]}]
  next_action="Contato prioritário com negociação assistida e revisão humana."
  message=f"Olá, equipe {p['client']}. Queremos alinhar a regularização do título em aberto e entender a melhor alternativa de prazo. Podemos conversar para encontrar uma solução adequada?"
 elif criticality=="alta":
  escalation="phone" if "phone" in allowed else best
  steps=[
   {"day":0,"action":"Enviar lembrete cordial e confirmar previsão","channel":best,"cost":CHANNELS[best]["unit_cost"]},
   {"day":3,"action":"Reforçar a comunicação e oferecer apoio","channel":best,"cost":CHANNELS[best]["unit_cost"]},
   {"day":7,"action":"Avaliar contato humano se não houver retorno","channel":escalation,"cost":CHANNELS[escalation]["unit_cost"]}]
  next_action="Lembrete consultivo hoje; escalar para analista apenas sem retorno."
  message=f"Olá, equipe {p['client']}. Consta um título em aberto e gostaríamos de confirmar a previsão de pagamento. Há alguma necessidade de apoio ou ajuste de prazo que possamos avaliar?"
 else:
  steps=[
   {"day":0,"action":"Lembrete preventivo e cordial","channel":best,"cost":CHANNELS[best]["unit_cost"]},
   {"day":5,"action":"Reforço leve somente se não houver retorno","channel":best,"cost":CHANNELS[best]["unit_cost"]},
   {"day":12,"action":"Revisar status e interromper se houver resposta","channel":best,"cost":0.0}]
  next_action="Manter contato digital de baixo custo e suspender a régua após retorno."
  message=f"Olá, equipe {p['client']}. Este é um lembrete cordial sobre um título em aberto. Poderiam confirmar a previsão de pagamento? Estamos à disposição para apoiar."
 rule=[{"day":s["day"],"action":s["action"],"channel":s["channel"],"channel_label":CHANNELS[s["channel"]]["label"],"estimated_cost_brl":round(s["cost"],2)} for s in steps]
 return {
  "receivable_id":rid,"client":p["client"],"amount_brl":p["amount"],"days_overdue":p["days"],
  "criticality":criticality,"criticality_label":{"critica":"Crítica","alta":"Alta","moderada":"Moderada","baixa":"Baixa"}[criticality],
  "criticality_reason":reason,"priority_score":priority_score,
  "payment_score":p["score"],"payment_score_label":"Score de pagamento sintético","simulated_rating":p["rating"],
  "market_behavior_simulated":p["behavior"],"profile_summary":p["profile"],
  "recommended_channel":best,"recommended_channel_label":CHANNELS[best]["label"],
  "channel_options":options,"collection_rule":rule,"total_sequence_cost_brl":round(sum(x["estimated_cost_brl"] for x in rule),2),
  "next_best_action":next_action,"message_draft":message,
  "contact_notice":"Nenhum telefone ou e-mail real foi consultado; esta é uma indicação de canal, não um dado de contato.",
  "data_notice":"Dados 100% sintéticos. O score e rating não equivalem ao Serasa Score nem ao Rating Experian e não consultam bases privadas da Serasa Experian.",
  "sent":False,"requires_human_approval":True,"created_externally":False}
