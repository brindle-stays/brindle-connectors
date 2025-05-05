"""What do the failures of the night share? python worktrees/numbers.py agent

Count them by any field: agent, at (the minute) or status_code.
"""
import json
import sys
from collections import Counter
from pathlib import Path

FILE = Path(__file__).parent / "night.jsonl"


def main():
    field = sys.argv[1] if len(sys.argv) > 1 else "agent"
    lines = [json.loads(line) for line in
             FILE.read_text(encoding="utf-8").splitlines()]
    failed = [line for line in lines if line["event"] == "api_error"]
    sent = Counter(line.get(field) for line in lines)
    print(f"{len(lines):,} requests, {len(failed)} failed, counted by {field}")
    for value, count in Counter(line[field] for line in failed).most_common(5):
        agents = len({line["agent"] for line in failed if line[field] == value})
        share = f"{count / sent[value]:.0%} of {sent[value]:,}"
        print(f"{value!s:<10} {count:>4} failed  {share:<14} {agents:>2} agents")


if __name__ == "__main__":
    main()
