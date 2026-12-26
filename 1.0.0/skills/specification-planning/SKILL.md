---
name: specification-planning
description: Turn agreed features into testable delivery slices.
version: 1.0.0
author: Yoru (Hermes Agent)
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [engineering, kaji]
---
# Turn agreed features into testable delivery slices

## When to use
Use for a requested spec or a multi-step feature with dependencies. Skip single fixes.

## Procedure
1. Read relevant project rules and identify the agreed outcome, exclusions, user examples, compatibility constraints and remaining decisions.
2. Assign each acceptance criterion a short ID. Specify input, observable result and how to check it, including one failure path. Separate proposed behaviour from confirmed decisions.
3. Start with the smallest usable path through affected layers. Add further independently verifiable slices; give each a scope, dependencies by ID, criterion IDs and check. Include migration and recovery steps for persisted state.
4. Present the draft locally in the reply. Ask before posting tickets or PRs. If implementation is authorised, complete and check one slice before dependent work.

## Pitfalls
Avoid separate database, service and UI tickets if none can demonstrate an outcome alone. Do not invent estimates, tracker IDs or dependencies.

## Verification
Map every criterion to a slice and test. Check that blockers exist, dependencies have no cycles, and the first slice is executable.

Kaji Engineering v1.0.0 · see package SOURCES.md. Stay within the requested scope. No implicit permission to publish, commit, deploy, discard work or delegate.
