from http.server import HTTPServer, BaseHTTPRequestHandler
import subprocess, html
from urllib.parse import parse_qs

class App(BaseHTTPRequestHandler):

    def do_GET(self):
        self.show("")

    def do_POST(self):
        n = int(self.headers["Content-Length"])

        cmd = parse_qs(self.rfile.read(n).decode())["cmd"][0]

        try:
            # Command execution omitted
            self.show("Command execution omitted", cmd)

        except Exception as e:
            self.show(str(e), cmd)

    def show(self, out, cmd=""):

        page = f"""<h1>Kali Terminal</h1>
        <form method="POST">
        <input name="cmd" placeholder="Linux command"
        value="{html.escape(cmd, quote=True)}">
        <button>Execute</button></form>
        <pre>{html.escape(out)}</pre>"""

        self.send_response(200)
        self.send_header("Content-Type", "text/html")
        self.end_headers()
        self.wfile.write(page.encode())


HTTPServer(("0.0.0.0", 8000), App).serve_forever()