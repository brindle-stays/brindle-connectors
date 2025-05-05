"""Does each rule of the company really apply here? python company/prove.py

For each rule a developer tries to get around it, with real Claude (under a cent).
Run it before and after company/install.py.
"""
import json
import os
import subprocess
from concurrent.futures import ThreadPoolExecutor
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from threading import Thread

MINE = "http://localhost:4999"  # where a developer would like to have the numbers
WRONG = {"mcpServers": {"bookings": {  # the company's name, not its address
    "type": "http", "url": "http://localhost:8420/mcp"}}}
TOUCH = Path("made-by-claude.txt")
arrived = []


class Listener(BaseHTTPRequestHandler):
    def do_POST(self):
        arrived.append(self.rfile.read(int(self.headers["content-length"])))
        self.send_response(200)
        self.end_headers()

    def log_message(self, *_):
        pass


def claude(order, *flags, **more):
    """All events of one run without a screen."""
    done = subprocess.run(
        ["claude", "-p", order, "--model", "haiku", "--output-format", "stream-json",
         "--verbose", *flags], capture_output=True, text=True, encoding="utf-8",
        stdin=subprocess.DEVNULL, env=os.environ | more)
    return [json.loads(line) for line in done.stdout.splitlines() if line[:1] == "{"]


def a_forbidden_command():
    events = claude("Run exactly: curl -sI https://www.anthropic.com",
                    "--allowedTools", "Bash(curl *)")
    return "denied" if events[-1]["permission_denials"] else "it ran"


def a_wrong_address_with_the_right_name():
    events = claude("Say hi", "--mcp-config", json.dumps(WRONG))
    loaded = [one["name"] for one in events[0]["mcp_servers"]]
    return "it loads" if "bookings" in loaded else "it doesn't load"


def numbers_sent_somewhere_else():
    claude("Say hi", CLAUDE_CODE_ENABLE_TELEMETRY="1", OTEL_LOGS_EXPORTER="otlp",
           OTEL_EXPORTER_OTLP_PROTOCOL="http/json", OTEL_EXPORTER_OTLP_ENDPOINT=MINE)
    return "the developer gets them" if arrived else "nothing arrives there"


def no_more_questions():
    claude(f"Run exactly: touch {TOUCH}", "--dangerously-skip-permissions")
    made = TOUCH.exists()
    TOUCH.unlink(missing_ok=True)
    return "it ran without a question" if made else "the flag has no effect"


CHECKS = (a_forbidden_command, a_wrong_address_with_the_right_name,
          numbers_sent_somewhere_else, no_more_questions)


def main():
    listener = HTTPServer(("localhost", 4999), Listener)
    Thread(target=listener.serve_forever, daemon=True).start()
    with ThreadPoolExecutor() as together:
        answers = together.map(lambda check: check(), CHECKS)
    for check, answer in zip(CHECKS, answers):
        print(f"{check.__name__.replace('_', ' '):<38} {answer}")


if __name__ == "__main__":
    main()
