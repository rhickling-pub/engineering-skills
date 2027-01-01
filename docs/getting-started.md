# Getting started

[Skill catalogue](../README.md) · [Worked examples](workflows.md) · [Supported environments](compatibility.md)

## Choose how to use the collection

**One procedure.** Open its `SKILL.md`, review the instructions and give them to your assistant alongside the task and your boundaries. Include any linked reference the task needs. This does not require GitHub access, a named agent or a persistent installation once you have the files.

**One project.** The installer copies all twelve Core Skills and the notices into `.hermes/skills/engineering-skills/` in a separate Git checkout. It does not install the two guidance Skills or edit a profile. Use Python 3.10+ and Git on Linux. Download a [release](https://github.com/rhickling-pub/engineering-skills/releases) or clone a tag:

```sh
git clone --branch v1.2.0 --depth 1 https://github.com/rhickling-pub/engineering-skills.git
cd engineering-skills
python3 -I -B scripts/validate.py
```

Review the source before running it. An inventory catches accidental drift, not a malicious replacement of the release itself.

## Try it in a disposable checkout

From the distribution root:

```sh
repo=$(mktemp -d)
git init -q "$repo"
python3 -I -B scripts/install.py check "$repo"
python3 -I -B scripts/install.py install "$repo"
git -C "$repo" status --short
python3 -I -B scripts/install.py remove "$repo"
git -C "$repo" status --short
```

Expect an untracked `.hermes/` after installation and clean Git status after removal. No trust is needed for this trial. Empty parent directories can remain.

## Use a real checkout

Set `repo` to its absolute Git root. Check existing work and **both** `.hermes/skills` and `.agents/skills`. An already-trusted checkout can expose new Skills to every profile that trusts it. Review the package before installation.

```sh
repo=/absolute/path/to/your-project
git -C "$repo" status --short
python3 -I -B scripts/install.py check "$repo"
python3 -I -B scripts/install.py install "$repo"
```

A matching installation is left alone. If unrelated project Skills, modified files or symlinks block installation, stop and review them; do not delete them to pass the check. Files remain visible to Git. Decide separately whether to share them. See [Hermes activation and verification](../integrations/hermes/README.md).

## Upgrade from 1.0 or 1.1

The project was previously called `kaji-engineering`. Its older installer uses `.hermes/skills/kaji-engineering/`. Do not rename this folder by hand or stack the new package on top. The new installer deliberately refuses conflicting project Skills.

1. Save your existing work and identify which package supplied the old installation. Keep a reviewed copy of that distribution for rollback. Previous snapshots: [1.0.0](https://github.com/rhickling-pub/engineering-skills/tree/4cd58ad148ea6d689396adce4bdd0b1da074c495) and [1.1.0](https://github.com/rhickling-pub/engineering-skills/tree/980a19345e002bb793f9acb615928c5a90d5b639).
2. From the matching **old** distribution root, run `python3 -I -B 1.1.0/pack.py check "$repo"`, substituting `1.0.0` for an older installation. Stop on any mismatch; reconcile edits manually. If the package is unchanged and removal is authorised, repeat with `remove` in place of `check`.
3. From the **new** distribution root, follow the real checkout steps. Review existing trust before loading the new files. If using optional guidance, update it separately; previous inspectors and shortcuts may point to old installers.
4. For an existing clone of this project, `git remote set-url origin https://github.com/rhickling-pub/engineering-skills.git` updates its origin. Run this only inside the distribution clone, never in your target project.

## Removal and rollback

From the matching distribution run `python3 -I -B scripts/install.py remove "$repo"`. It refuses changed inventories and removes only this package. To roll back, reinstall from your previous reviewed distribution. Check Git status and open a fresh agent session. Removing files and revoking trust are separate decisions.
