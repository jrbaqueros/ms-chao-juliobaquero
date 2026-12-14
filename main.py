from http.server import BaseHTTPRequestHandler, HTTPServer

class Handler(BaseHTTPRequestHandler):

    def do_GET(self):

        if self.path == "/chao":
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"chao")

        elif self.path == "/live":
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"ok")

        else:
            self.send_response(404)
            self.end_headers()

print("Servidor ms-chao iniciado")

HTTPServer(
    ("0.0.0.0", 8000),
    Handler
).serve_forever()