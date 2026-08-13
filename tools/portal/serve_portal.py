#!/usr/bin/env python3
"""Serve Covalence ecosystem portal from bundle root (required for asset paths)."""
import http.server
import os
import socketserver
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[2]
BUNDLE = ROOT / "collaboration/20260812-120000"
APPS = (ROOT / "applications").resolve()
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8791


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(BUNDLE), **kwargs)

    def translate_path(self, path):
        path = unquote(path.split("?", 1)[0].split("#", 1)[0])
        if path.startswith("/applications/"):
            rel = path[len("/applications/") :]
            candidate = (APPS / rel).resolve()
            if os.path.commonpath([str(candidate), str(APPS)]) == str(APPS):
                return str(candidate)
        return super().translate_path(path)


if __name__ == "__main__":
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        url = f"http://127.0.0.1:{PORT}/assets/covalence-ecosystem-portal/"
        print(f"Serving bundle at {url}")
        print(f"Playbooks mounted at http://127.0.0.1:{PORT}/applications/")
        print("Ctrl+C to stop")
        httpd.serve_forever()
