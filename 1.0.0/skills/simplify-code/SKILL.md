---
name: simplify-code
description: Simplify changed code without changing its behaviour.
version: 1.0.0
author: Yoru (Hermes Agent)
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [engineering, kaji]
---
# Simplify changed code without changing its behaviour

## When to use
Use for focused cleanup and refactoring, not as an automatic final pass. For review only, return suggestions without edits.

## Procedure
1. Bound the diff and establish relevant behaviour checks. Inspect callers and history before treating a defensive branch as redundant.
2. Review inline first: identify duplicated decisions, needless branching, leaky wrappers and work repeated on hot paths. Prefer a deletion or local clarification to a new shared dependency.
3. For each candidate state the behaviour that must remain unchanged. Skip speculative gains. Flag contract or concurrency changes separately. Use parallel reviewers only on broad independent scopes when authorised.
4. Apply only in-scope, authorised changes in small batches. Rerun focused checks after each batch and inspect the final diff.

## Pitfalls
Similar syntax can represent different domain rules. Never remove comments explaining an invariant merely to reduce lines. Stop when clarity no longer improves.

## Verification
Compare externally visible results, errors and side effects before and after. Identify any changes not covered by tests. Do not claim speed gains without measurements.

Kaji Engineering v1.0.0 · see package SOURCES.md. Stay within the requested scope. No implicit permission to publish, commit, deploy, discard work or delegate.
