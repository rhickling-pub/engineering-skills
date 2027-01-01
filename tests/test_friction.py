"""Offline distribution checks. For behavioural checks see the worked cases in docs/workflows.md."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

PACK = Path(__file__).resolve().parents[1]
SKILL = PACK / "skills/friction-log"


class FrictionLog(unittest.TestCase):
    def test_qualification_and_duplicates(self):
        rules = (SKILL / "SKILL.md").read_text().lower()
        cases = (SKILL / "references/qualification.md").read_text().lower()
        for term in (
            "zero",
            "at most two",
            "duplicate",
            "not measured",
            "explicit approval",
        ):
            self.assertIn(term, rules)
        for decision in ("report", "skip", "merge", "regression"):
            self.assertIn(f"**{decision}**", cases)

    def test_report_fields_and_links(self):
        rules = (SKILL / "SKILL.md").read_text()
        for rel in ("templates/friction-report.md", "templates/github-issue.md"):
            self.assertIn(rel, rules)
            template = (SKILL / rel).read_text()
            for field in (
                "Evidence",
                "Reproduction",
                "Impact",
                "Workaround",
                "Verification",
                "Duplicate",
            ):
                self.assertIn(field, template)
        self.assertIn("Draft only", (SKILL / "templates/github-issue.md").read_text())

    def test_installs_only_declared_assets_and_rejects_drift(self):
        expected = {
            "SKILL.md",
            "templates/friction-report.md",
            "templates/github-issue.md",
            "references/qualification.md",
        }
        manifest = json.loads((PACK / "manifest.json").read_text())
        self.assertEqual(
            {
                k.removeprefix("friction-log/")
                for k, v in manifest.items()
                if k.startswith("friction-log/") and v
            },
            expected,
        )
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            subprocess.run(["git", "init", "-q", tmp], check=True)
            cmd = [sys.executable, "-B", str(PACK / "scripts/install.py")]
            subprocess.run([*cmd, "install", tmp], check=True, capture_output=True)
            folder = root / ".hermes/skills/engineering-skills/friction-log"
            for path in expected:
                self.assertEqual(
                    (folder / path).read_bytes(), (SKILL / path).read_bytes()
                )
            changed = folder / "references/qualification.md"
            changed.write_text("local notes")
            for action in ("check", "install", "remove"):
                result = subprocess.run(
                    [*cmd, action, tmp], check=False, capture_output=True, text=True
                )
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("preserve local edits", result.stderr)
                self.assertEqual(changed.read_text(), "local notes")


if __name__ == "__main__":
    unittest.main()
