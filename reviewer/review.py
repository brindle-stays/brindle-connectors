"""An AI reviewer reads old changes, and nothing it says stops anybody.

python reviewer/review.py 04 11     read these with real Claude (about a cent each)
python reviewer/review.py --ask 04  first say yourself what you think
--rules first   the first version of its instructions, to compare
--model NAME    haiku is the default     --keep FILE   add the verdicts to this file
"""
import argparse
import json
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from textwrap import fill, shorten

HERE = Path(__file__).parent
VERDICT = {"type": "object", "required": ["verdict", "line", "why"], "properties": {
    "verdict": {"enum": ["pass", "block"]},
    "line": {"type": "string", "description": "the line with the fault, or empty"},
    "why": {"type": "string", "description": "one short sentence"}}}


def read(file):
    return file.read_text(encoding="utf-8")


def change(number):
    return read(HERE / "changes" / f"{number}.diff")


def review(number, model, rules):
    """It sees the change and two pages, has no tools, and doesn't know the labels."""
    pages = [read(HERE.parent / "CLAUDE.md"),
             read(HERE.parent / "docs" / "new-interface.md"), change(number)]
    done = subprocess.run(
        ["claude", "-p", "--model", model, "--tools", "", "--output-format", "json",
         "--system-prompt-file", HERE / "instructions" / f"{rules}.md",
         "--no-session-persistence",
         "--json-schema", json.dumps(VERDICT)], input="\n\n---\n\n".join(pages),
        capture_output=True, text=True, encoding="utf-8", cwd=Path.home())
    answer = json.loads(done.stdout)
    return {"change": number, "reviewer": f"{model}, {rules} rules",
            "dollars": answer["total_cost_usd"], **answer["structured_output"]}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("changes", nargs="*")
    parser.add_argument("--ask", action="store_true")
    parser.add_argument("--model", default="haiku")
    parser.add_argument("--rules", default="second")
    parser.add_argument("--keep", type=Path)
    asked = parser.parse_args()
    if asked.ask:  # who sees the machine's answer first tends to follow it
        for number in asked.changes:
            input(f"{change(number)}\nYour verdict for {number}, pass or block: ")
    numbers = asked.changes or sorted(file.stem for file in HERE.glob("changes/*.diff"))
    with ThreadPoolExecutor(5) as together:
        for one in together.map(
                lambda number: review(number, asked.model, asked.rules), numbers):
            why = shorten(one["why"], 200, placeholder=" ...")
            print(fill(f"{one['change']}  {one['verdict']:<6} {why}", 88,
                       subsequent_indent=" " * 11))
            if asked.keep:
                with open(asked.keep, "a", encoding="utf-8") as file:
                    file.write(json.dumps(one) + "\n")


if __name__ == "__main__":
    main()
