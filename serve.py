#!/usr/bin/env python3
"""Lindebergs Profiling — lokaler Server ohne Caching.
Verhindert, dass der Browser eine alte, kaputte Fassung serviert.
Start:  python3 serve.py   (läuft auf http://localhost:8777)"""
import http.server, socketserver

PORT = 8777

class NoCacheHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store, no-cache, must-revalidate, max-age=0")
        self.send_header("Pragma", "no-cache")
        self.send_header("Expires", "0")
        super().end_headers()

    def log_message(self, *a):  # ruhig bleiben
        pass

socketserver.TCPServer.allow_reuse_address = True
with socketserver.TCPServer(("", PORT), NoCacheHandler) as httpd:
    print(f"Lindebergs Profiling läuft auf http://localhost:{PORT}  (kein Cache)")
    httpd.serve_forever()
