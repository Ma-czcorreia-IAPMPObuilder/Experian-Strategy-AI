"""Consent-based human support handoff endpoint for Vercel and local server."""
import json, os, re, uuid
import urllib.request, urllib.error
from urllib.parse import urlparse
from http.server import BaseHTTPRequestHandler

MAX_BODY=8000
EMAIL_RE=re.compile(r"^[^\s@]{1,64}@[^\\s@]{1,189}\\.[^\\s@]{2,63}$")

def validate_submission(data):
    if not isinstance(data,dict): raise ValueError("invalid_payload")
    if data.get("consent") is not True: raise ValueError("consent_required")
    email=str(data.get("email") or "").strip()[:254]
    question=str(data.get("question") or "").strip()
    if not EMAIL_RE.match(email): raise ValueError("invalid_email")
    if len(question)<8 or len(question)>1600: raise ValueError("invalid_question")
    try: request_id=str(uuid.UUID(str(data.get("request_id") or "")))
    except (ValueError,TypeError,AttributeError): request_id=str(uuid.uuid4())
    return {
        "request_id":request_id,"name":str(data.get("name") or "").strip()[:100],
        "email":email,"question":question,
        "category":str(data.get("category") or "Outro").strip()[:80],
        "page":str(data.get("page") or "help").strip()[:40],"consent":True
    }

def forward_to_human(payload,environ=None):
    env=environ if environ is not None else os.environ
    endpoint=str(env.get("HUMAN_SUPPORT_WEBHOOK_URL") or "").strip()
    token=str(env.get("HUMAN_SUPPORT_WEBHOOK_TOKEN") or "").strip()
    if not endpoint or not token:
        return 503,{"ok":False,"code":"human_support_not_configured",
          "message":"Canal humano não configurado. O protocolo fica salvo apenas neste navegador; ainda não foi enviado."}
    parsed=urlparse(endpoint)
    if parsed.scheme!="https" or not parsed.hostname:
        return 503,{"ok":False,"code":"human_support_configuration_invalid",
          "message":"Configuração do canal humano inválida. O pedido não foi enviado."}
    body=json.dumps(payload,ensure_ascii=False).encode("utf-8")
    req=urllib.request.Request(endpoint,data=body,method="POST",headers={
      "Content-Type":"application/json; charset=utf-8","Authorization":"Bearer "+token,
      "Idempotency-Key":payload["request_id"],"User-Agent":"ExperianStrategyAI-Handoff/1.0"})
    try:
        with urllib.request.urlopen(req,timeout=8) as response:
            if not 200<=int(getattr(response,"status",200))<300:
                return 502,{"ok":False,"code":"human_support_upstream_error",
                  "message":"O canal não confirmou o recebimento. O protocolo permanece local."}
            ticket=None
            try:
                data=json.loads(response.read().decode("utf-8"))
                if isinstance(data,dict): ticket=str(data.get("ticket_id") or data.get("id") or "")[:100] or None
            except Exception: pass
            result={"ok":True,"code":"human_handoff_received",
              "message":"O canal humano confirmou o recebimento. Guarde seu protocolo."}
            if ticket: result["ticket_id"]=ticket
            return 202,result
    except urllib.error.HTTPError:
        return 502,{"ok":False,"code":"human_support_upstream_error",
          "message":"O canal não confirmou o recebimento. O protocolo permanece local."}
    except Exception:
        return 502,{"ok":False,"code":"human_support_unavailable",
          "message":"O canal de atendimento está indisponível. O protocolo permanece local."}

class handler(BaseHTTPRequestHandler):
    def _send(self,status,payload):
        raw=json.dumps(payload,ensure_ascii=False).encode("utf-8")
        self.send_response(status);self.send_header("Content-Type","application/json; charset=utf-8")
        self.send_header("Cache-Control","no-store");self.send_header("Content-Length",str(len(raw)))
        self.end_headers();self.wfile.write(raw)
    def do_POST(self):
        try: size=int(self.headers.get("Content-Length","0"))
        except ValueError: return self._send(400,{"ok":False,"code":"invalid_content_length"})
        if size<=0 or size>MAX_BODY: return self._send(413,{"ok":False,"code":"payload_too_large"})
        try: payload=validate_submission(json.loads(self.rfile.read(size).decode("utf-8")))
        except (UnicodeDecodeError,json.JSONDecodeError): return self._send(400,{"ok":False,"code":"invalid_json"})
        except ValueError as e: return self._send(400,{"ok":False,"code":str(e)})
        status,result=forward_to_human(payload);result["request_id"]=payload["request_id"];self._send(status,result)
    def do_GET(self): self._send(405,{"ok":False,"code":"method_not_allowed"})
