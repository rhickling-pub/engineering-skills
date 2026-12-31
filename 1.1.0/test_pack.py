import json
import os
import shutil
import subprocess as sp
import sys
import tempfile
from pathlib import Path

import yaml
from tools.skill_manager_tool import _validate_frontmatter

pack = Path(__file__).resolve().parent
old = {
    "test-driven-development",
    "systematic-debugging",
    "requesting-code-review",
    "simplify-code",
    "spike",
}
new = {
    "engineering-design",
    "requirements-discovery",
    "specification-planning",
    "blast-radius",
    "benchmark-checklist",
    "project-verification",
    "friction-log",
}
files = {p.parent.name: p for p in (pack / "skills").glob("*/SKILL.md")}
assert files.keys() == old | new, "Expected five overrides and seven additions"
for name, p in files.items():
    t = p.read_text()
    meta = yaml.safe_load(t.split("---")[1])
    assert (
        not _validate_frontmatter(t)
        and meta["name"] == name
        and len(meta["description"]) <= 60
        and meta["description"].endswith(".")
    )
    assert all(
        x in t
        for x in ["## When to use", "## Procedure", "## Pitfalls", "## Verification"]
    )
print("Validated", len(files), "Skill definitions", flush=True)
with tempfile.TemporaryDirectory(dir=os.environ["TMPDIR"]) as td:
    root = Path(td)
    h = root / ".hermes/profiles/kaji"
    repo = root / "example"
    repo.mkdir()
    sp.run(["git", "init", "-q"], cwd=repo, check=True)
    shutil.copytree(
        Path.home() / ".hermes/profiles/kaji/skills",
        h / "skills",
        ignore=shutil.ignore_patterns(".archive", ".usage*"),
    )
    (repo / "src").mkdir()
    config = h / "config.yaml"
    config.write_text("{}")

    def action(verb, ok=True):
        x = sp.run(
            [sys.executable, str(pack / "pack.py"), verb, str(repo)],
            check=False,
            capture_output=True,
            text=True,
        )
        assert (x.returncode == 0) == ok, (verb, x.stdout, x.stderr)

    def check(trust, active):
        config.write_text(
            json.dumps(
                {"skills": {"trusted_project_dirs": [str(repo)] if trust else []}}
            )
        )
        env = {
            "HERMES_PLATFORM": "cli",
            "HERMES_SESSION_PLATFORM": "cli",
            "HOME": td,
            "PATH": os.environ["PATH"],
            "TMPDIR": os.environ["TMPDIR"],
            "HERMES_HOME": str(h),
            "HERMES_DISABLE_LAZY_INSTALLS": "1",
            "TERMINAL_CWD": str(repo / "src"),
        }
        sp.run(
            [
                sys.executable,
                "-B",
                "-c",
                """import sys,json
from pathlib import Path
from hermes_cli.prompt_size import compute_prompt_breakdown
from tools.skills_tool import skill_view
active,root,names,added=sys.argv[1:]; names=set(names.split()); added=set(added.split());active=active=='True'
x=compute_prompt_breakdown('cli');rows=x['skills_breakdown'];m={i['name']:Path(i['path']) for i in rows};assert len(m)==len(rows)
assert (set(m)&names)==(names if active else names-added),set(m)
for n in names&set(m):
 data=json.loads(skill_view(n,preprocess=False));assert data['success'] and ('Kaji Engineering v1.1.0' in data['content'])==active,n
 if active: assert data['content'].strip()==(Path(root)/'.hermes/skills/kaji-engineering'/n/'SKILL.md').read_text().strip(),n
if active:
 for rel in ['references/qualification.md','templates/friction-report.md','templates/github-issue.md']:
  linked=json.loads(skill_view('friction-log',file_path=rel,preprocess=False))
  assert linked['success'] and linked['content'].strip()==(Path(root)/'.hermes/skills/kaji-engineering/friction-log'/rel).read_text().strip(),rel
print('other names', sorted(set(m)-names));print('overlay',active,'index count',len(m),'bytes',x['skills_index']['bytes'])""",
                str(active),
                str(repo),
                " ".join(files),
                " ".join(new),
            ],
            env=env,
            cwd=repo / "src",
            check=True,
        )

    action("check")
    assert not (repo / ".hermes").exists()
    action("install")
    action("install")
    check(False, False)
    check(True, True)
    target = repo / ".hermes/skills/kaji-engineering/spike/SKILL.md"
    before = target.read_bytes()
    target.write_text("local edit")
    action("remove", False)
    assert target.read_text() == "local edit"
    target.write_bytes(before)
    action("remove")
    check(True, False)
    conflict = repo / ".agents/skills/other/SKILL.md"
    conflict.parent.mkdir(parents=True)
    for name in ("spike", "friction-log"):
        conflict.write_text(f"---\nname: {name}\n---\n")
        action("install", False)
        assert conflict.exists()
    print(
        "PASS: dry run, repeat install, trust boundaries, lookup, edit protection, rollback, collision"
    )