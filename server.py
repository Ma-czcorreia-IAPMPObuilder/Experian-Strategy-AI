#!/usr/bin/env python3
"""Servidor local compatível com o contrato serverless do Vercel."""
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from urllib.request import urlopen, Request
from pathlib import Path
import json, os, sys, uuid
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'api'))
from agent import run_agent, public_error_payload
from handoff import validate_submission as validate_handoff, forward_to_human
PORT=int(os.getenv('PORT','8000'))
class Handler(SimpleHTTPRequestHandler):
    def __init__(self,*args,**kwargs): super().__init__(*args,directory=str(ROOT),**kwargs)
    def send_json(self,obj,status=200):
        raw=json.dumps(obj,ensure_ascii=False).encode(); self.send_response(status); self.send_header('Content-Type','application/json; charset=utf-8'); self.send_header('Cache-Control','no-store'); self.send_header('Content-Length',str(len(raw))); self.end_headers(); self.wfile.write(raw)
    def do_GET(self):
        path=self.path.split('?',1)[0]
        if path=='/api/health': return self.send_json({'status':'ok','service':'experian-strategy-ai-agent','model':os.getenv('OPENAI_MODEL','gpt-6-luna'),'openai_configured':bool(os.getenv('OPENAI_API_KEY')),'mode':'openai-responses-tool-calling' if os.getenv('OPENAI_API_KEY') else 'deterministic-demo','external_actions':False})
        if path=='/api/brasilapi':
            from brasilapi import check_brasilapi
            result=check_brasilapi(); return self.send_json(result,200 if result['available'] else 503)
        if path=='/api/selic':
            try:
                req=Request('https://api.bcb.gov.br/dados/serie/bcdata.sgs.432/dados/ultimos/1?formato=json',headers={'User-Agent':'ExperianStrategyAI/3.0'})
                with urlopen(req,timeout=8) as response: data=json.loads(response.read().decode())
                item=data[-1] if data else {}; return self.send_json({'source':'Banco Central do Brasil — SGS 432','date':item.get('data'),'value':item.get('valor'),'available':bool(item),'use':'contexto macroeconômico; não determina score ou probabilidade de pagamento'})
            except Exception: return self.send_json({'source':'Banco Central do Brasil — SGS 432','available':False,'message':'API pública indisponível; tente novamente.'},503)
        return super().do_GET()
    def do_POST(self):
        route=self.path.split('?',1)[0]
        if route=='/api/collections/strategy':
            try:
                size=int(self.headers.get('Content-Length','0'))
                if size<=0 or size>4000: return self.send_json({'ok':False,'code':'payload_too_large'},413)
                body=json.loads(self.rfile.read(size).decode('utf-8'))
                from collections_strategy import build_collection_strategy
                return self.send_json({'ok':True,'strategy':build_collection_strategy(body.get('receivable_id'))})
            except (UnicodeDecodeError,json.JSONDecodeError): return self.send_json({'ok':False,'code':'invalid_json'},400)
            except ValueError as e: return self.send_json({'ok':False,'code':str(e)},400)
        if route=='/api/handoff':
            try:
                size=int(self.headers.get('Content-Length','0'))
                if size<=0 or size>8000: return self.send_json({'ok':False,'code':'payload_too_large'},413)
                payload=validate_handoff(json.loads(self.rfile.read(size).decode('utf-8')))
                status,result=forward_to_human(payload); result['request_id']=payload['request_id']
                return self.send_json(result,status)
            except (UnicodeDecodeError,json.JSONDecodeError): return self.send_json({'ok':False,'code':'invalid_json'},400)
            except ValueError as e: return self.send_json({'ok':False,'code':str(e)},400)
        if route not in ('/api/agent','/api/agent/demo'): return self.send_json({'error':'not_found'},404)
        request_id=str(uuid.uuid4())
        try:
            size=int(self.headers.get('Content-Length','0'))
            if size<=0 or size>20000: return self.send_json({'error':'invalid_payload_size'},413)
            body=json.loads(self.rfile.read(size).decode()); prompt=str(body.get('message','')).strip()
            if not prompt: return self.send_json({'error':'message_required'},400)
            if len(prompt)>3000: return self.send_json({'error':'message_too_long'},400)
            
            if route=='/api/agent/demo':
                from agent import demo_response
                result=demo_response(prompt); result['notice']='Fallback demonstrativo solicitado. Nenhuma chamada OpenAI ou ação externa foi executada.'; return self.send_json(result)
            return self.send_json(run_agent(prompt, request_id=request_id))
        except RuntimeError as e:
            payload=public_error_payload(e, request_id)
            print(f"[local] agent failure code={payload['code']} request_id={request_id}")
            return self.send_json(payload,502)
        except Exception: return self.send_json({'ok':False,'error':'agent_internal_error','message':'Falha interna. Consulte os logs do servidor.'},500)
    def log_message(self,fmt,*args): print('[local] '+(fmt%args))
if __name__=='__main__':
    print(f'Experian Strategy AI: http://127.0.0.1:{PORT}')
    print('Modo:', 'OpenAI Tool Calling' if os.getenv('OPENAI_API_KEY') else 'demo determinística (configure OPENAI_API_KEY)')
    ThreadingHTTPServer(('127.0.0.1',PORT),Handler).serve_forever()
