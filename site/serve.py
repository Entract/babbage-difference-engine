"""Open the engine on this computer only: python serve.py [port], then http://127.0.0.1:8171/"""
import http.server, os, sys, functools
class H(http.server.SimpleHTTPRequestHandler):
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map, '.js': 'text/javascript', '.mjs': 'text/javascript', '.webp': 'image/webp', '.ttf': 'font/ttf'}
    def end_headers(s): s.send_header('Cache-Control','no-store'); super().end_headers()
    def log_message(s, *a): pass
class S(http.server.ThreadingHTTPServer): request_queue_size = 128          # the usual 5 drops files when two pages open together
S(('127.0.0.1',int(sys.argv[1]) if len(sys.argv) > 1 else 8171), functools.partial(H, directory=os.path.dirname(os.path.abspath(__file__)))).serve_forever()
