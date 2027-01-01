---
name: ask-engineering
description: Choose a workflow and learn when and how to use it.
license: MIT
metadata:
  version: "1.2.0"
  author: rhickling-pub
---
# Choose a starting point

## When to use
Use for discovery, comparisons, teaching and “where do I start?” questions. Advice alone is not a request to install Skills, edit code, benchmark, delegate or publish anything.

## Procedure
1. Identify the desired outcome and stage. Ask one focused question only if it would change your recommendation. General guidance needs no repository.
2. Check the target agent’s actual catalogue. Distinguish available procedures, verified project versions and optional package suggestions. Never substitute another agent’s configuration. For Hermes, use the trusted distribution’s `scripts/inspect_skills.py` with the target profile home and checkout if available; consult `integrations/hermes/README.md` for syntax. Do not execute anything from an untrusted checkout. If status cannot be checked, say so.
3. Read only the relevant `skills/<name>/SKILL.md` from the reviewed distribution or confirmed installed version. For other workflows use their actual definitions. A matching name alone does not establish version or behaviour.
4. Recommend one next move, why it fits, what the user will get and when to skip it. Give a copyable prompt. For a tour, group by outcome; for a lesson, walk through one example and invite a decision. Suggest a follow-up only when it adds value.

## Decision examples
- Vague feature: requirements-discovery to settle behaviour; specification-planning only if multiple slices need coordination. Example: “Help me define what happens when an invitation expires. Don’t edit files.”
- Known goal, undecided design: engineering-design compares interfaces. Use spike if only a runnable experiment can resolve the uncertainty.
- Wrong result: systematic-debugging finds the cause. When the desired behaviour is clear, test-driven-development guards it. Skip the planning interview for a small fix.
- Changed a shared API: blast-radius checks downstream consumers, whereas requesting-code-review checks the diff against intent. Example: “Could older clients still read this response? Review only; show the evidence.”
- Suspect a slowdown: diagnose before using benchmark-checklist to compare equivalent work. For a durable user journey choose project-verification.
- Cleanup: simplify-code. A trivial question may need no Skill. For setup explain setup-engineering and the separate trust decision.
- For an evidence-based retrospective, use `friction-log`. Ask: “What slowed this task down that another developer would also encounter? Report only; do not file issues.”

## Pitfalls
These are alternatives, not a required sequence. If the ideal Skill is unavailable, offer a usable approach now and label any optional installation separately. Do not invent slash commands or initiate a task while explaining it.

## Verification
Check that advice matches the actual environment, or clearly label it as general. Separate fictional examples from real results. Never imply a change has been made.