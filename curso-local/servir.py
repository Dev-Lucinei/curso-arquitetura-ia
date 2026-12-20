#!/usr/bin/env python3
"""Serve o curso local fiel (dist/) em http://127.0.0.1:8766 — só stdlib."""
import http.server
import os
import socketserver

PORTA = int(os.environ.get("PORTA", "8766"))
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dist")


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=RAIZ, **kw)


if __name__ == "__main__":
    if not os.path.exists(os.path.join(RAIZ, "index.html")):
        raise SystemExit("dist/ não existe: rode antes `bun install && bun run build`")
    with socketserver.TCPServer(("127.0.0.1", PORTA), Handler) as srv:
        print(f"Curso local em http://127.0.0.1:{PORTA} (Ctrl+C para parar)")
        srv.serve_forever()
