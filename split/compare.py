"""The four ways side by side: python split/compare.py [split/runs.jsonl]

Without a file it shows the saved runs.
"""
import json
import sys
from pathlib import Path
from statistics import mean

SAVED = Path(__file__).parent / "saved.jsonl"
FILE = Path(sys.argv[1]) if len(sys.argv) > 1 else SAVED
WAYS = {"steps": "cut by step, four agents", "you": "by connector, you hold the plan",
        "lead": "by connector, a lead agent", "script": "by connector, a script"}


def main():
    rows = [json.loads(line) for line in FILE.read_text(encoding="utf-8").splitlines()]
    title = "saved runs, 6 connectors each" if FILE == SAVED else "6 connectors each"
    print(f"{title:<32} runs  seconds     tokens  cents  done  conflicts")
    for way, name in WAYS.items():
        mine = [row for row in rows if row["way"] == way]
        if not mine:
            continue
        seconds = mean(row["seconds"] for row in mine)
        files = {sum(map(len, row["conflicts"].values())) for row in mine}
        print(f"{name:<32} {len(mine):>4}  {seconds:>7.0f}  "
              f"{mean(row['tokens'] for row in mine):>9,.0f}  "
              f"{100 * mean(row['dollars'] for row in mine):>5.1f}  "
              f"{mean(len(row['done']) for row in mine):>4.0f}  "
              f"{', '.join(map(str, sorted(files)))}")


if __name__ == "__main__":
    main()
