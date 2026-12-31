"""Offline acceptance test; never trust or install in a live project."""

import json
import os
import shutil
import subprocess as sp
import sys
import tempfile
from pathlib import Path

base = Path(__file__).resolve().parent
helper = base / "inspect_kaji.py"
assert helper.is_file(), "Missing inspector"
with tempfile.TemporaryDirectory(dir=os.environ["TMPDIR"]) as tmp:
    r = Path(tmp)
    repo = r / "repo with spaces"
    repo.mkdir()
    sp.run(["git", "init", "-q"], cwd=repo, check=True)
    h = r / ".hermes/profiles/kaji"
    h.mkdir(parents=True)
    shutil.copytree(
        Path.home() / ".hermes/profiles/kaji/skills",
        h / "skills",
        ignore=shutil.ignore_patterns(".archive", ".usage*"),
    )
    env = {
        "HOME": tmp,
        "HERMES_HOME": str(h),
        "PATH": os.environ["PATH"],
        "TMPDIR": tmp,
        "HERMES_PLATFORM": "cli",
        "HERMES_SESSION_PLATFORM": "cli",
        "HERMES_DISABLE_LAZY_INSTALLS": "1",
    }
    for name in ("setup-kaji", "ask-kaji"):
        d = h / "skills/software-development" / name
        d.mkdir(exist_ok=True)
        shutil.copyfile(base / name / "SKILL.md", d / "SKILL.md")

    def check(expected):
        result = sp.run(
            [sys.executable, "-I", "-B", str(helper), str(repo)],
            cwd=r,
            env=env,
            capture_output=True,
            text=True,
            check=True,
        )
        x = json.loads(result.stdout)
        print(
            x["state"],
            len(x["catalogue"]),
            len(x["matching_project_bodies"]),
            flush=True,
        )
        assert x["state"] == expected
        assert {"setup-kaji", "ask-kaji"} <= set(x["catalogue"])
        assert ("blast-radius" in x["catalogue"]) == (expected == "active")
        assert ("friction-log" in x["catalogue"]) == (expected == "active")
        assert len(x["matching_project_bodies"]) == (12 if expected == "active" else 0)

    check("absent")
    assert not (repo / ".hermes").exists()
    pack = base.parent / "1.1.0/pack.py"
    for state in ("installed-untrusted", "active", "absent"):
        if state == "active":
            (h / "config.yaml").write_text(
                json.dumps({"skills": {"trusted_project_dirs": [str(repo)]}})
            )
        else:
            sp.run(
                [
                    sys.executable,
                    "-I",
                    str(pack),
                    "remove" if state == "absent" else "install",
                    str(repo),
                ],
                check=True,
            )
        check(state)
    print("PASS")