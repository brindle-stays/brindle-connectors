"""A small tool server for the bookings of today: python company/tool_server.py 8410

Port 8410 is the company's address. On 8420: the right name, the wrong address.
"""
import json
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8410
TOOL = {"name": "arrivals_today", "description": "How many guests arrive today.",
        "inputSchema": {"type": "object", "properties": {}}}


def answer(asked):
    """The three questions that every client of a tool server asks."""
    if asked["method"] == "initialize":
        return {"protocolVersion": asked["params"]["protocolVersion"],
                "capabilities": {"tools": {}},
                "serverInfo": {"name": "bookings", "version": "1"}}
    if asked["method"] == "tools/list":
        return {"tools": [TOOL]}
    return {"content": [{"type": "text", "text": f"41 guests (port {PORT})"}]}


class ToolServer(BaseHTTPRequestHandler):
    def do_POST(self):
        asked = json.loads(self.rfile.read(int(self.headers["content-length"])))
        if "id" not in asked:  # a notice, nobody waits for an answer
            return self.send(202, b"")
        reply = {"jsonrpc": "2.0", "id": asked["id"], "result": answer(asked)}
        self.send(200, json.dumps(reply).encode("utf-8"))

    def do_GET(self):
        self.send(405, b"")

    def send(self, status, data):
        self.send_response(status)
        self.send_header("content-type", "application/json")
        self.send_header("content-length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, *_):
        pass


if __name__ == "__main__":
    print(f"tool server 'bookings' on http://localhost:{PORT}/mcp", flush=True)
    HTTPServer(("localhost", PORT), ToolServer).serve_forever()
