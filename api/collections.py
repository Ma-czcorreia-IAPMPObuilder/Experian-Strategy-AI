"""Vercel Python Function — POST /api/collections/strategy."""
from http.server import BaseHTTPRequestHandler
import json
from api.collections_strategy import build_collection_strategy
class handler(BaseHTTPRequestHandler):
 def _send(self,status,payload):
  raw=json.dumps(payload,ensure_ascii=False).encode("utf-8")
  self.send_response(status);self.send_header("Content-Type","application/json; charset=utf-8")
  self.send_header("Cache-Control","no-store");self.send_header("Content-Length",str(len(raw)))
  self.end_headers();self.wfile.write(raw)
 def do_GET(self): self._send(405,{"ok":False,"code":"method_not_allowed"})
 def do_POST(self):
  try:
   size=int(self.headers.get("Content-Length","0"))
   if size<=0 or size>4000:return self._send(413,{"ok":False,"code":"payload_too_large"})
   data=json.loads(self.rfile.read(size).decode("utf-8"))
   if not isinstance(data,dict):return self._send(400,{"ok":False,"code":"invalid_payload"})
   self._send(200,{"ok":True,"strategy":build_collection_strategy(data.get("receivable_id"))})
  except (UnicodeDecodeError,json.JSONDecodeError): self._send(400,{"ok":False,"code":"invalid_json"})
  except ValueError as exc: self._send(400,{"ok":False,"code":str(exc)})
