# Contributing

Start with a concrete engineering task. Describe what the agent did, what a better result would look like and why an existing Skill does not cover it. Leave out credentials, private logs, personal paths and proprietary code.

## Keep the change focused

- Prefer improving one existing procedure. Include a situation where it should apply and one where it should not.
- Keep the Core Skills independent of profiles, local paths and named agent tools. Put integration details under `integrations/`.
- Use a short lowercase hyphenated directory matching `name` in `SKILL.md`. Include a description of at most 60 characters ending in a full stop, then When to use, Procedure, Pitfalls and Verification sections.
- Keep supporting files inside the Skill. Credit influences in [acknowledgements](docs/acknowledgements.md) and preserve notices. Update the catalogue, examples and changelog where relevant.

## Verify before submitting

Use a reviewed clone with Python 3.10+ and Git. The first two commands do not require Hermes.

```sh
python3 -I -B scripts/validate.py
python3 -B -m unittest discover -s tests -v
python -I -B integrations/hermes/check.py
```

The last command uses the Hermes interpreter. Say which checks you ran and which were unavailable. For behavioural changes, include the prompt, expected outcome and observed evidence, not just a passing inventory check.

After reviewing intentional content changes, run `python3 -I -B scripts/validate.py --refresh` to rebuild `manifest.json` and `guidance.json`. Review their diffs. If the core manifest or installer changed, update the corresponding SHA-256 pins in `scripts/inspect_skills.py` using the exact bytes of the reviewed files. Re-run all checks. Do not refresh an inventory to bypass unexplained drift.
