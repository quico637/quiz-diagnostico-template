# Para ver el ejemplo:  python3 servidor.py   y abrir http://localhost:8792/quiz
import http.server, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
class H(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, p):
        r = super().translate_path(p)
        return r + '.html' if not os.path.exists(r) and os.path.exists(r + '.html') else r
    def do_GET(self):
        if self.path == '/':
            self.send_response(302); self.send_header('Location', '/quiz'); self.end_headers(); return
        super().do_GET()
    def end_headers(self):
        self.send_header('Cache-Control', 'no-store'); super().end_headers()
    def log_message(self, *a): pass
http.server.ThreadingHTTPServer(('127.0.0.1', 8792), H).serve_forever()
