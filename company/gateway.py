"""The one door to the model: python company/gateway.py

It passes every request on and writes down who asked which model. A real one also
holds the company's key, so that no developer has it.
"""
import http.client
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PORT, MODEL_API = 8430, "api.anthropic.com"
NOT_PASSED_ON = {"host", "connection", "transfer-encoding", "accept-encoding"}


class Gateway(BaseHTTPRequestHandler):
    def do_POST(self):
        body = self.rfile.read(int(self.headers["content-length"]))
        headers = {name: value for name, value in self.headers.items()
                   if name.lower() not in NOT_PASSED_ON}
        line = http.client.HTTPSConnection(MODEL_API)
        line.request("POST", self.path, body, headers)
        reply = line.getresponse()
        print(f"{reply.status}  {json.loads(body).get('model')}  {len(body):,} bytes",
              flush=True)
        self.send_response(reply.status)
        for name, value in reply.getheaders():
            if name.lower() not in NOT_PASSED_ON:
                self.send_header(name, value)
        self.end_headers()
        while piece := reply.read1(65_536):  # word by word, as it arrives
            self.wfile.write(piece)

    def log_message(self, *_):
        pass


if __name__ == "__main__":
    print(f"gateway: http://localhost:{PORT} -> {MODEL_API}", flush=True)
    ThreadingHTTPServer(("localhost", PORT), Gateway).serve_forever()
