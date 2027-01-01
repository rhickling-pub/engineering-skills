"""Integration test in a disposable home. No credentials or live profiles required."""

import json
import os
import shutil
import subprocess as sp
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PY = [sys.executable, "-I", "-B"]
install = [*PY, str(ROOT / "scripts/install.py")]
inspect = [*PY, str(ROOT / "scripts/inspect_skills.py")]
expected = {p.parent.name for p in (ROOT / "skills").glob("*/SKILL.md")}
assert len(expected) == 12

with tempfile.TemporaryDirectory() as tmp:
    home = Path(tmp).resolve()
    repo = home / "fresh checkout"
    sp.run(["git", "init", "-q", str(repo)], check=True)
    profile = home / ".hermes/profiles/example"
    default = home / ".hermes"
    env = {
        "HOME": str(home),
        "PATH": os.environ["PATH"],
        "TMPDIR": tmp,
        "HERMES_HOME": str(default),
        "HERMES_PLATFORM": "cli",
        "HERMES_SESSION_PLATFORM": "cli",
        "HERMES_DISABLE_LAZY_INSTALLS": "1",
        "TERMINAL_CWD": str(repo),
    }
    for h in (profile, default):
        (h / "skills/spike").mkdir(parents=True)
        (h / "skills/spike/SKILL.md").write_text(
            "---\nname: spike\ndescription: Baseline experiment.\n---\nOriginal procedure.\n"
        )
        (h / "config.yaml").write_text("{}")
    for n in ("setup-engineering", "ask-engineering"):
        shutil.copytree(ROOT / "guidance" / n, profile / "skills" / n)

    def check(state, selected=True):
        args = ["--hermes-home", str(profile)] if selected else []
        r = sp.run(
            [*inspect, *args, str(repo)],
            cwd=home,
            env=env,
            text=True,
            capture_output=True,
            check=False,
        )
        assert not r.returncode, (r.stderr, r.stdout)
        data = json.loads(r.stdout)
        assert data["state"] == state, data
        assert data["profile_home"] == str(profile if selected else default)
        assert set(data["matching_project_bodies"]) == (
            expected if state == "active" else set()
        )
        assert ("friction-log" in data["catalogue"]) == (state == "active")
        if selected:
            assert {"setup-engineering", "ask-engineering"} <= set(data["catalogue"])
        print(
            "named" if selected else "default",
            state,
            len(data["matching_project_bodies"]),
            flush=True,
        )

    check("absent")
    assert not (repo / ".hermes").exists()
    sp.run([*install, "install", str(repo)], env=env, check=True)
    check("installed-untrusted")
    (profile / "config.yaml").write_text(
        json.dumps({"skills": {"trusted_project_dirs": [str(repo)]}})
    )
    check("active")
    check("installed-untrusted", False)
    probe = """import json,sys
from pathlib import Path
from tools.skills_tool import skill_view
from tools.skill_manager_tool import _validate_frontmatter
root=Path(sys.argv[1]); active=sys.argv[2]=="active"
for p in [*root.glob('skills/*/SKILL.md'),*root.glob('guidance/*/SKILL.md')]:
    assert not _validate_frontmatter(p.read_text()),p
    if active:
        d=json.loads(skill_view(p.parent.name,preprocess=False));assert d['success'] and d['content'].strip()==p.read_text().strip(),p
if active:
    for f in ('references/qualification.md','templates/friction-report.md','templates/github-issue.md'):
        d=json.loads(skill_view('friction-log',file_path=f,preprocess=False));assert d['success'] and d['content'].strip()==(root/'skills/friction-log'/f).read_text().strip(),f
else:
    assert 'Original procedure.' in json.loads(skill_view('spike',preprocess=False))['content']
"""
    for state in ("active", "removed"):
        if state == "removed":
            sp.run([*install, "remove", str(repo)], env=env, check=True)
            check("absent")
        sp.run(
            [*PY, "-c", probe, str(ROOT), state],
            env={**env, "HERMES_HOME": str(profile)},
            cwd=repo,
            check=True,
        )
    print("PASS: profile isolation, trust, exact lookup, linked files, rollback")
