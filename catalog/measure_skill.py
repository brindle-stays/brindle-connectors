"""Is a Skill good enough for everybody? python catalog/measure_skill.py owner-letter

Ten tasks, three ways: without the Skill, with it, and with it beside the other one
that is already in the catalog. Real Claude, 4 cents. --saved shows the last run.
"""
import json
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from grade import GRADERS

HERE = Path(__file__).parent
ALL = sorted(folder.name for folder in (HERE / "skills").iterdir())


def ask(skills, task):
    """One task in an empty folder that has only these Skills."""
    with tempfile.TemporaryDirectory() as folder:
        for name in skills:
            shutil.copytree(HERE / "skills" / name,
                            Path(folder) / ".claude" / "skills" / name)
        done = subprocess.run(
            ["claude", "-p", f"{task} Answer with the text only.", "--model", "haiku",
             "--tools", "Skill", "--allowedTools", "Skill", "--output-format",
             "stream-json", "--verbose", "--setting-sources", "project",
             "--no-session-persistence"], cwd=folder, capture_output=True, text=True,
            encoding="utf-8", stdin=subprocess.DEVNULL)
    events = [json.loads(line) for line in done.stdout.splitlines()]
    used = [part["input"]["skill"] for event in events if event["type"] == "assistant"
            for part in event["message"]["content"] if part.get("name") == "Skill"]
    return {"task": task, "used": used, "text": events[-1]["result"],
            "dollars": events[-1]["total_cost_usd"]}


def measure(name):
    text = (HERE / "tasks" / f"{name}.txt").read_text(encoding="utf-8")
    tasks = [" ".join(task.split()) for task in text.split("\n\n")]
    with ThreadPoolExecutor(6) as together:
        return {way: list(together.map(lambda task: ask(skills, task), tasks))
                for way, skills in (("without", []), ("with", [name]), ("beside", ALL))}


def main():
    name = sys.argv[1]
    file = HERE / "saved" / f"{name}.json"
    if "--saved" not in sys.argv:
        file.parent.mkdir(exist_ok=True)
        file.write_text(json.dumps(measure(name), indent=1), encoding="utf-8")
    for way, runs in json.loads(file.read_text(encoding="utf-8")).items():
        good = [all(GRADERS[name](run["text"]).values()) for run in runs]
        used = sum(name in run["used"] for run in runs)
        print(f"{name}, {way:<8} {sum(good):>2} of {len(good)} good   "
              f"Skill used {used:>2} times   "
              f"{100 * sum(run['dollars'] for run in runs):.1f} cents")


if __name__ == "__main__":
    main()
