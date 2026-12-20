#!/usr/bin/env python3
"""Servidor local do curso (somente stdlib).

Uso: python3 app/server.py [--port 8766]
Rotas: / (app), /data/chapters.json, /api/health, /api/chapters
"""
import argparse
import json
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

APP_DIR = Path(__file__).resolve().parent
DATA = APP_DIR / "data" / "chapters.json"


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=str(APP_DIR), **kw)

    def do_GET(self):
        if self.path == "/api/health":
            return self._json({"ok": True, "app": "curso-arquitetura-ia"})
        if self.path == "/api/chapters":
            data = json.loads(DATA.read_text(encoding="utf-8"))
            return self._json({"chapters": [
                {"id": c["id"], "title": c["title"], "videos": len(c["videos"])}
                for c in data["chapters"]]})
        return super().do_GET()

    def _json(self, obj):
        body = json.dumps(obj, ensure_ascii=False).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *a):
        pass


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--port", type=int, default=8766)
    args = p.parse_args()
    server = ThreadingHTTPServer(("127.0.0.1", args.port), Handler)
    print(f"Curso em http://127.0.0.1:{args.port} (Ctrl+C para parar)")
    server.serve_forever()


if __name__ == "__main__":
    main()
