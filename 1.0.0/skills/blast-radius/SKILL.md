---
name: blast-radius
description: Trace downstream breakage across shared contracts.
version: 1.0.0
author: Yoru (Hermes Agent)
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [engineering, kaji]
---
# Trace downstream breakage across shared contracts

## When to use
Use before changing a shared API, stored format, default, event, permission boundary or migration. Skip isolated internal changes.

## Procedure
1. State what changes for existing consumers. Identify the single assumption most likely to make the change unsafe if false.
2. Trace direct callers, background workers, persisted data, cached payloads and older clients as applicable. Use `search_files` for both identifiers and serialised names. Check dynamic registrations and external contracts; label blind spots.
3. Construct a counterexample. For a required field, try an old payload through the new reader and a new payload through the old reader where rollback matters. Use disposable data and actual code. Do not mutate a working checkout during review.
4. Rank concrete risks by impact and likelihood. For each name the affected path, evidence, mitigation and remaining uncertainty. Recommend a release order or compatibility bridge only where justified.

## Pitfalls
A clean repository search does not prove an external consumer does not exist. Passing tests for the changed module alone are insufficient.

## Verification
State the pivotal assumption as demonstrated for the tested cases, contradicted, or unverified. Cite the command or source location and the smallest remaining pre-release check.

Kaji Engineering v1.0.0 · see package SOURCES.md. Stay within the requested scope. No implicit permission to publish, commit, deploy, discard work or delegate.
