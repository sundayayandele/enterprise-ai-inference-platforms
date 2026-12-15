import json
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from benchmarks.stream import measure

class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        assert body["stream"] is True
        events = [{"choices":[{"delta":{"content":"hello"}}]}, {"choices":[{"delta":{"content":" world"}}]}, {"choices":[],"usage":{"completion_tokens":2}}]
        payload = "".join("data: "+json.dumps(e)+"\n\n" for e in events)
        if self.path != "/truncated":
            payload += "data: [DONE]\n\n"
        data = payload.encode()
        self.send_response(200)
        self.send_header("Content-Type","text/event-stream")
        self.send_header("Content-Length",str(len(data)))
        self.end_headers()
        self.wfile.write(data)

class StreamIntegration(unittest.TestCase):
    def test_stream_and_truncation(self):
        with ThreadingHTTPServer(("127.0.0.1",0),Handler) as server:
            thread=threading.Thread(target=server.serve_forever)
            thread.start()
            try:
                url=f"http://127.0.0.1:{server.server_port}"
                result=measure(url+"/ok","test")
                self.assertEqual(result["completion_tokens"],2)
                self.assertGreaterEqual(result["ttft_seconds"],0)
                with self.assertRaises(ValueError):
                    measure(url+"/truncated","test")
            finally:
                server.shutdown()
                thread.join()
