"""Vercel Python serverless endpoint for Experian Strategy AI.
OpenAI Responses API function calling; deterministic demo is explicit and never claims LLM success.
"""
import json, os, time, email.utils, urllib.request, urllib.error, uuid
from http.server import BaseHTTPRequestHandler

MODEL = os.getenv("OPENAI_MODEL", "gpt-6-luna")
try:
    MAX_RATE_LIMIT_RETRIES = max(0, min(int(os.getenv("OPENAI_429_RETRIES", "2")), 4))
except (TypeError, ValueError):
    MAX_RATE_LIMIT_RETRIES = 2
MAX_BODY = 20_000

PORTFOLIO = [
    {"id":"R-001","client":"Alfa Distribuidora","amount":24500.0,"days_overdue":28},
    {"id":"R-002","client":"Beta Comércio","amount":12300.0,"days_overdue":18},
    {"id":"R-003","client":"Gama Materiais","amount":8700.0,"days_overdue":21},
    {"id":"R-004","client":"Delta Serviços","amount":7200.0,"days_overdue":15},
    {"id":"R-005","client":"Épsilon Atacado","amount":11600.0,"days_overdue":12},
]

def rank_receivables(max_items=5):
    rows=[]
    for r in PORTFOLIO:
        x=dict(r); x["priority_score"]=round(min(100, r["days_overdue"]*1.5+(r["amount"]/1000)*0.8),1)
        x["reason"]=f"{r['days_overdue']} dias em atraso; exposição de R$ {r['amount']:.2f}"
        rows.append(x)
    return sorted(rows,key=lambda x:(-x['priority_score'],-x['amount']))[:max(1,min(int(max_items),5))]

def simulate_cash_impact(horizon_days=15, scenario_pp=5):
    total=sum(x['amount'] for x in PORTFOLIO); pp=max(0,min(float(scenario_pp),20))
    return {"horizon_days":int(horizon_days),"overdue_exposure_brl":round(total,2),"scenario_uplift_percentage_points":pp,
            "illustrative_incremental_regularization_brl":round(total*pp/100,2),
            "formula":"exposição vencida × hipótese de incremento (p.p.)",
            "warning":"Cenário matemático sintético; não é previsão, score ou probabilidade individual."}

def draft_collection_action(receivable_id="R-001", tone="respeitoso", channel="e-mail"):
    item=next((x for x in PORTFOLIO if x['id']==receivable_id),PORTFOLIO[0])
    return {"receivable_id":item['id'],"client":item['client'],"channel":channel,"tone":tone,
            "draft":f"Olá, equipe {item['client']}. Identificamos um título em aberto e gostaríamos de confirmar se há previsão de pagamento ou necessidade de apoio. Podemos conversar sobre alternativas disponíveis?",
            "requires_human_approval":True,"sent":False}

def create_followup_plan(receivable_ids=None,cadence_days=3):
    ids=receivable_ids or [x['id'] for x in rank_receivables(3)]
    allowed={x['id'] for x in PORTFOLIO}; ids=[x for x in ids if x in allowed]
    return {"tasks":[{"receivable_id":rid,"action":"Revisar retorno e atualizar status","due_in_days":max(1,min(int(cadence_days),30))} for rid in ids],"created_externally":False,"requires_human_approval":True}

TOOLS=[
 {"type":"function","function":{"name":"rank_receivables","description":"Consulta e prioriza recebíveis sintéticos por regra operacional explicável. Não estima probabilidade de pagamento.","parameters":{"type":"object","properties":{"max_items":{"type":"integer","minimum":1,"maximum":5}},"additionalProperties":False}}},
 {"type":"function","function":{"name":"simulate_cash_impact","description":"Calcula cenário determinístico de impacto no caixa usando incremento hipotético em pontos percentuais.","parameters":{"type":"object","properties":{"horizon_days":{"type":"integer","minimum":1,"maximum":90},"scenario_pp":{"type":"number","minimum":0,"maximum":20}},"additionalProperties":False}}},
 {"type":"function","function":{"name":"draft_collection_action","description":"Prepara rascunho consultivo de cobrança. Nunca envia mensagens.","parameters":{"type":"object","properties":{"receivable_id":{"type":"string"},"tone":{"type":"string"},"channel":{"type":"string"}},"additionalProperties":False}}},
 {"type":"function","function":{"name":"create_followup_plan","description":"Prepara tarefas locais de acompanhamento. Não cria tarefas externas.","parameters":{"type":"object","properties":{"receivable_ids":{"type":"array","items":{"type":"string"}},"cadence_days":{"type":"integer","minimum":1,"maximum":30}},"additionalProperties":False}}}
]

RESPONSES_TOOLS = [
    {"type": "function", "name": item["function"]["name"],
     "description": item["function"]["description"],
     "parameters": item["function"]["parameters"]}
    for item in TOOLS
]

def execute_tool(name,args):
    funcs={"rank_receivables":rank_receivables,"simulate_cash_impact":simulate_cash_impact,"draft_collection_action":draft_collection_action,"create_followup_plan":create_followup_plan}
    if name not in funcs: raise ValueError("tool_not_allowed")
    return funcs[name](**args)

def demo_response(prompt):
    results={"rank_receivables":rank_receivables(5),"simulate_cash_impact":simulate_cash_impact(15,5),
             "draft_collection_action":draft_collection_action(),"create_followup_plan":create_followup_plan()}
    return {"ok":True,"mode":"deterministic-demo","assistant":"Sou X. Analisei a carteira sintética e executei as ferramentas locais. A exposição vencida é R$ 64.300. No cenário hipotético de +5 p.p., o impacto matemático incremental é R$ 3.215 em 15 dias. Isso não é previsão nem probabilidade de pagamento. Preparei rascunho e tarefas; nada foi enviado ou criado fora desta demonstração.","tool_results":results,"tool_calls":list(results),"notice":"Modo demonstrativo local: OPENAI_API_KEY não configurada no servidor."}

def _retry_delay(headers, attempt):
    """Respeita Retry-After e usa backoff limitado para rate limit transitório."""
    raw = headers.get("Retry-After") or headers.get("retry-after")
    if raw:
        try:
            return max(0.0, min(float(raw), 12.0))
        except (TypeError, ValueError):
            try:
                parsed = email.utils.parsedate_to_datetime(raw)
                return max(0.0, min(parsed.timestamp() - time.time(), 12.0))
            except Exception:
                pass
    return min(1.5 * (2 ** attempt), 6.0)


def _openai_request(payload, key, request_id):
    """Executa chamada compatível com Responses API, com retry apenas para 429 transitório/5xx."""
    req = urllib.request.Request(
        os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1").rstrip("/") + "/responses",
        data=json.dumps(payload).encode(),
        headers={"Authorization": "Bearer " + key, "Content-Type": "application/json",
                 "X-Client-Request-Id": request_id}, method="POST")
    attempt = 0
    while True:
        try:
            with urllib.request.urlopen(req, timeout=45) as response:
                return json.loads(response.read().decode())
        except urllib.error.HTTPError as exc:
            body = exc.read().decode("utf-8", "replace")[:2000]
            try:
                err = json.loads(body).get("error", {})
                provider_code = err.get("code") or err.get("type") or "provider_error"
            except Exception:
                provider_code = "provider_error"
            if exc.code == 429:
                # Quota/billing não melhora com retry: retorna diagnóstico distinto.
                if provider_code in ("insufficient_quota", "billing_hard_limit_reached"):
                    raise RuntimeError("openai_quota_exceeded") from exc
                if attempt < MAX_RATE_LIMIT_RETRIES:
                    time.sleep(_retry_delay(exc.headers, attempt))
                    attempt += 1
                    continue
                raise RuntimeError("openai_rate_limit_exceeded") from exc
            if exc.code >= 500 and attempt < 1:
                time.sleep(1.0)
                attempt += 1
                continue
            raise RuntimeError(f"openai_http_{exc.code}:{provider_code}") from exc
        except (urllib.error.URLError, TimeoutError) as exc:
            raise RuntimeError("openai_network_or_timeout") from exc


def run_agent(prompt):
    key=os.getenv("OPENAI_API_KEY")
    if not key: return demo_response(prompt)
    instructions=("Você é X, copiloto financeiro de PMEs. Responda em português brasileiro. "
      "Ao mencionar seu próprio nome, escreva somente X, sem grafia fonética. "
      "Use as ferramentas para cálculos e consultas. Nunca invente valores, probabilidades ou resultados. "
      "Nunca afirme que enviou mensagens ou executou ações externas. Explique que os dados são sintéticos "
      "e exija aprovação humana para ações.")
    input_items=[{"role":"user","content":prompt}]
    collected={}; request_id=str(uuid.uuid4())
    for _ in range(5):
        payload={"model":MODEL,"instructions":instructions,"input":input_items,
                 "tools":RESPONSES_TOOLS,"tool_choice":"auto"}
        data=_openai_request(payload,key,request_id)
        output=data.get("output") or []
        calls=[item for item in output if item.get("type")=="function_call"]
        if not calls:
            text_out=data.get("output_text")
            if not text_out:
                parts=[]
                for item in output:
                    if item.get("type")=="message":
                        for content in item.get("content",[]):
                            if content.get("type") in ("output_text","text"):
                                parts.append(content.get("text", ""))
                text_out="\n".join(x for x in parts if x)
            if not text_out: raise RuntimeError("openai_empty_choices")
            return {"ok":True,"mode":"openai-responses-tool-calling","assistant":text_out,
                    "tool_results":collected,"tool_calls":list(collected),"request_id":request_id}
        # Responses API exige reenviar os itens de saída e anexar function_call_output por call_id.
        input_items.extend(output)
        for call in calls:
            name=call.get("name")
            try: args=json.loads(call.get("arguments") or "{}")
            except json.JSONDecodeError: raise RuntimeError("openai_invalid_tool_arguments")
            result=execute_tool(name,args); collected[name]=result
            call_id=call.get("call_id") or call.get("id")
            if not call_id: raise RuntimeError("openai_invalid_tool_call_id")
            input_items.append({"type":"function_call_output","call_id":call_id,
                                "output":json.dumps(result,ensure_ascii=False)})
    raise RuntimeError("tool_call_iteration_limit")

class handler(BaseHTTPRequestHandler):
    def _json(self,status,obj):
        raw=json.dumps(obj,ensure_ascii=False).encode(); self.send_response(status); self.send_header("Content-Type","application/json; charset=utf-8"); self.send_header("Cache-Control","no-store"); self.send_header("Content-Length",str(len(raw))); self.end_headers(); self.wfile.write(raw)
    def do_GET(self):
        if self.path.split('?')[0]=="/api/health":
            return self._json(200,{"status":"ok","service":"experian-strategy-ai-agent","model":MODEL,"openai_configured":bool(os.getenv("OPENAI_API_KEY")),"mode":"openai-responses-tool-calling" if os.getenv("OPENAI_API_KEY") else "deterministic-demo","external_actions":False})
        return self._json(404,{"error":"not_found"})
    def do_POST(self):
        route=self.path.split('?')[0]
        if route not in ("/api/agent", "/api/agent/demo"): return self._json(404,{"error":"not_found"})
        try:
            length=int(self.headers.get("Content-Length","0"))
            if length<=0 or length>MAX_BODY: return self._json(413,{"error":"invalid_payload_size"})
            body=json.loads(self.rfile.read(length).decode()); prompt=str(body.get("message","")).strip()
            if not prompt: return self._json(400,{"error":"message_required"})
            if len(prompt)>3000: return self._json(400,{"error":"message_too_long"})
            result=demo_response(prompt) if route=="/api/agent/demo" else run_agent(prompt)
            if route=="/api/agent/demo": result["notice"]="Fallback demonstrativo solicitado. Nenhuma chamada OpenAI ou ação externa foi executada."
            return self._json(200,result)
        except RuntimeError as e:
            code=str(e).split(':',1)[0]
            messages={
              "openai_quota_exceeded":"A conexão com a IA respondeu, mas o projeto OpenAI está sem crédito ou atingiu o limite de gastos. A análise demonstrativa continua disponível; peça ao administrador para revisar Billing e limites.",
              "openai_rate_limit_exceeded":"O serviço de IA está recebendo muitas solicitações neste momento. Aguarde alguns segundos e tente novamente. O modo demonstrativo pode ser usado enquanto isso.",
              "openai_http_429":"O provedor limitou temporariamente a chamada (HTTP 429). Aguarde e tente novamente; se persistir, o administrador deve verificar quota, billing e limites do projeto OpenAI. Use o modo demonstrativo enquanto isso.",
              "openai_network_or_timeout":"Não consegui alcançar o serviço de IA a tempo. Verifique a conectividade e tente novamente.",
              "openai_empty_choices":"O serviço de IA respondeu sem conteúdo utilizável. Tente novamente ou use o modo demonstrativo.",
              "openai_http_400":"A configuração da chamada foi recusada pelo provedor. Confira se o modelo selecionado aceita Responses API e ferramentas.",
              "openai_http_404":"O modelo configurado não foi encontrado ou não está habilitado para este projeto. Confirme OPENAI_MODEL no Vercel.",
              "openai_invalid_tool_arguments":"A IA retornou parâmetros inválidos para uma ferramenta. Nenhuma ação externa foi executada; tente reformular a solicitação.",
              "tool_call_iteration_limit":"A solicitação exigiu etapas demais. Divida-a em perguntas menores."
            }
            return self._json(502,{"ok":False,"error":"agent_provider_failure","code":code,"message":messages.get(code,"Não foi possível concluir a chamada ao provedor de IA. O modo demonstrativo permanece disponível."),"fallback":"deterministic-demo","human_review_required":True,"request_id":locals().get('request_id')})
        except (ValueError,TypeError,json.JSONDecodeError): return self._json(400,{"ok":False,"error":"invalid_request"})
        except Exception:
            return self._json(500,{"ok":False,"error":"agent_internal_error","message":"Falha interna ao executar o agente. Consulte os logs do servidor."})
    def log_message(self,fmt,*args):
        print("[agent] "+(fmt%args))
