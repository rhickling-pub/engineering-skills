---
name: project-verification
description: Build a repeatable check of a real application journey.
version: 1.0.0
author: Yoru (Hermes Agent)
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [engineering, kaji]
---
# Build a repeatable check of a real application journey

## When to use
Use to establish or refresh a project verification procedure. For one routine test, use the existing project command directly.

## Procedure
1. Inspect project instructions, test scripts, CI and existing smoke checks with `read_file`. Identify a user journey, a visible success signal and a negative control. Prefer existing tooling.
2. Define prerequisites, isolated data, safe local endpoints, startup readiness, bounded waits and cleanup. Stop if credentials or production access would be required without approval.
3. Exercise the actual application interface. For a CLI check exit status and output; for an API inspect response and resulting state; for a UI inspect the rendered outcome and relevant errors. Keep evidence free of secrets.
4. Repeat from a known state. If asked to persist the check, put a small recipe or test in the repository, not global memory or the installed package. Include working directory, commands, expected evidence, failure markers and teardown.

## Pitfalls
Never infer success from startup alone. Do not enable repository trust, install a plugin or create a scheduled job as part of verification. Stop only processes you started.

## Verification
Confirm the check detects the negative control, passes the intended flow, runs twice without residue and leaves unrelated state unchanged. Mark untested platforms explicitly.

Kaji Engineering v1.0.0 · see package SOURCES.md. Stay within the requested scope. No implicit permission to publish, commit, deploy, discard work or delegate.
