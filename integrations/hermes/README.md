# Hermes Agent integration

[Install the files first](../../docs/getting-started.md). Use a reviewed copy of the distribution, not scripts provided by the project being inspected. Run the examples from the distribution root.

## Choose a profile

No particular profile name is required. Use the **existing** profile that will work in the target checkout. `profile` is its CLI name; `profile_home` is the absolute directory containing that profile’s `config.yaml`. For the default profile on a standard installation:

```sh
profile=default
profile_home="$HOME/.hermes"
repo=/absolute/path/to/your-project
```

For a named profile, use its CLI name and matching home instead (typically `$HOME/.hermes/profiles/<name>`). Custom homes are supported. Check that they correspond before granting trust. Do not post your configuration or private paths in public reports.

## Inspect and activate

`python` below means the Python interpreter from the Hermes environment, with Hermes modules importable in isolated mode. The standalone installer does not need this interpreter. The inspector accepts `--hermes-home` or a pre-set `HERMES_HOME`; omitting the checkout lists the profile catalogue only.

```sh
python -I -B scripts/inspect_skills.py --hermes-home "$profile_home" "$repo"
```

- `absent`: no package in this checkout.
- `installed-untrusted`: files match but project trust is missing.
- `installed-not-effective`: trusted, but one or more definitions did not resolve. Check the selected profile, disabled Skills, working directory and file origins. Do not widen access as a workaround.
- `active`: all twelve project definitions resolve to matching files in a fresh CLI inspection. This does not prove an existing chat has refreshed.

**Trust includes all project Skills in this checkout, including future changes, not just this collection.** Review `.hermes/skills` and `.agents/skills`, confirm the intended profile and root, and back up its configuration privately. Only if you approve this scope:

```sh
hermes -p "$profile" skills trust "$repo"
python -I -B scripts/inspect_skills.py --hermes-home "$profile_home" "$repo"
```

Start a new session in the project. Ask it to load `blast-radius` and check its procedure and footer, not just the name. Where profiles already contain `spike`, `simplify-code`, `test-driven-development`, `systematic-debugging` or `requesting-code-review`, project versions can override those definitions within this checkout.

## Optional guidance

To try [ask-engineering](../../guidance/ask-engineering/SKILL.md) or [setup-engineering](../../guidance/setup-engineering/SKILL.md), give the agent the reviewed procedure directly. For persistent use, inspect the selected profile for conflicts, then copy only the desired directory from `guidance/` under that profile’s `skills/` using your normal approval process. Never overwrite existing Skills. Tell the agent the absolute path to your trusted distribution. No installer or inspector grants profile permissions.

## Revoke trust separately

If the grant was only for this package and you explicitly want to revoke access for **all** project Skills, run `hermes -p "$profile" skills untrust "$repo"`. Do not revoke pre-existing unrelated trust. [Removal](../../docs/getting-started.md#removal-and-rollback) does not do this for you.

## Integration test

Run `python -I -B integrations/hermes/check.py` from the distribution root. It uses a disposable home and checkout, with a synthetic default profile and a named profile. No existing profile, login or inference call is required for the test.
