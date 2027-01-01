"""Install or withdraw the Engineering Skills package for one Hermes checkout. No trust or profile writes."""

import argparse
import hashlib
import json
import os
import re
import shutil
import tempfile
from pathlib import Path

base = Path(__file__).resolve().parents[1]
cli = argparse.ArgumentParser(description=__doc__)
cli.add_argument("action", choices=["check", "install", "remove"])
cli.add_argument("repo", type=Path)
a = cli.parse_args()
root = a.repo.resolve()


def require(ok, why):
    if not ok:
        raise SystemExit(why)


require(
    root != Path.home().resolve()
    and ((root / ".git").is_dir() or (root / ".git").is_file()),
    "Use a Git checkout root, not your home directory.",
)
parent = root / ".hermes/skills"
target = parent / "engineering-skills"
for p in (root / ".hermes", root / ".agents", parent, root / ".agents/skills", target):
    require(not p.is_symlink() and (not p.exists() or p.is_dir()), f"Unsafe path: {p}")


def inventory(p):
    out = {}
    for f in p.rglob("*"):
        require(
            not f.is_symlink() and (f.is_file() or f.is_dir()), f"Unexpected entry: {f}"
        )
        out[f.relative_to(p).as_posix()] = (
            hashlib.sha256(f.read_bytes()).hexdigest() if f.is_file() else None
        )
    return out


manifest = json.loads((base / "manifest.json").read_text())
source = base / "skills"
require(
    not source.is_symlink() and inventory(source) == manifest,
    "Package files changed; review before proceeding.",
)
if target.exists():
    require(
        inventory(target) == manifest,
        "Existing overlay differs; preserve local edits and reconcile manually.",
    )
    if a.action == "remove":
        shutil.rmtree(target)
        require(not target.exists(), "Removal failed")
        print("Removed overlay. Trust unchanged.")
        raise SystemExit
elif a.action == "remove":
    print("Not installed.")
    raise SystemExit
names = {Path(f).parent.name for f in manifest if f.endswith("/SKILL.md")}
others = []
for directory in (parent, root / ".agents/skills"):
    for f in directory.rglob("*"):
        if f.is_relative_to(target):
            continue
        require(not f.is_symlink(), f"Review linked project content first: {f}")
        if f.name.lower() != "skill.md":
            continue
        others.append(str(f.relative_to(root)))
        body = f.read_text(encoding="utf8", errors="replace")
        match = re.search(r"(?m)^name:\s*([^\n]+)", body)
        title = (
            match.group(1).split("#")[0].strip().strip(chr(34) + chr(39))
            if match
            else f.parent.name
        )
        require(not {title, f.parent.name} & names, f"Project skill conflict: {f}")
require(
    not others,
    "Other project Skills detected. Review these before mixing packages: "
    + str(others),
)
if target.exists():
    print("Installed and verified:", target)
    raise SystemExit
if a.action == "check":
    print("Ready to install:", target)
    raise SystemExit
parent.mkdir(parents=True, exist_ok=True)
with tempfile.TemporaryDirectory(dir=parent, prefix=".engineering-stage-") as tmp:
    stage = Path(tmp) / "payload"
    shutil.copytree(source, stage)
    require(inventory(stage) == manifest, "Staging failed")
    require(
        not target.exists() and not target.is_symlink(),
        "Target appeared during staging",
    )
    os.rename(stage, target)
require(inventory(target) == manifest, "Verification failed")
print(
    "Installed:",
    target,
    "\nNo trust or profile changes. Review both project skill directories before trusting.",
)
