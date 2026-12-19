"""Local HTTP server: page + JSON API on 127.0.0.1 only."""
import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from .core import demo_input, plan
from .web import PAGINA

DEFAULT_PORT = 19620


def make_handler(port):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def _json(self, code, value):
            body = json.dumps(value).encode("utf-8")
            self.send_response(code)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self):
            if self.path == "/":
                body = PAGINA.encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)
            elif self.path == "/api/health":
                self._json(200, {"ok": True, "agente": "ara1962", "porta": port})
            elif self.path == "/api/demo":
                self._json(200, plan(demo_input()))
            else:
                self._json(404, {"error": "not found"})

        def do_POST(self):
            if self.path != "/api/banchan":
                self._json(404, {"error": "not found"})
                return
            try:
                length = int(self.headers.get("Content-Length", 0))
                payload = json.loads(self.rfile.read(length) or b"{}")
                self._json(200, plan(payload))
            except Exception as exc:  # validation / JSON errors -> 400
                self._json(400, {"error": str(exc)})

    return Handler


def make_server(port):
    return ThreadingHTTPServer(("127.0.0.1", port), make_handler(port))


def serve():
    port = int(os.environ.get("ARA_PORT", DEFAULT_PORT))
    server = make_server(port)
    print(f"ara1962 http://127.0.0.1:{server.server_address[1]}", flush=True)
    server.serve_forever()
