# Kaji Engineering · 1.1.0

A reversible project package for Hermes Agent on the configured Linux host. Tested with Hermes v1.1.1. No change to the profile, global Skills, or trust list by the installer. It uses Python 3.10+ standard library and a Git checkout. It writes visible, uncommitted files in `.hermes/skills/kaji-engineering/`; do not include them in a commit unless intended. Review all branches you trust: trust is for the checkout, not just this package. Other profiles that trust the same checkout may also see these Skills.

## Use
From the extracted package directory, replace the example path with the absolute Git root on the configured Linux host:

```sh
repo=/absolute/path/to/repo
python3 pack.py check "$repo"
python3 pack.py install "$repo"
```

Check is read-only. Install is repeatable and refuses existing unrelated project Skills, links in the Skill roots and changed copies. Review `.hermes/skills` and `.agents/skills`, then only if you approve trust for the entire repository:

```sh
hermes -p kaji skills trust "$repo"
```

Start a fresh Kaji conversation in this checkout. Try: “Use blast-radius to assess the change to the shared format. Review only.” To verify origin, inspect `skill_view` for the Kaji Engineering v1.1.0 footer. `prompt-size` can attribute an override to the original profile path; check the loaded text, not just the path.

## Upgrading from 1.0.0

The installer accepts only a matching file inventory. It will not write over an old or modified package. Keep a copy of the [1.0.0 checkout](https://github.com/rhickling-pub/kaji-engineering/tree/4cd58ad148ea6d689396adce4bdd0b1da074c495) for rollback. Review the new package before installing, especially if the target is already trusted.

1. From the old checkout root, run `python3 1.0.0/pack.py check "$repo"`. Stop if there are local edits or conflicts. Preserve them for manual reconciliation.
2. When ready, run `python3 1.0.0/pack.py remove "$repo"` from that same checkout. This does not revoke trust.
3. From the new package directory follow **Use** above. If you use the optional Setup and Guidance Skills, update those and their inspector together. Do not point an old inspector at a new manifest.
4. In a fresh trusted session check that `friction-log` resolves from this checkout. To roll back, remove the unmodified 1.1.0 package using its own installer, then reinstall the previous version with its matching tools.

## Revert
If trust was granted just for this package, revoke it first with `hermes -p kaji skills untrust "$repo"`. Do not revoke unrelated prior trust. Run `python3 pack.py remove "$repo"`, then open a fresh session. Removal checks the full package inventory; edited copies are left alone. Empty ancestor directories may remain.

## Scope

The footer identifies the package version. Each Skill’s frontmatter tracks its own procedure: the original eleven remain at 1.0.0 because their behaviour is unchanged. `friction-log` joins the package at 1.1.0.

Five project overrides: test-driven-development, systematic-debugging, requesting-code-review, simplify-code, spike. The rest are additions. No automatic multi-agent work, issue publication or code execution on load. Procedures guide decisions; tool permissions remain separate. Project verification recipes are written only on request. Pinned sources and licence notices are in `skills/`.

- `engineering-design` — Compare designs for module and API boundaries.
- `requirements-discovery` — Resolve ambiguous feature requirements before building.
- `specification-planning` — Turn agreed features into testable delivery slices.
- `test-driven-development` — Test public behaviour one change at a time.
- `systematic-debugging` — Reproduce defects and isolate their root cause.
- `requesting-code-review` — Review a diff against intent, standards and risks.
- `simplify-code` — Simplify changed code without changing its behaviour.
- `spike` — Prototype a risky assumption before committing to design.
- `blast-radius` — Trace downstream breakage across shared contracts.
- `benchmark-checklist` — Validate performance claims with paired measurements.
- `project-verification` — Build a repeatable check of a real application journey.
- [friction-log](skills/friction-log/SKILL.md) — Report avoidable obstacles without creating tickets or changing files.

## Test
`python -B test_pack.py` uses the Hermes Python environment, PyYAML, Git, TMPDIR and an existing local Kaji profile. It copies the active Skill files into a temporary profile and tests discovery, loading and removal in a disposable checkout. No model call. Do not run against other people’s unreviewed Skill files. The manifest detects file changes, not a maliciously replaced package.