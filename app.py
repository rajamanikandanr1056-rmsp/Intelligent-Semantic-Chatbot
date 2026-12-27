import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from engine import Chatbot

bot = Chatbot()
page = Path(__file__).with_name('index.html').read_bytes()

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != '/':
            self.send_error(404)
            return
        self.send_response(200)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.end_headers()
        self.wfile.write(page)

    def do_POST(self):
        if self.path != '/chat':
            self.send_error(404)
            return
        try:
            size = int(self.headers.get('Content-Length', 0))
            if not 0 < size <= 8192:
                raise ValueError()
            data = json.loads(self.rfile.read(size))
            result = bot.reply(str(data.get('message', '')), data.get('context'))
        except (ValueError, TypeError, AttributeError):
            self.send_error(400)
            return
        body = json.dumps(result).encode()
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.end_headers()
        self.wfile.write(body)

if __name__ == '__main__':
    print('Open http://127.0.0.1:8000 in your browser. Press Ctrl+C to stop.')
    HTTPServer(('127.0.0.1', 8000), Handler).serve_forever()
