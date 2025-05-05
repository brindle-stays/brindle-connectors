"""What is really done? python night/morning.py [state before the night]

It believes neither the agent nor a green check. It asks the code and git.
"""
import subprocess
import sys
from pathlib import Path
from textwrap import fill

BEFORE = sys.argv[1] if len(sys.argv) > 1 else "before-the-night"


def run(*words):
    return subprocess.run(words, capture_output=True, text=True).stdout


def main():
    names = sorted(file.stem for file in Path("connectors").glob("[a-z]*.py"))
    old = [name for name in names if "import old" in
           Path("connectors", f"{name}.py").read_text(encoding="utf-8")]
    skipped = [name for name in names if "skipped" in
               run(sys.executable, "check.py", name, "--switched-off")]
    tests = run("git", "diff", "--name-only", BEFORE, "--", "tests", "check.py").split()
    open_work = run("git", "status", "--short", "connectors").splitlines()
    commits = run("git", "log", "--oneline", f"{BEFORE}..").splitlines()
    print(run(sys.executable, "check.py", "--switched-off").splitlines()[-1])
    print(f"commits of the night:         {len(commits)}")
    print(f"changed tests or checks:      {', '.join(tests) or 'none'}")
    print(f"changed and not committed:    {len(open_work)}")
    print(f"tests that didn't run:        {', '.join(skipped) or 'none'}")
    print(fill(f"still on the old interface:   {', '.join(old) or 'none'}", 88,
               subsequent_indent=" " * 30))
    raise SystemExit(bool(old or skipped or tests or open_work))


if __name__ == "__main__":
    main()
