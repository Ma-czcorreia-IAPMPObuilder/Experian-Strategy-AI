"""Vercel Python serverless endpoint for Experian Strategy AI.
OpenAI Responses API function calling; deterministic demo is explicit and never claims LLM success.
"""
import json, os, time, email.utils, urllib.request, urllib.error, uuid, random
from http.server import BaseHTTPRequestHandler

MODEL = os.getenv("OPENAI_MODEL", "gpt-6-luna")
try:
    MAX_RATE_LIMIT_RETRIES = max(0, min(int(os.getenv("OPENAI_429_RETRIES", "2")), 4))
except (TypeError, ValueError):
    MAX_RATE_LIMIT_RETRIES = 2
MAX_BODY = 20_000
MAX_RETRY_WAIT_SECONDS = 8.0
try:
    MAX_OUTPUT_TOKENS = max(256, min(int(os.getenv("OPENAI_MAX_OUTPUT_TOKENS", "2048")), 8192))
except (TypeError, ValueError):
    MAX_OUTPUT_TOKENS = 2048
REASONING_EFFORT = os.getenv("OPENAI_REASONING_EFFORT", "low")
if REASONING_EFFORT not in {"none", "low", "medium", "high", "xhigh", "max"}:
    REASONING_EFFORT = "low"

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

class AgentFailure(RuntimeError):
    """Falha do provedor com código seguro para o cliente e request ID rastreável."""
    def __init__(self, code, retry_after=None):
        super().__init__(code)
        self.code = code
        self.retry_after = retry_after


def _retry_delay(headers, attempt):
    """Lê Retry-After; quando ausente, aplica backoff exponencial com jitter."""
    raw = headers.get("Retry-After") or headers.get("retry-after")
    if raw:
        try:
            return max(0.0, float(raw))
        except (TypeError, ValueError):
            try:
                parsed = email.utils.parsedate_to_datetime(raw)
                return max(0.0, parsed.timestamp() - time.time())
            except Exception:
                pass
    return min(1.5 * (2 ** attempt) + random.uniform(0.0, 0.35), 6.0)


BILLING_CODES = {
    "insufficient_quota", "billing_hard_limit_reached", "credit_balance_exhausted",
    "project_spend_limit_exceeded", "organization_spend_limit_exceeded",
    "api_key_spend_limit_exceeded", "organization_usage_limit_exceeded"
}
TRANSIENT_RATE_CODES = {"rate_limit_exceeded", "rate_limit_error", "slow_down"}


def _openai_request(payload, key, request_id):
    """Responses API + retry controlado. Não repete falhas de quota/faturamento."""
    req = urllib.request.Request(
        os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1").rstrip("/") + "/responses",
        data=json.dumps(payload).encode(),
        headers={"Authorization": "Bearer " + key, "Content-Type": "application/json",
                 "X-Client-Request-Id": request_id}, method="POST")
    attempt = 0
    server_retry_count = 0
    while True:
        try:
            with urllib.request.urlopen(req, timeout=40) as response:
                return json.loads(response.read().decode())
        except urllib.error.HTTPError as exc:
            body = exc.read().decode("utf-8", "replace")[:2000]
            try:
                err = json.loads(body).get("error", {})
                provider_code = err.get("code") or err.get("type") or "provider_error"
            except Exception:
                provider_code = "provider_error"

            if exc.code == 429:
                if provider_code in BILLING_CODES:
                    raise AgentFailure("openai_" + provider_code) from exc
                if provider_code in TRANSIENT_RATE_CODES and attempt < MAX_RATE_LIMIT_RETRIES:
                    delay = _retry_delay(exc.headers, attempt)
                    # Nunca tenta antes do Retry-After. Se exceder a janela síncrona,
                    # devolve erro amigável e mantém o fallback disponível.
                    if delay <= MAX_RETRY_WAIT_SECONDS:
                        time.sleep(delay)
                        attempt += 1
                        continue
                    raise AgentFailure("openai_rate_limit_wait_required", retry_after=round(delay)) from exc
                raise AgentFailure("openai_rate_limit_exceeded") from exc

            if exc.code == 503 and provider_code == "server_is_overloaded" and server_retry_count < 1:
                delay = _retry_delay(exc.headers, 0)
                if delay <= MAX_RETRY_WAIT_SECONDS:
                    time.sleep(delay)
                    server_retry_count += 1
                    continue
            raise AgentFailure(f"openai_http_{exc.code}_{provider_code}") from exc
        except (urllib.error.URLError, TimeoutError) as exc:
            raise AgentFailure("openai_network_or_timeout") from exc


def run_agent(prompt, request_id=None):
    key=os.getenv("OPENAI_API_KEY")
    if not key: return demo_response(prompt)
    instructions=("Você é X, copiloto financeiro de PMEs. Responda em português brasileiro. "
      "Ao mencionar seu próprio nome, escreva somente X, sem grafia fonética. "
      "Use as ferramentas para cálculos e consultas. Nunca invente valores, probabilidades ou resultados. "
      "Nunca afirme que enviou mensagens ou executou ações externas. Explique que os dados são sintéticos "
      "e exija aprovação humana para ações.")
    input_items=[{"role":"user","content":prompt}]
    collected={}; request_id=request_id or str(uuid.uuid4())
    for _ in range(5):
        payload={"model":MODEL,"instructions":instructions,"input":input_items,
                 "tools":RESPONSES_TOOLS,"tool_choice":"auto",
                 "reasoning":{"effort":REASONING_EFFORT},"max_output_tokens":MAX_OUTPUT_TOKENS}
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
            if not isinstance(args, dict): raise RuntimeError("openai_invalid_tool_arguments")
            try:
                result=execute_tool(name,args)
            except (TypeError, ValueError) as exc:
                raise RuntimeError("openai_invalid_tool_arguments") from exc
            collected[name]=result
            call_id=call.get("call_id") or call.get("id")
            if not call_id: raise RuntimeError("openai_invalid_tool_call_id")
            input_items.append({"type":"function_call_output","call_id":call_id,
                                "output":json.dumps(result,ensure_ascii=False)})
    raise RuntimeError("tool_call_iteration_limit")


ERROR_MESSAGES = {
    "openai_insufficient_quota":"A API respondeu, mas a conta/projeto informou quota insuficiente. Revise saldo, créditos, limites e a organização associada à chave. A análise demonstrativa continua disponível.",
    "openai_billing_hard_limit_reached":"O limite de faturamento da conta foi atingido. O responsável deve revisar Billing/limites antes de tentar novamente.",
    "openai_credit_balance_exhausted":"O saldo de créditos da API foi esgotado. Reponha créditos no projeto e depois repita o teste.",
    "openai_project_spend_limit_exceeded":"O limite de gastos do projeto OpenAI foi atingido. Revise o spend limit do projeto.",
    "openai_organization_spend_limit_exceeded":"O limite de gastos da organização OpenAI foi atingido. Solicite revisão ao administrador da organização.",
    "openai_api_key_spend_limit_exceeded":"O limite de gastos da chave API foi atingido. Revise os limites da chave/projeto; não gere outra chave para contornar governança.",
    "openai_organization_usage_limit_exceeded":"O limite mensal de uso da organização foi atingido. Solicite aumento de capacidade ou aguarde o ciclo de renovação.",
    "openai_rate_limit_exceeded":"O serviço de IA está recebendo solicitações acima do limite. Aguarde, reduza a frequência e tente novamente. O modo demonstrativo está disponível.",
    "openai_rate_limit_wait_required":"O provedor pediu uma espera maior que a janela segura desta chamada. Aguarde o intervalo indicado e tente novamente; o modo demonstrativo está disponível.",
    "openai_network_or_timeout":"Não consegui alcançar o serviço de IA a tempo. Verifique a conectividade e tente novamente.",
    "openai_empty_choices":"O serviço de IA respondeu sem conteúdo utilizável. Tente novamente ou use o modo demonstrativo.",
    "openai_invalid_tool_arguments":"A IA retornou parâmetros inválidos para uma ferramenta. Nenhuma ação externa foi executada; tente reformular a solicitação.",
    "openai_invalid_tool_call_id":"A resposta do provedor não trouxe identificador válido para a ferramenta. Nenhuma ação externa foi executada.",
    "tool_call_iteration_limit":"A solicitação exigiu etapas demais. Divida-a em perguntas menores.",
    "openai_http_400_invalid_request_error":"O provedor recusou o formato da chamada. Confira o payload Responses API, as ferramentas e os parâmetros aceitos pelo modelo.",
    "openai_http_404_model_not_found":"O modelo configurado não foi encontrado ou não está habilitado para este projeto. Confirme OPENAI_MODEL no Vercel."
}


def public_error_payload(exc, request_id=None):
    """Retorna somente diagnóstico seguro e orientação operacional ao cliente."""
    code = getattr(exc, "code", str(exc).split(":", 1)[0])
    payload = {
        "ok": False,
        "error": "agent_provider_failure",
        "code": code,
        "message": ERROR_MESSAGES.get(code, "Não foi possível concluir a chamada ao provedor de IA. O modo demonstrativo permanece disponível."),
        "fallback": "deterministic-demo",
        "human_review_required": True,
        "request_id": request_id
    }
    retry_after = getattr(exc, "retry_after", None)
    if retry_after is not None:
        payload["retry_after_seconds"] = retry_after
    return payload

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
        request_id = str(uuid.uuid4())
        try:
            length=int(self.headers.get("Content-Length","0"))
            if length<=0 or length>MAX_BODY: return self._json(413,{"error":"invalid_payload_size"})
            body=json.loads(self.rfile.read(length).decode()); prompt=str(body.get("message","")).strip()
            if not prompt: return self._json(400,{"error":"message_required"})
            if len(prompt)>3000: return self._json(400,{"error":"message_too_long"})
            force_demo = route=="/api/agent/demo" or body.get("demo") is True or body.get("mode")=="deterministic-demo"
            result=demo_response(prompt) if force_demo else run_agent(prompt, request_id=request_id)
            if force_demo: result["notice"]="Fallback demonstrativo solicitado. Nenhuma chamada OpenAI ou ação externa foi executada."
            return self._json(200,result)
        except (AgentFailure, RuntimeError) as e:
            result = public_error_payload(e, request_id)
            print(f"[agent] failure code={result['code']} request_id={request_id}")
            return self._json(502, result)
        except (ValueError,TypeError,json.JSONDecodeError): return self._json(400,{"ok":False,"error":"invalid_request"})
        except Exception:
            return self._json(500,{"ok":False,"error":"agent_internal_error","message":"Falha interna ao executar o agente. Consulte os logs do servidor."})
    def log_message(self,fmt,*args):
        print("[agent] "+(fmt%args))
