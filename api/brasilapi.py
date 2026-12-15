"""Diagnóstico seguro da BrasilAPI: retorna somente status e metadados mínimos."""
import json, time
from http.server import BaseHTTPRequestHandler
from urllib.request import Request, urlopen

TEST_CNPJ = "00000000000191"  # CNPJ público do Banco do Brasil, usado apenas como teste de conectividade

def check_brasilapi():
    started=time.monotonic()
    req=Request(f"https://brasilapi.com.br/api/cnpj/v1/{TEST_CNPJ}",headers={"User-Agent":"ExperianStrategyAI/1.0","Accept":"application/json"})
    try:
        with urlopen(req,timeout=8) as response:
            payload=json.loads(response.read().decode("utf-8"))
            return {"name":"BrasilAPI · CNPJ","available":bool(payload),"status_code":response.status,"latency_ms":round((time.monotonic()-started)*1000),"test":"consulta pública de conectividade; dados pessoais/empresariais não são armazenados","returned_fields":["cnpj","razao_social"] if payload else []}
    except Exception as exc:
        return {"name":"BrasilAPI · CNPJ","available":False,"latency_ms":round((time.monotonic()-started)*1000),"error":"public_api_unavailable","message":"A BrasilAPI não respondeu ao teste. Tente novamente mais tarde."}

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path.split("?",1)[0]!="/api/brasilapi":
            self.send_response(404); self.end_headers(); return
        result=check_brasilapi(); raw=json.dumps(result,ensure_ascii=False).encode()
        self.send_response(200 if result["available"] else 503); self.send_header("Content-Type","application/json; charset=utf-8"); self.send_header("Cache-Control","no-store"); self.send_header("Content-Length",str(len(raw))); self.end_headers(); self.wfile.write(raw)
