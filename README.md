# Kaji Engineering · 1.1.0

A set of engineering Skills for Hermes Agent, enabled one Git checkout at a time. Start with the question you need answered. A reproducible bug rarely needs a design interview, and a design question rarely needs a benchmark.

**Reviewing the project?** Read the [worked examples](WORKFLOWS.md), then open a Skill below to see exactly what the agent is asked to do. No installation or GitHub credentials are needed to read the procedures.

## Setup and Guidance Skills

These two optional Skills live in the agent profile, so you can use them across projects.

- [ask-kaji](setup-and-guidance-1.1.0/ask-kaji/SKILL.md) teaches without starting work. Try: “Which Skill would help me find out why an invitation works twice? Give me a prompt, not a fix.”
- [setup-kaji](setup-and-guidance-1.1.0/setup-kaji/SKILL.md) checks, installs or removes the package for one checkout. Try: “Check this repository for Kaji Engineering. Make no changes.”

## Core Skills

These twelve engineering workflows are enabled per repository. You can use them without installing `setup-kaji` or `ask-kaji`.

| Skill | Question | Example request |
|---|---|---|
| [requirements-discovery](1.1.0/skills/requirements-discovery/SKILL.md) | What should happen? | Decide whether a second invitation cancels the first. |
| [engineering-design](1.1.0/skills/engineering-design/SKILL.md) | Where does this rule belong? | Compare enforcing expiry at the API boundary and in the domain model. |
| [spike](1.1.0/skills/spike/SKILL.md) | Does the approach work in practice? | Try the riskiest assumption in isolation and report what would rule it out. |
| [specification-planning](1.1.0/skills/specification-planning/SKILL.md) | How do we split the work? | Give each slice an observable result and a check. |
| [test-driven-development](1.1.0/skills/test-driven-development/SKILL.md) | What behaviour should the next change deliver? | Prove an expired invitation fails before making the test pass. |
| [systematic-debugging](1.1.0/skills/systematic-debugging/SKILL.md) | Why does a failure occur? | Reproduce the failure at the expiry boundary and isolate the cause. |
| [blast-radius](1.1.0/skills/blast-radius/SKILL.md) | Who else depends on this? | Trace older clients that read the invitation response. |
| [simplify-code](1.1.0/skills/simplify-code/SKILL.md) | Can this be easier to maintain? | Remove duplicate checks while preserving observed behaviour. |
| [benchmark-checklist](1.1.0/skills/benchmark-checklist/SKILL.md) | Is this genuinely faster? | Compare equivalent requests under the same load and report variation. |
| [requesting-code-review](1.1.0/skills/requesting-code-review/SKILL.md) | Does the diff meet the intent? | Review against the agreed rule. Report concrete failures and evidence. |
| [project-verification](1.1.0/skills/project-verification/SKILL.md) | Does the real journey work? | Check acceptance once, then prove a replay fails. |
| [friction-log](1.1.0/skills/friction-log/SKILL.md) | What got in the way of this task? | Report up to two recurring obstacles, with evidence and a way to verify each fix. |

### New in 1.1.0: friction log

After a substantial change, try: **“Use `friction-log` to review this task. What would slow the next developer down? Report only.”** The default output is a short section in the reply, not a file or an issue. No qualifying evidence means no extra section. See the [worked example and optional project instruction](WORKFLOWS.md#5-learn-from-a-workaround) and [upgrade notes](1.1.0/README.md#upgrading-from-100).

## Try the installer without granting trust

From the root of this repository, with Git and Python 3.10+ on Linux, use a disposable checkout:

```sh
repo=$(mktemp -d)
git init -q "$repo"
python3 1.1.0/pack.py check "$repo"
python3 1.1.0/pack.py install "$repo"
git -C "$repo" status --short
python3 1.1.0/pack.py remove "$repo"
git -C "$repo" status --short
```

Expect untracked `.hermes/` files after installation and a clean checkout after removal. The installer does not edit a profile or grant trust. For actual use see [activation and rollback](1.1.0/README.md). **Trust covers the checkout**, including other Skills in `.hermes/skills` and `.agents/skills` and future changes. Inspect both before granting it. Removal does not revoke trust.

## Compatibility and provenance

The [installer](1.1.0/pack.py) uses the Python standard library. The optional [inspector](setup-and-guidance-1.1.0/inspect_kaji.py) and integration tests target Hermes v1.1.1 on Linux, a local `kaji` profile and the Hermes Python environment. They are not a generic bootstrapper. The Setup and Guidance Skills assume this directory layout under `~/.local/share/yoru/kaji-engineering/`; adapt those paths before using a different location. Cloning this repository does not register profile Skills.

Run `python3 -B 1.1.0/test_friction.py` with Python and Git for offline packaging and reporting-contract checks. On a configured host with PyYAML and `TMPDIR` set, run `python -B 1.1.0/test_pack.py` and `python -B setup-and-guidance-1.1.0/check.py`. They use disposable checkouts and copies of local Skills. They test discovery and rollback, not model quality.

See the [source map and upstream credits](1.1.0/skills/SOURCES.md) for Matt Pocock, Lauren Tan (poteto), Nous Research, Leo (@leodev) and Kent C. Dodds. [Upstream licence notices](1.1.0/skills/notices/) are preserved.