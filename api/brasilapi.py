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
            sample = {
                "razao_social": payload.get("razao_social"),
                "situacao_cadastral": payload.get("descricao_situacao_cadastral"),
                "municipio": payload.get("municipio"),
                "uf": payload.get("uf"),
            }
            sample = {key: value for key, value in sample.items() if value not in (None, "")}
            return {"name":"BrasilAPI · CNPJ","available":bool(payload),"status_code":response.status,
                    "latency_ms":round((time.monotonic()-started)*1000),
                    "test":"consulta pública de conectividade; amostra resumida não é armazenada",
                    "test_cnpj_masked":"00.000.000/0001-91",
                    "sample_values":sample,"returned_fields":list(sample.keys())}
    except Exception as exc:
        return {"name":"BrasilAPI · CNPJ","available":False,"latency_ms":round((time.monotonic()-started)*1000),"error":"public_api_unavailable","message":"A BrasilAPI não respondeu ao teste. Tente novamente mais tarde."}

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path.split("?",1)[0]!="/api/brasilapi":
            self.send_response(404); self.end_headers(); return
        result=check_brasilapi(); raw=json.dumps(result,ensure_ascii=False).encode()
        self.send_response(200 if result["available"] else 503); self.send_header("Content-Type","application/json; charset=utf-8"); self.send_header("Cache-Control","no-store"); self.send_header("Content-Length",str(len(raw))); self.end_headers(); self.wfile.write(raw)
