---
name: test-driven-development
description: Test public behaviour one change at a time.
version: 1.0.0
author: Yoru (Hermes Agent)
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [engineering, kaji]
---
# Test public behaviour one change at a time

## When to use
Use for test-first work, new behaviour or a reproducible regression. Honour explicit TDD and repository test rules. Do not manufacture tests for prose.

## Procedure
1. Pick one observable behaviour at the narrowest stable public interface. Use production logic and realistic fixtures. Stub only an external boundary and verify the stub matches its contract.
2. Run the focused check with `terminal` before changing behaviour. Confirm failure for the intended reason, not a broken fixture. If already green, look for a missing condition. Preserve existing implementation; use an isolated baseline if available.
3. Make the smallest complete change that handles the case. Rerun the same check, then add the next boundary or failure case. Refactor only while green.
4. If an automated test is impractical, exercise a deterministic alternative and state its limits. If test-first was required and cannot be demonstrated, report that rather than claiming TDD.

## Pitfalls
Do not delete working code to recreate a red test. Do not assert private calls instead of results or weaken a check to get green.

## Verification
Report the observed failure and passing rerun where available, relevant wider tests and any untested path. Example: repeat the same request twice and assert one durable result, not a helper call count.

Kaji Engineering v1.0.0 · see package SOURCES.md. Stay within the requested scope. No implicit permission to publish, commit, deploy, discard work or delegate.
