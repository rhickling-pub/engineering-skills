# Engineering Skills

**Practical software engineering skills for AI coding agents.**

Twelve small workflows for the work around writing code: deciding what to build, finding the cause of a failure, testing a change and checking what it might break. Use one at a time or combine them. A small fix should stay small.

[Get started](docs/getting-started.md) · [Worked examples](docs/workflows.md) · [Compatibility](docs/compatibility.md) · [Releases](https://github.com/rhickling-pub/engineering-skills/releases)

## Try a Skill in a minute

Open [blast-radius](skills/blast-radius/SKILL.md). Give the procedure to your coding agent with a project-specific request:

> Before I rename `expires_at` to `expiresAt`, find the consumers that would break. Include background jobs and older clients. Show the evidence and label anything you cannot check. Review only.

You should get a list of affected callers, a concrete failure case and a way to roll out the change safely. You do not need to install anything to read or try a procedure.

## Core Skills

| Skill | Question | Example request |
|---|---|---|
| [requirements-discovery](skills/requirements-discovery/SKILL.md) | What should happen? | Decide whether a second invitation cancels the first. |
| [engineering-design](skills/engineering-design/SKILL.md) | Where does this rule belong? | Compare enforcing expiry at the API boundary and in the domain model. |
| [spike](skills/spike/SKILL.md) | Does the approach work in practice? | Try the riskiest assumption in isolation and report what would rule it out. |
| [specification-planning](skills/specification-planning/SKILL.md) | How do we split the work? | Give each slice an observable result and a check. |
| [test-driven-development](skills/test-driven-development/SKILL.md) | What behaviour should the next change deliver? | Prove an expired invitation fails before making the test pass. |
| [systematic-debugging](skills/systematic-debugging/SKILL.md) | Why does a failure occur? | Reproduce the failure at the expiry boundary and isolate the cause. |
| [blast-radius](skills/blast-radius/SKILL.md) | Who else depends on this? | Trace older clients that read the invitation response. |
| [simplify-code](skills/simplify-code/SKILL.md) | Can this be easier to maintain? | Remove duplicate checks while preserving observed behaviour. |
| [benchmark-checklist](skills/benchmark-checklist/SKILL.md) | Is this genuinely faster? | Compare equivalent requests under the same load and report variation. |
| [requesting-code-review](skills/requesting-code-review/SKILL.md) | Does the diff meet the intent? | Review against the agreed rule. Report concrete failures and evidence. |
| [project-verification](skills/project-verification/SKILL.md) | Does the real journey work? | Check acceptance once, then prove a replay fails. |
| [friction-log](skills/friction-log/SKILL.md) | What got in the way of this task? | Report up to two recurring obstacles, with evidence and a way to verify each fix. |

## Setup and Guidance Skills

- [ask-engineering](guidance/ask-engineering/SKILL.md) — “Which workflow fits a test that fails only in CI? Explain where to start, without making changes.”
- [setup-engineering](guidance/setup-engineering/SKILL.md) — “Check this checkout for Engineering Skills. Tell me what is installed and what is active. Change nothing.”

Both are optional. They are separate from the twelve Core Skills and are not installed by the project installer.

## Installation and compatibility

The Core Skills are Markdown procedures. [Hermes Agent on Linux](integrations/hermes/README.md) is the first tested integration. It supports a reversible install in one Git checkout. Installing files does **not** grant trust. Other runtimes have not been tested.

From a reviewed copy of this repository, check a target without writing to it:

```sh
python3 -I -B scripts/validate.py
python3 -I -B scripts/install.py check /absolute/path/to/your-project
```

[Install, upgrade or remove](docs/getting-started.md) · [How we approach engineering](docs/philosophy.md) · [Contribute](CONTRIBUTING.md) · [Changelog](CHANGELOG.md)

## Credits and licence

Inspired by Matt Pocock, Lauren Tan (poteto), Nous Research, Leo and Kent C. Dodds. See [acknowledgements](docs/acknowledgements.md) for sources and influences. [MIT](LICENSE) · [Upstream notices](skills/notices/).
