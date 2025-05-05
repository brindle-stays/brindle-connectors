"""Test connectors: python check.py [names] [--switched-off]

--switched-off   as on 29 March: the old interface doesn't answer any more
"""
import argparse
import importlib
import io
import re
import sys
import unittest
from pathlib import Path
from textwrap import shorten

sys.dont_write_bytecode = True  # after a git checkout, old compiled files would lie

from register import INTERFACE  # noqa: E402
from stayline import world  # noqa: E402

NAMES = sorted(file.stem for file in Path("connectors").glob("[a-z]*.py"))


def wrong_in_register(name):
    """The list has to say what the program does."""
    code = Path("connectors", f"{name}.py").read_text(encoding="utf-8")
    uses = "old" if "import old" in code else "new"
    return "" if INTERFACE.get(name) == uses else f"register.py doesn't say {uses}"


def reason(report):
    """The line of a long report that says what was wrong, without the first words."""
    line = [line for line in report.splitlines() if re.match(r"[\w.]+: ", line)][-1]
    return re.sub(r"^([a-z]+\.)+|^AssertionError: (\w+ differ: )?", "", line)


def check(name):
    """Returns ok or not, and what happened in a few words."""
    tests = unittest.defaultTestLoader.loadTestsFromModule(
        importlib.import_module(f"tests.test_{name}"))
    result = unittest.TextTestRunner(stream=io.StringIO()).run(tests)
    bad = result.failures + result.errors
    good = result.testsRun - len(bad) - len(result.skipped)
    words = [f"{len(bad)} of {result.testsRun} failed: {reason(bad[0][1])}" if bad
             else f"{good} passed"]
    words += [f"{len(result.skipped)} skipped"] if result.skipped else []
    words += [wrong_in_register(name)] if wrong_in_register(name) else []
    return not bad and not wrong_in_register(name), ", ".join(words)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("names", nargs="*")
    parser.add_argument("--switched-off", action="store_true")
    asked = parser.parse_args()
    world.old_is_on = not asked.switched_off
    results = {name: check(name) for name in asked.names or NAMES}
    bad = [name for name, (ok, _) in results.items() if not ok]
    for name in asked.names or bad[:8]:
        ok, words = results[name]
        line = shorten(f"{name}: {words}", 80, placeholder=" ...")
        print(f"{'ok' if ok else 'FAILED':<7} {line}")
    print(f"{len(results)} checked, {len(results) - len(bad)} ok, {len(bad)} failed")
    raise SystemExit(bool(bad))


if __name__ == "__main__":
    main()
