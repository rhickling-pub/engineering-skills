"""Offline catalogue and package status. Run using Hermes Python -I -B."""

import argparse
import hashlib
import json
import os
import subprocess as sp
import sys
from pathlib import Path

base = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument(
    "repo",
    type=Path,
    nargs="?",
    help="Git checkout root. Omit for profile catalogue only.",
)
parser.add_argument(
    "--hermes-home",
    type=Path,
    default=os.environ.get("HERMES_HOME"),
    help="Target profile home (defaults to HERMES_HOME)",
)
args = parser.parse_args()
if not args.hermes_home or not args.hermes_home.is_absolute():
    parser.error(
        "Set HERMES_HOME or pass an absolute --hermes-home for the intended profile"
    )
if args.hermes_home.is_symlink() or not (args.hermes_home / "config.yaml").is_file():
    parser.error("Expected an existing profile directory with config.yaml")
profile = args.hermes_home.resolve()
repo = args.repo.resolve() if args.repo else None
if repo and (not repo.is_dir() or repo == Path.home() or not (repo / ".git").exists()):
    parser.error("Supply the checkout root")
for name, expected in {
    "manifest.json": "fe985ef7c6d99104080e8537546a4ee52a98a7f46cf992b38208a478eb734987",
    "scripts/install.py": "7863ea2f3a6932ffb6e33de4941d99f4b43bdaa31dc2272341d4b7624dbbcc08",
}.items():
    p = base / name
    if p.is_symlink() or hashlib.sha256(p.read_bytes()).hexdigest() != expected:
        raise SystemExit(
            "Package revision changed; review before running the installer"
        )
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
trusted = is_project_root_trusted(repo) if repo else None
state = "profile-only"
verified = []
if repo:
    check = sp.run(
        [
            sys.executable,
            "-I",
            "-B",
            str(base / "scripts/install.py"),
            "check",
            str(repo),
        ],
        check=False,
        text=True,
        capture_output=True,
    )
    if check.returncode:
        raise SystemExit("Preflight blocked: " + check.stderr[:360])
    state = (
        "absent"
        if not (repo / ".hermes/skills/engineering-skills").exists()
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
            and Path(p).resolve() == repo / ".hermes/skills/engineering-skills" / f
            and hashlib.sha256(Path(p).read_bytes()).hexdigest() == manifest[f]
        ):
            verified.append(name)
    if set(verified) == set(items):
        state = "active"
print(
    json.dumps(
        {
            "profile_home": str(profile),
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
