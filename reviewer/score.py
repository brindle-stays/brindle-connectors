"""What is the reviewer worth? python reviewer/score.py [--which] [file]

It holds the saved verdicts against the labels. Bugs that were caught and false alarms
are two numbers: one alone says nothing.
"""
import json
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).parent


def verdicts(file):
    """For each reviewer: each change with all its verdicts."""
    found = defaultdict(lambda: defaultdict(list))
    for line in file.read_text(encoding="utf-8").splitlines():
        one = json.loads(line)
        found[one["reviewer"]][one["change"]].append(one["verdict"] == "block")
    return found


def main():
    words = [word for word in sys.argv[1:] if word != "--which"]
    file = Path(words[0]) if words else HERE / "verdicts.jsonl"
    labels = json.loads((HERE / "labels.json").read_text(encoding="utf-8"))
    bugs = {number for number, one in labels.items() if one["bug"]}
    print(f"{len(labels)} old changes, all approved: {len(bugs)} had a bug")
    for name, changes in verdicts(file).items():
        of_bugs = [said for number in bugs for said in changes[number]]
        healthy = [said for number in set(labels) - bugs for said in changes[number]]
        print(f"{name:<22} bugs caught {sum(of_bugs)} of {len(of_bugs)}   "
              f"false alarms {sum(healthy)} of {len(healthy)}")
        if "--which" in sys.argv:
            for number, said in sorted(changes.items()):
                if sum(said) != len(said) * labels[number]["bug"]:
                    label = "bug" if labels[number]["bug"] else "healthy"
                    print(f"   {number} {label:<8} blocked {sum(said)} of {len(said)}"
                          f"  {labels[number]['title']}")


if __name__ == "__main__":
    main()
