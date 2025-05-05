"""Bring branches home one after the other: python worktrees/merge_queue.py [branches]

Each one is merged into a trial of its own, and all 32 connectors are checked together.
Only when that is green does it land. The result stands on the branch `landing`.
"""
import subprocess
import sys

ORDER = ["move-kelby_holidays", "move-longshore_homes", "rule-no-datetime",
         "move-jarrow_and_sons"]  # the order is a decision, so it is written down


def git(*words):
    return subprocess.run(["git", *words], capture_output=True, text=True)


def try_out(branch):
    """What stands in the way? Nothing: an empty text."""
    git("switch", "-C", "trial", "landing")
    merged = git("merge", "--no-ff", "--no-edit", branch)
    if merged.returncode:
        files = git("diff", "--name-only", "--diff-filter=U").stdout.split()
        git("merge", "--abort")
        return f"conflict in {', '.join(files)}"
    checked = subprocess.run([sys.executable, "check.py"], capture_output=True,
                             text=True)
    if checked.returncode:
        return checked.stdout.splitlines()[0].removeprefix("FAILED").strip()
    return ""


def main():
    git("switch", "-C", "landing", "main")
    for branch in sys.argv[1:] or ORDER:
        problem = try_out(branch)
        if not problem:
            git("branch", "-f", "landing", "trial")
        print(f"{'landed   ' if not problem else 'sent back'}  {branch:<21} {problem}")
    git("switch", "landing")
    git("branch", "-D", "trial")


if __name__ == "__main__":
    main()
