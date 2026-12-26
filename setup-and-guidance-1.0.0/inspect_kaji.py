"""Offline catalogue and package status. Run using Hermes Python -I -B."""

import hashlib
import json
import os
import subprocess as sp
import sys
from pathlib import Path

base = Path(__file__).resolve().parent.parent / "1.0.0"
profile = Path.home() / ".hermes/profiles/kaji"
if not profile.is_dir() or profile.is_symlink():
    raise SystemExit("Expected local Kaji profile")
repo = Path(sys.argv[1]).resolve(strict=True) if len(sys.argv) > 1 else None
if len(sys.argv) > 2:
    raise SystemExit("Supply one project root or no argument")
if repo and (not repo.is_dir() or repo == Path.home() or not (repo / ".git").exists()):
    raise SystemExit("Supply the absolute checkout root")
for name, expected in [
    ("pack.py", "9cc84ac931daa4899776033146c41084d71c8bd7875c42adf3da6804d74fe1cc"),
    (
        "manifest.json",
        "f7e4d6757186f18fc63327fd8f21e37b2572c784ce090a581ab3695bba6cef83",
    ),
]:
    p = base / name
    if p.is_symlink() or hashlib.sha256(p.read_bytes()).hexdigest() != expected:
        raise SystemExit("Package revision changed; review first")
os.environ.update(
    HERMES_HOME=str(profile),
    TERMINAL_CWD=str(repo or Path.home()),
    HERMES_PLATFORM="cli",
    HERMES_SESSION_PLATFORM="cli",
    HERMES_DISABLE_LAZY_INSTALLS="1",
)
os.chdir(Path.home())
from agent.skill_utils import find_project_root, is_project_root_trusted
from hermes_cli.prompt_size import compute_prompt_breakdown
from hermes_constants import get_hermes_home
from tools.skills_tool import locate_skill, skill_search_dirs

if get_hermes_home().resolve() != profile:
    raise SystemExit("Wrong profile")
if repo and find_project_root() != repo:
    raise SystemExit("Cannot resolve selected workspace")
trusted = bool(repo and is_project_root_trusted(repo))
state = "profile-only"
verified = []
if repo:
    check = sp.run(
        [sys.executable, "-I", "-B", str(base / "pack.py"), "check", str(repo)],
        check=False,
        text=True,
        capture_output=True,
    )
    if check.returncode:
        raise SystemExit("Preflight blocked: " + check.stderr[:360])
    state = (
        "absent"
        if not (repo / ".hermes/skills/kaji-engineering").exists()
        else ("installed-untrusted" if not trusted else "installed-not-effective")
    )
manifest = json.loads((base / "manifest.json").read_text())
items = {Path(f).parent.name: f for f in manifest if f.endswith("/SKILL.md")}
rows = compute_prompt_breakdown("cli")["skills_breakdown"]
names = sorted(r["name"] for r in rows)
roots, _ = skill_search_dirs()
if state == "installed-not-effective":
    for name, f in items.items():
        err, _, p = locate_skill(name, None, roots)
        if (
            not err
            and names.count(name) == 1
            and Path(p).resolve() == repo / ".hermes/skills/kaji-engineering" / f
            and hashlib.sha256(Path(p).read_bytes()).hexdigest() == manifest[f]
        ):
            verified.append(name)
    if set(verified) == set(items):
        state = "active"
print(
    json.dumps(
        {
            "profile": "kaji",
            "surface": "fresh CLI",
            "root": str(repo) if repo else None,
            "trusted": trusted,
            "state": state,
            "catalogue": names,
            "matching_project_bodies": sorted(verified),
            "package_skills": sorted(items),
        }
    )
)
