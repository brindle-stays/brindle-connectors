"""Where the numbers of all coding agents arrive: python company/collector.py [port]

It keeps everything in fleet.jsonl and prints the lines that matter here.
"""
import json
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 4319
FILE = Path("fleet.jsonl")
PRINT = {"api_request", "api_error", "tool_decision", "claude_code.cost.usage",
         "claude_code.token.usage"}
SHOW = ("model", "type", "tool_name", "decision", "cost_usd", "error", "status_code")


def fields(entry):
    """OpenTelemetry writes {"key": ..., "value": {"stringValue": ...}}."""
    return {one["key"]: next(iter(one["value"].values()), None)
            for one in entry.get("attributes", [])}


def short(value):
    """0.0024 is enough for a price; long words are cut."""
    return str(round(value, 4) if isinstance(value, float) else value)[:24]


def points(body):
    """Numbers and events, each as name, value and fields."""
    for resource in body.get("resourceMetrics", []):
        for scope in resource["scopeMetrics"]:
            for metric in scope["metrics"]:
                for point in metric.get("sum", metric.get("gauge", {}))["dataPoints"]:
                    value = point.get("asDouble", point.get("asInt"))
                    yield metric["name"], float(value), fields(point)
    for resource in body.get("resourceLogs", []):
        for scope in resource["scopeLogs"]:
            for event in scope["logRecords"]:
                yield fields(event).get("event.name", "event"), None, fields(event)


class Collector(BaseHTTPRequestHandler):
    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["content-length"])))
        with open(FILE, "a", encoding="utf-8") as file:
            for name, value, about in points(body):
                file.write(json.dumps({"name": name, "value": value, **about}) + "\n")
                if name not in PRINT:
                    continue
                shown = " ".join(short(about[key]) for key in SHOW if key in about)
                number = "" if value is None else round(value, 4)
                print(f"{name:<24} {number} {shown}"[:88])
        sys.stdout.flush()
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"{}")

    def log_message(self, *_):
        pass


if __name__ == "__main__":
    print(f"collector on http://localhost:{PORT}", flush=True)
    HTTPServer(("localhost", PORT), Collector).serve_forever()
