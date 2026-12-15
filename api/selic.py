import json
from http.server import BaseHTTPRequestHandler
from urllib.request import urlopen,Request
from datetime import datetime
from zoneinfo import ZoneInfo

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        try:
            req=Request('https://api.bcb.gov.br/dados/serie/bcdata.sgs.432/dados/ultimos/1?formato=json',headers={'User-Agent':'ExperianStrategyAI/3.0'})
            with urlopen(req,timeout=8) as r: data=json.loads(r.read().decode())
            item=data[-1] if data else {}
            item_date=datetime.strptime(item.get('data',''),'%d/%m/%Y').date() if item.get('data') else None
            today=datetime.now(ZoneInfo('America/Sao_Paulo')).date()
            if item_date and item_date > today:
                result={'source':'Banco Central do Brasil — SGS 432','available':False,'code':'bcb_future_date','date':item.get('data'),
                        'message':'A série pública retornou uma observação futura. O valor foi bloqueado para evitar apresentar uma taxa como atual.'}
                status=503
            else:
                result={'source':'Banco Central do Brasil — SGS 432','date':item.get('data'),'value':item.get('valor'),'available':bool(item),
                        'use':'contexto macroeconômico; não determina score ou probabilidade de pagamento'}
                status=200 if item else 503
        except Exception:
            result={'source':'Banco Central do Brasil — SGS 432','available':False,'code':'bcb_unavailable','message':'API pública indisponível ou resposta inválida; tente novamente.'}
            status=503
        raw=json.dumps(result,ensure_ascii=False).encode(); self.send_response(status); self.send_header('Content-Type','application/json; charset=utf-8'); self.send_header('Cache-Control','public, max-age=300'); self.send_header('Content-Length',str(len(raw))); self.end_headers(); self.wfile.write(raw)
