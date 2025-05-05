"""Move the last six connectors in four ways and compare: python split/measure.py you

steps    cut badly: four agents, each does one step in all six files
you      you hold the plan: six sessions that you start yourself
lead     an agent holds it: one session with a helper for each connector
script   a script holds it: the saved workflow .claude/workflows/move-connectors.js
"""
import json
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from plans import PLANS, SIX

KINDS = ("inputTokens", "outputTokens", "cacheReadInputTokens",
         "cacheCreationInputTokens")


def git(*words):
    return subprocess.run(["git", *words], capture_output=True, text=True).stdout


def session(item):
    """One session of Claude Code without a screen. A name gives it its own worktree."""
    name, order = item
    flags = ["--disallowedTools", "Workflow"] if "mover agent" in order else []
    place = ["--worktree", name] if name else []
    done = subprocess.run(
        ["claude", "-p", order, *place, "--model", "haiku", "--output-format", "json",
         "--permission-mode", "auto", *flags],
        capture_output=True, text=True, encoding="utf-8", stdin=subprocess.DEVNULL)
    return json.loads(done.stdout)


def merge_all():
    """Bring every branch home. A merge with a conflict is left out and counted."""
    branches = [line.split("refs/heads/")[1] for line in
                git("worktree", "list", "--porcelain").splitlines()
                if line.startswith("branch") and not line.endswith("/main")]
    waiting = {}
    for branch in branches:
        git("merge", "--no-edit", branch)
        if files := git("diff", "--name-only", "--diff-filter=U").split():
            waiting[branch] = files
            git("merge", "--abort")
    return branches, waiting


def main():
    way, start = sys.argv[1], time.monotonic()
    with ThreadPoolExecutor(6) as together:
        results = list(together.map(session, PLANS[way].items()))
    seconds = time.monotonic() - start
    branches, waiting = merge_all()
    done = [name for name in SIX if subprocess.run(
        [sys.executable, "check.py", name, "--switched-off"], capture_output=True
    ).returncode == 0]
    used = [model for one in results for model in one["modelUsage"].values()]
    row = {"way": way, "sessions": len(results), "branches": len(branches),
           "seconds": round(seconds),
           "tokens": sum(one[kind] for one in used for kind in KINDS),
           "dollars": round(sum(one["total_cost_usd"] for one in results), 3),
           "conflicts": waiting, "done": done}
    with open(Path("split") / "runs.jsonl", "a", encoding="utf-8") as file:
        file.write(json.dumps(row) + "\n")
    print(json.dumps(row, indent=1))


if __name__ == "__main__":
    main()
