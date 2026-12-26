---
name: engineering-design
description: Compare designs for module and API boundaries.
version: 1.0.0
author: Yoru (Hermes Agent)
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [engineering, kaji]
---
# Compare designs for module and API boundaries

## When to use
Use for a consequential interface, dependency or ownership decision. Skip routine edits and diagram-only requests.

## Procedure
1. Read the closest consumers and tests with `read_file`. Trace a normal and a failing request. Locate the owner of each mutable fact and the invariant it protects.
2. Sketch the smallest viable change and one materially different alternative. Show a caller example for each, including failure handling. Consider removing a layer before adding one.
3. Compare what callers must know, invalid states they can create, migration burden and how each could be tested. Prefer hiding volatile decisions behind a stable interface over moving complexity into configuration.
4. Recommend one shape, name the trade-off and the observation that would reverse it. For a public change specify compatibility, caller migration order and rollback. Stop at design for advice requests.

## Pitfalls
A short wrapper is not necessarily a simpler contract. Avoid inventing a generic framework for one caller.

## Verification
Walk both example paths through the chosen interface. Identify where the invariant is enforced, where failures surface and which existing callers would need edits.

Kaji Engineering v1.0.0 · see package SOURCES.md. Stay within the requested scope. No implicit permission to publish, commit, deploy, discard work or delegate.
