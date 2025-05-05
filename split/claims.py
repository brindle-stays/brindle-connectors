"""Who works on what, and until when: python split/claims.py take ruth_keller --who anna

take NAME   mine for half an hour, unless somebody else is on it
free NAME   done, or given up
list        all claims
"""
import argparse
import json
import subprocess
from datetime import datetime, timedelta
from pathlib import Path


def folder():
    """All worktrees of a repository share its .git folder, so they share the claims."""
    shared = subprocess.run(["git", "rev-parse", "--git-common-dir"], check=True,
                            capture_output=True, text=True).stdout.strip()
    place = Path(shared) / "claims"
    place.mkdir(exist_ok=True)
    return place


def read(file):
    claim = json.loads(file.read_text(encoding="utf-8"))
    return claim["who"], datetime.fromisoformat(claim["until"])


def take(name, who, minutes):
    file, now = folder() / f"{name}.json", datetime.now()
    if file.exists():
        owner, until = read(file)
        if until > now and owner != who:
            return f"no: {owner} works on {name} until {until:%H:%M}"
        file.unlink()  # it has run out: whoever left it can't block us
    try:  # "x" fails when the file exists, so only one of two can win
        with open(file, "x", encoding="utf-8") as out:
            json.dump({"who": who, "until": str(now + timedelta(minutes=minutes))}, out)
    except FileExistsError:
        return f"no: somebody took {name} a moment ago"
    return f"yes: {name} is yours until {now + timedelta(minutes=minutes):%H:%M}"


def show():
    for file in sorted(folder().glob("*.json")):
        who, until = read(file)
        state = "" if until > datetime.now() else "  (has run out)"
        print(f"{file.stem:<22} {who:<12} until {until:%H:%M}{state}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("what", choices=["take", "free", "list"])
    parser.add_argument("name", nargs="?")
    parser.add_argument("--who", default="me")
    parser.add_argument("--minutes", type=float, default=30)
    asked = parser.parse_args()
    if asked.what == "list":
        return show()
    if asked.what == "free":
        return (folder() / f"{asked.name}.json").unlink(missing_ok=True)
    answer = take(asked.name, asked.who, asked.minutes)
    print(answer)
    raise SystemExit(answer.startswith("no"))


if __name__ == "__main__":
    main()
