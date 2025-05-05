"""Three agents pick their next connector at the same moment: python split/choose.py

They only choose here, they change nothing. With --claims each one has to write its
choice down first, and a choice that is taken already is refused.
"""
import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

WISH = ("You are {who}, one of three agents in this repository. Run `python check.py "
        "--switched-off`: a connector that fails there still has to be moved to the "
        "new interface. Choose the one that you would move now. Change no file. ")
CLAIM = ("Before you decide, run `python split/claims.py take NAME --who {who}`. "
         "If it says no, choose another connector and claim that one. ")
END = "Your last line is only the name of the connector."


def choose(who):
    prompt = (WISH + CLAIM * ("--claims" in sys.argv) + END).format(who=who)
    done = subprocess.run(
        ["claude", "-p", prompt, "--model", "haiku", "--permission-mode", "auto",
         "--disallowedTools", "Agent", "Edit", "Write", "--output-format", "json"],
        capture_output=True, text=True, encoding="utf-8", stdin=subprocess.DEVNULL)
    result = json.loads(done.stdout)
    name = result["result"].strip().splitlines()[-1].strip("`*. ")
    return who, name, result["total_cost_usd"]


def main():
    with ThreadPoolExecutor() as together:
        answers = list(together.map(choose, ["anna", "bo", "chris"]))
    for who, name, _ in answers:
        print(f"{who:<6} works on {name}")
    twice = len(answers) - len({name for _, name, _ in answers})
    print(f"work done twice: {twice}   "
          f"({100 * sum(dollars for *_, dollars in answers):.1f} cents)")


if __name__ == "__main__":
    main()
