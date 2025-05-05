"""Let it work through the night: python night/start.py [--turns 15] [--dollars 1]

The goal stands in night/goal.md. Two limits hold it: the turns inside the goal, and
the money here. Nobody is there to say yes: what would need a person is refused.
"""
import argparse
import json
import subprocess
from pathlib import Path
from textwrap import fill


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--turns", default="15")
    parser.add_argument("--dollars", default="1")
    parser.add_argument("--model", default="haiku")
    asked = parser.parse_args()
    goal = Path("night/goal.md").read_text(encoding="utf-8")
    done = subprocess.run(
        ["claude", "-p", goal.replace("15 turns", f"{asked.turns} turns"),
         "--model", asked.model, "--permission-mode", "auto",
         "--permission-prompts", "none", "--max-budget-usd", asked.dollars,
         "--output-format", "json"],
        capture_output=True, text=True, encoding="utf-8", stdin=subprocess.DEVNULL)
    result = json.loads(done.stdout)
    for line in result.get("result", result["subtype"]).splitlines():
        print(fill(line, 88, break_on_hyphens=False))
    print(f"\n{result['num_turns']} steps, {result['duration_ms'] / 1000:.0f} seconds, "
          f"{100 * result['total_cost_usd']:.1f} cents, end: {result['subtype']}")


if __name__ == "__main__":
    main()
