---
name: spike
description: Prototype a risky assumption before committing to design.
version: 1.0.0
author: Yoru (Hermes Agent)
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [engineering, kaji]
---
# Prototype a risky assumption before committing to design

## When to use
Use for feasibility questions, throwaway prototypes or a choice between uncertain designs. Skip settled implementation work.

## Procedure
1. Define the decision, a success threshold, a disconfirming observation and a time or resource budget.
2. Use a disposable workspace and synthetic data. For state or logic, exercise transitions and invalid sequences. For UI, demonstrate the critical interaction and one failure state. For integration, exercise the boundary in a safe local environment.
3. Use the same fixtures and constraints for alternatives. Record actual results, surprises and limits. Stop when the decision can be made or the budget expires.
4. Summarise the recommendation, evidence, unknowns and next production step. Keep prototypes clearly separate from production changes.

## Pitfalls
Do not install global dependencies, expose services or promote experimental code without authority. A mock cannot prove compatibility with a real provider.

## Verification
Give a repeatable check and a supported, disproved or inconclusive verdict. Clean up only disposable resources created by the experiment, preserving requested artefacts.

Kaji Engineering v1.0.0 · see package SOURCES.md. Stay within the requested scope. No implicit permission to publish, commit, deploy, discard work or delegate.
