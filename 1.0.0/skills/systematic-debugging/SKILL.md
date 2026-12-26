---
name: systematic-debugging
description: Reproduce defects and isolate their root cause.
version: 1.0.0
author: Yoru (Hermes Agent)
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [engineering, kaji]
---
# Reproduce defects and isolate their root cause

## When to use
Use for incorrect behaviour, crashes, intermittent failures and slowdowns. Skip general explanation requests.

## Procedure
1. Identify expected versus observed behaviour, input and environment. Capture the smallest safe reproduction. Redact sensitive values. For intermittent issues record failures per attempt within a bounded budget.
2. Trace the first point where correct input becomes wrong output. Compare a working case with the failing one. For latency, separate waiting from computation and measure before changing code.
3. Pick competing explanations and the cheapest observation that distinguishes them. Change one variable at a time. If evidence repeatedly contradicts the theory, revisit the original assumption instead of adding another workaround.
4. If authorised, correct the cause at its owner and remove temporary diagnostics you added. Otherwise report the finding and smallest safe fix.

## Pitfalls
Never replay sensitive or destructive production operations. If reproduction is impossible, label the cause provisional and name the missing signal.

## Verification
Repeat the original check, a neighbouring case and a regression check where practical. Report observations separately from inference. A disappearing symptom alone does not prove the cause.

Kaji Engineering v1.0.0 · see package SOURCES.md. Stay within the requested scope. No implicit permission to publish, commit, deploy, discard work or delegate.
