from http.server import HTTPServer, BaseHTTPRequestHandler

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Hello from Python running inside Kubernetes!")

HTTPServer(("0.0.0.0", 3000), Handler).serve_forever()
