"""Check the distribution without loading an agent or installing Skills."""

import argparse
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def verify(ok, message):
    if not ok:
        raise SystemExit(message)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--refresh",
        action="store_true",
        help="maintainers: rewrite inventories after reviewing changes",
    )
    args = parser.parse_args()
    groups = {"skills": 12, "guidance": 2}
    names = set()
    for group, count in groups.items():
        directory = ROOT / group
        verify(not directory.is_symlink(), f"Linked root: {directory}")
        for p in directory.rglob("*"):
            verify(
                not p.is_symlink() and (p.is_file() or p.is_dir()),
                f"Unexpected path: {p}",
            )
        files = list(directory.glob("*/SKILL.md"))
        verify(len(files) == count, f"Expected {count} definitions in {group}")
        for path in files:
            text = path.read_text(encoding="utf-8")
            head, sep, body = text.removeprefix("---\n").partition("\n---\n")
            name = path.parent.name
            verify(
                text.startswith("---\n")
                and sep
                and name not in names
                and f"name: {name}" in head.splitlines(),
                f"Check metadata: {path}",
            )
            names.add(name)
            verify(
                re.search(r"(?m)^description: .{1,59}\.$", head),
                f"Check description: {path}",
            )
            for section in ("When to use", "Procedure", "Pitfalls", "Verification"):
                verify(f"## {section}" in body, f"Missing {section}: {path}")
    for group, filename in [("skills", "manifest.json"), ("guidance", "guidance.json")]:
        src = ROOT / group
        inventory = {
            p.relative_to(src).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            if p.is_file()
            else None
            for p in src.rglob("*")
        }
        out = ROOT / filename
        if args.refresh:
            out.write_text(
                json.dumps(inventory, sort_keys=True, indent=2) + "\n", encoding="utf-8"
            )
        verify(
            json.loads(out.read_text(encoding="utf-8")) == inventory,
            f"Inventory mismatch: {filename}",
        )
    if not args.refresh:
        inspector = (ROOT / "scripts/inspect_skills.py").read_text(encoding="utf-8")
        for name in ("scripts/install.py", "manifest.json"):
            digest = hashlib.sha256((ROOT / name).read_bytes()).hexdigest()
            verify(
                f'"{name}": "{digest}"' in inspector, f"Inspector pin mismatch: {name}"
            )
    else:
        print("Inventories refreshed; check inspector pins before validating.")
        return
    print("Verified 12 Core Skills and 2 Setup and Guidance Skills")


if __name__ == "__main__":
    main()
