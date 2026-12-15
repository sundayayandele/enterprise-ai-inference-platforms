import json
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from benchmarks.load import request

class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        data = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        assert data["model"] == "test"
        body = json.dumps({"choices":[{"message":{"content":"ok"}}],"usage":{"completion_tokens":2}}).encode()
        self.send_response(200)
        self.send_header("Content-Length",str(len(body)))
        self.end_headers()
        self.wfile.write(body)

class Integration(unittest.TestCase):
    def test_local_http(self):
        with ThreadingHTTPServer(("127.0.0.1",0),Handler) as server:
            thread = threading.Thread(target=server.serve_forever)
            thread.start()
            try:
                result = request(f"http://127.0.0.1:{server.server_port}/v1/chat/completions","test","synthetic",16)
                self.assertEqual(result[1:],(2,True))
            finally:
                server.shutdown()
                thread.join()
