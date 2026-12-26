---
name: benchmark-checklist
description: Validate performance claims with paired measurements.
version: 1.0.0
author: Yoru (Hermes Agent)
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [engineering, kaji]
---
# Validate performance claims with paired measurements

## When to use
Use for speed, cost or resource comparisons. Do not run paid, remote or disruptive load without approval.

## Procedure
1. Define the user-visible metric, unit, workload, target and guardrails before measuring. Verify equal outputs, workload size and successful operations on both versions.
2. Pin versions, build mode, machine, concurrency, fixtures and cache policy. Separate cold and warm runs. Profile separately to locate the limiting resource. Avoid timing instrumentation overhead as application work.
3. Interleave baseline and candidate runs, reversing order across pairs. Record raw times, errors, retries, skipped work and resource use. Keep failures visible. Stop at the agreed budget.
4. Report sample count, median and spread, units and absolute delta. For lower-is-better metrics calculate percentage reduction as 100 times (baseline minus candidate) divided by baseline, only for a positive baseline. Distinguish elapsed time from throughput.

## Pitfalls
A shortcut that does less work is not an improvement unless results remain equivalent. Do not extrapolate tiny samples to tail latency, subscription costs or other machines.

## Verification
Show how to repeat the comparison. If noise, different outputs, errors or a changed bottleneck undermine the conclusion, say inconclusive and identify the deciding next test.

Kaji Engineering v1.0.0 · see package SOURCES.md. Stay within the requested scope. No implicit permission to publish, commit, deploy, discard work or delegate.
