"""Exercise the documented interface without a profile, account or network."""

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class ProjectTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.repo = Path(tmp.name).resolve() / "project with spaces"
        subprocess.run(["git", "init", "-q", str(self.repo)], check=True)
        self.target = self.repo / ".hermes/skills/engineering-skills"

    def run_install(self, action, *, success=True, cwd=None):
        result = subprocess.run(
            [
                sys.executable,
                "-I",
                "-B",
                str(ROOT / "scripts/install.py"),
                action,
                str(cwd or self.repo),
            ],
            capture_output=True,
            text=True,
            check=False,
            cwd=self.repo,
        )
        self.assertEqual(result.returncode == 0, success, result.stderr)
        if not success:
            self.assertNotIn("Traceback", result.stderr)
        return result

    def test_round_trip(self):
        self.run_install("check")
        self.assertFalse((self.repo / ".hermes").exists())
        self.run_install("install")
        self.run_install("install")
        self.assertEqual(len(list(self.target.glob("*/SKILL.md"))), 12)
        self.assertFalse((self.target / "ask-engineering").exists())
        self.assertTrue((self.target / "friction-log/SKILL.md").is_file())
        self.run_install("remove")
        self.run_install("remove")
        self.assertFalse(self.target.exists())

    def test_unrelated_and_colliding(self):
        for name in ("spike", "friction-log", "unrelated"):
            p = self.repo / ".agents/skills/other/SKILL.md"
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(f"---\nname: {name}\n---\n")
            self.run_install("install", success=False)
            self.assertTrue(p.is_file())
            self.assertFalse(self.target.exists())

    def test_previous_package_not_overwritten(self):
        f = self.target.parent / "previous-release/spike/SKILL.md"
        f.parent.mkdir(parents=True)
        f.write_text("original")
        self.run_install("install", success=False)
        self.assertEqual(f.read_text(), "original")

    def test_preserve_local_changes(self):
        self.run_install("install")
        f = self.target / "spike/SKILL.md"
        f.write_text("modified")
        self.run_install("remove", success=False)
        self.assertEqual(f.read_text(), "modified")

    @unittest.skipIf(os.name == "nt", "Symlink privileges vary on Windows")
    def test_link_refused(self):
        outside = self.repo.parent / "outside"
        outside.mkdir()
        (self.repo / ".hermes").symlink_to(outside, target_is_directory=True)
        self.run_install("install", success=False)
        self.assertEqual(list(outside.iterdir()), [])

    def test_reject_non_checkout(self):
        self.run_install("check", cwd=self.repo.parent, success=False)

    def test_stale_inspector_pin(self):
        package = self.repo.parent / "distribution"
        for name in ("scripts", "skills", "guidance"):
            shutil.copytree(ROOT / name, package / name)
        for name in ("manifest.json", "guidance.json"):
            shutil.copyfile(ROOT / name, package / name)
        with (package / "scripts/install.py").open("a") as file:
            file.write("# changed")
        result = subprocess.run(
            [sys.executable, "-I", "-B", str(package / "scripts/validate.py")],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Inspector pin mismatch", result.stderr)

    def test_catalogue(self):
        data = json.loads((ROOT / "manifest.json").read_text())
        self.assertEqual(sum(f.endswith("/SKILL.md") for f in data), 12)
        self.assertEqual(
            {p.parent.name for p in (ROOT / "guidance").glob("*/SKILL.md")},
            {"ask-engineering", "setup-engineering"},
        )
        for group in ("skills", "guidance"):
            for p in (ROOT / group).glob("*/SKILL.md"):
                text = p.read_text()
                self.assertIn(f"name: {p.parent.name}\n", text)
                self.assertIn("## Verification", text)
