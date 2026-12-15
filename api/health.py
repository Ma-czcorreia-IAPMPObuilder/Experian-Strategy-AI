import json, os
from http.server import BaseHTTPRequestHandler
class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        body=json.dumps({"status":"ok","service":"experian-strategy-ai-agent","model":os.getenv("OPENAI_MODEL","gpt-6-luna"),"openai_configured":bool(os.getenv("OPENAI_API_KEY")),"mode":"openai-responses-tool-calling" if os.getenv("OPENAI_API_KEY") else "deterministic-demo","external_actions":False}).encode()
        self.send_response(200); self.send_header("Content-Type","application/json; charset=utf-8"); self.send_header("Cache-Control","no-store"); self.send_header("Content-Length",str(len(body))); self.end_headers(); self.wfile.write(body)
