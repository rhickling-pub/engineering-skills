---
name: requirements-discovery
description: Resolve ambiguous feature requirements before building.
version: 1.0.0
author: Yoru (Hermes Agent)
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [engineering, kaji]
---
# Resolve ambiguous feature requirements before building

## When to use
Use for unclear outcomes, conflicting constraints or an explicit design interview. Skip a well-specified change.

## Procedure
1. Extract the actor, trigger, desired observable result, constraints and explicit exclusions. Separate user decisions from guesses.
2. Use `search_files` and `read_file` to resolve questions from existing flows, tests and domain terms. Distinguish current behaviour from desired behaviour.
3. Turn the highest-impact ambiguity into a concrete example and counterexample. Recommend a default and explain what changes if the alternative is chosen. Ask only for decisions that affect scope, compatibility, data or cost.
4. Record agreed examples, non-goals and unresolved blockers in the response. Stop interviewing once the next safe step is clear.

## Pitfalls
Do not interpret a planning conversation as permission to implement. Do not create tracker items or rewrite documentation as a side effect.

## Verification
Each requirement has an observable success condition. A pending decision is either explicitly blocking or covered by a stated reversible assumption.

Kaji Engineering v1.0.0 · see package SOURCES.md. Stay within the requested scope. No implicit permission to publish, commit, deploy, discard work or delegate.
