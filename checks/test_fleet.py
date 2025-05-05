"""Do the parts of module 11 still work? python checks/test_fleet.py

No network and no Claude: only the code around it. Needs git. About ten seconds.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(HERE / "catalog"), str(HERE / "responder")]
sys.dont_write_bytecode = True


def run(*words, cwd=HERE):
    """Runs a program of this repository and gives back its end and its words."""
    env = os.environ | {"PYTHONIOENCODING": "utf-8", "PYTHONDONTWRITEBYTECODE": "1"}
    done = subprocess.run([sys.executable, *words], cwd=cwd, capture_output=True,
                          text=True, encoding="utf-8", env=env)
    return done.returncode, done.stdout + done.stderr


class Company(unittest.TestCase):
    def test_the_file_is_strict_json_with_every_rule(self):
        rules = json.loads((HERE / "company/managed-settings.json").read_text("utf-8"))
        self.assertIn("Bash(curl *)", rules["permissions"]["deny"])
        self.assertTrue(rules["allowManagedMcpServersOnly"])
        self.assertTrue(all("serverUrl" in one for one in rules["allowedMcpServers"]))


class Split(unittest.TestCase):
    def setUp(self):
        self.folder = Path(tempfile.mkdtemp())
        subprocess.run(["git", "init", "-q", self.folder], check=True)

    def tearDown(self):
        shutil.rmtree(self.folder, ignore_errors=True)

    def claim(self, *words):
        return run(str(HERE / "split/claims.py"), *words, cwd=self.folder)

    def test_only_the_first_one_gets_it(self):
        self.assertEqual(self.claim("take", "ruth_keller", "--who", "anna")[0], 0)
        end, words = self.claim("take", "ruth_keller", "--who", "bo")
        self.assertEqual((end, "anna works on" in words), (1, True))

    def test_a_claim_runs_out_by_itself(self):
        self.claim("take", "ruth_keller", "--who", "anna", "--minutes", "0")
        self.assertEqual(self.claim("take", "ruth_keller", "--who", "bo")[0], 0)


class Reviewer(unittest.TestCase):
    def test_twenty_changes_have_a_label_and_saved_verdicts(self):
        changes = {file.stem for file in (HERE / "reviewer/changes").glob("*.diff")}
        labels = json.loads((HERE / "reviewer/labels.json").read_text("utf-8"))
        lines = (HERE / "reviewer/verdicts.jsonl").read_text("utf-8").splitlines()
        self.assertEqual(len(changes), 20)
        self.assertEqual(changes, set(labels))
        self.assertEqual(changes, {json.loads(line)["change"] for line in lines})


class Catalog(unittest.TestCase):
    def test_the_code_knows_a_good_letter(self):
        from grade import owner_letter
        good = ("Your bookings: the connector moves\nYour bookings are safe.\n"
                "Questions? Call the owners' desk, extension 40.")
        self.assertTrue(all(owner_letter(good).values()))
        bad = owner_letter("Stayline changes its interface.")
        self.assertFalse(bad["no technical word"] or bad["last line"])

    def test_the_saved_runs_can_be_shown(self):
        for name in ("owner-letter", "clear-writing"):
            end, words = run("catalog/measure_skill.py", name, "--saved")
            self.assertEqual((end, words.count("of 10 good")), (0, 3), words)


class Responder(unittest.TestCase):
    def test_who_is_woken(self):
        from card import decide
        self.assertTrue(decide("main", hit=1, repaired=False)[0])
        self.assertTrue(decide("main", hit=17, repaired=True)[0])
        self.assertFalse(decide("main", hit=1, repaired=True)[0])
        self.assertFalse(decide("a-branch", hit=17, repaired=False)[0])

    def test_nothing_in_the_workflow_can_merge(self):
        files = [*(HERE / ".github/workflows").glob("*.yml"),
                 HERE / "responder/propose.sh"]
        self.assertGreater(len(files), 2)
        for file in files:
            self.assertNotIn("pr merge", file.read_text("utf-8"))


if __name__ == "__main__":
    unittest.main()
