import csv
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest
from urllib.parse import unquote


SCRIPT = Path(__file__).resolve().parents[1] / "team-prompts" / "scripts" / "starter.py"


class StarterTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.dest = self.root / "New workspace"

    def start(self, *extra):
        return subprocess.run(
            [sys.executable, str(SCRIPT), str(self.dest), "--name", "Updates",
             "--goal", "Summarize the week.", *extra],
            capture_output=True, text=True,
        )

    def check_links(self):
        for page in self.dest.rglob("*.md"):
            if page.name == "Prompt.md":
                continue
            for link in re.findall(r"\]\(([^)]+)\)", page.read_text(encoding="utf-8")):
                target = page.parent / unquote(link)
                self.assertTrue(target.exists(), f"Broken link in {page} to {target}")

    def test_without_prompt(self):
        result = self.start()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue((self.dest / "Inputs").is_dir())
        self.assertEqual(list((self.dest / "Versions").iterdir()), [])
        self.assertTrue((self.dest / "Team guide.md").is_file())
        self.check_links()
        start = (self.dest / "Start here.md").read_text(encoding="utf-8")
        for phrase in ("Updates", "Summarize the week.", "no current version"):
            self.assertIn(phrase, start)
        with (self.dest / "Open questions.csv").open(encoding="utf-8", newline="") as file:
            self.assertEqual(list(csv.reader(file)), [["Question", "Source", "Status", "Answer"]])

    def test_with_prompt(self):
        prompt = self.root / "source prompt.md"
        original = b"\xef\xbb\xbfWrite a summary.\r\nKeep this spacing.  "
        prompt.write_bytes(original)
        result = self.start("--prompt", str(prompt))
        self.assertEqual(result.returncode, 0, result.stderr)
        version = self.dest / "Versions" / "v1"
        self.assertEqual((version / "Prompt.md").read_bytes(), original)
        self.assertTrue((version / "Feedback.md").is_file())
        self.assertTrue((version / "Runs").is_dir())
        self.check_links()
        start = (self.dest / "Start here.md").read_text(encoding="utf-8")
        self.assertIn("[v1](Versions/v1/Prompt.md)", start)

    def test_existing_workspace_is_untouched(self):
        self.dest.mkdir()
        existing = self.dest / "Start here.md"
        existing.write_bytes(b"Keep me")
        self.assertNotEqual(self.start().returncode, 0)
        self.assertEqual(list(self.dest.iterdir()), [existing])
        self.assertEqual(existing.read_bytes(), b"Keep me")

    def test_missing_prompt_leaves_no_workspace(self):
        result = self.start("--prompt", str(self.root / "missing.md"))
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse(self.dest.exists())


if __name__ == "__main__":
    unittest.main()
