"""Local HTTP server, 127.0.0.1 only, zero dependencies."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from .core import analyze, DEMO
from .web import PAGINA

PORTA = 18380

class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass
    def _send(self, code, body, ctype="application/json"):
        data = body.encode("utf-8") if isinstance(body, str) else body
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)
    def do_GET(self):
        if self.path == "/":
            self._send(200, PAGINA, "text/html; charset=utf-8")
        elif self.path == "/api/health":
            self._send(200, json.dumps({"ok": True, "agente": "ara1838", "porta": PORTA}, separators=(",", ":")))
        elif self.path == "/api/demo":
            self._send(200, json.dumps(analyze(DEMO)))
        else:
            self._send(404, "not found", "text/plain")
    def do_POST(self):
        if self.path not in ("/api/analyze", "/api/plan"):
            self._send(404, "not found", "text/plain"); return
        try:
            length = int(self.headers.get("Content-Length", 0))
            data = json.loads(self.rfile.read(length) or b"{}")
        except Exception:
            self._send(400, json.dumps({"error": "invalid JSON"})); return
        self._send(200, json.dumps(analyze(data)))

def make_server(port=PORTA):
    return ThreadingHTTPServer(("127.0.0.1", port), Handler)

def serve():
    print(f"ARA 1838 at http://127.0.0.1:{PORTA}")
    make_server().serve_forever()
