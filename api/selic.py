import json
from http.server import BaseHTTPRequestHandler
from urllib.request import urlopen,Request
class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        try:
            req=Request('https://api.bcb.gov.br/dados/serie/bcdata.sgs.432/dados/ultimos/1?formato=json',headers={'User-Agent':'ExperianStrategyAI/3.0'})
            with urlopen(req,timeout=8) as r: data=json.loads(r.read().decode())
            item=data[-1] if data else {}; result={'source':'Banco Central do Brasil — SGS 432','date':item.get('data'),'value':item.get('valor'),'available':bool(item),'use':'contexto macroeconômico; não determina score ou probabilidade de pagamento'}
            status=200 if item else 503
        except Exception:
            result={'source':'Banco Central do Brasil — SGS 432','available':False,'message':'API pública indisponível; tente novamente.'}; status=503
        raw=json.dumps(result,ensure_ascii=False).encode(); self.send_response(status); self.send_header('Content-Type','application/json; charset=utf-8'); self.send_header('Cache-Control','public, max-age=300'); self.send_header('Content-Length',str(len(raw))); self.end_headers(); self.wfile.write(raw)
