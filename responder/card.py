"""The card for a person: python responder/card.py --branch main

It has the facts, the choice and the time limit.

Whether somebody is woken is decided here, by a rule, and not by the agent.
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path
from textwrap import fill

HERE = Path(__file__).parent
CARD = """# {headline}

**Facts**
- Broken: {what}
- Hit: {hit} of our connectors
- Cause: {cause} ({where})
- The check with the proposal: {check}
- Not sure: {not_sure}

**Your choice**
{choice}

**Time limit:** {limit}
"""


def check():
    """The build's own words, after the proposal. The agent's word doesn't count."""
    done = subprocess.run([sys.executable, "check.py"], capture_output=True, text=True)
    return done.returncode == 0, done.stdout.splitlines()[-1]


FEW = 3  # more broken connectors than this can't wait for the morning


def decide(branch, hit, repaired):
    """Wake a person only if the night can't wait."""
    if branch != "main":
        return False, "1 repair the branch, or 2 give it up", (
            "9:00 in the morning. The branch hurts nobody until then.")
    if hit > FEW or not repaired:
        first = ("read the draft and merge it" if repaired
                 else "go back to the last green commit")
        return True, f"1 {first}, or 2 call the supplier", (
            "20 minutes. Then the next person on the list is called.")
    return False, "1 read the draft and merge it, or 2 close it and say why", (
        "9:00 in the morning. Until then nothing is merged and nobody is called.")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--branch", default="main")
    branch = parser.parse_args().branch
    answer = json.loads((HERE / "answer.json").read_text(encoding="utf-8"))
    changed = (HERE / "proposal.diff").read_text(encoding="utf-8").strip()
    green, words = check()
    wake, choice, limit = decide(branch, answer["hit"], green and bool(changed))
    headline = f"{'WAKE' if wake else 'Morning'}: the build of {branch} is broken"
    card = CARD.format(headline=headline, check=words, choice=choice, limit=limit,
                       **answer)
    (HERE / "card.md").write_text(card, encoding="utf-8")
    for line in card.splitlines():  # the file keeps its long lines for GitHub
        print(fill(line, 88, subsequent_indent="  "))


if __name__ == "__main__":
    main()
