# Engineering workflows

[Skill reference](README.md) · [Setup and rollback](1.1.0/README.md)

These examples use a fictional invitation service. They show what to ask for and how to judge the answer, not results from a real project.

## 1. Turn a vague feature into a small change

> We want temporary invitations. Help me settle the behaviour before writing code. Ask only questions the repository cannot answer.

Start with **requirements-discovery**. “Expires in a day” might mean 24 hours or the end of the next calendar day. Ask for examples at the boundary. Once the rule is agreed, use **engineering-design** if ownership of the rule is unclear. Use **spike** only if a question needs a runnable experiment, such as whether the existing storage layer can enforce one-time use atomically.

For a larger change, **specification-planning** splits delivery into independently testable slices. For a single agreed rule, go straight to **test-driven-development**. A useful first test exercises the public acceptance operation at exactly the expiry time, not the name of an internal helper.

## 2. Investigate a production report

> An invitation sometimes works twice. Reproduce it with isolated data. Distinguish sequential retries from simultaneous requests. Do not touch production.

Use **systematic-debugging**. A sequential replay and two concurrent attempts exercise different hypotheses. Ask for the smallest failing case and evidence that separates them. If neither fails, record the missing conditions rather than claiming a fix. Once reproduced, keep the failing case as a regression test.

## 3. Change a shared response safely

> We plan to replace an expiry timestamp with a status field. Find consumers that would break, including background jobs. Review only.

Use **blast-radius** before implementation. Look for a list of callers, what each expects, and any consumers outside the repository that could not be checked. If compatibility matters, consider adding the new field before removing the old one. After implementation, **requesting-code-review** checks the actual diff against that decision. **simplify-code** is a separate step for cleanup with no change to behaviour.

## 4. Check a claim before shipping

> Is the new invitation lookup faster without changing which requests succeed? Give me a comparison I can repeat.

Use **benchmark-checklist**. Keep the data, concurrency and cache conditions comparable. Count failures as well as latency: a faster path that rejects valid invitations is not an improvement. Report uncertainty when the difference is smaller than run-to-run variation.

Use **project-verification** for the end-to-end journey. With disposable accounts, accept a fresh invitation, verify access and confirm that replay fails. Specify cleanup and a visible pass condition. Stop if the only available environment would send real invitations.

## 5. Learn from a workaround

> We finished the invitation fix. Use `friction-log` to check what would trip up the next developer. Do not create an issue.

Imagine the editor and CLI both failed on clean checkouts because `bootstrap.sh` still calls a retired binary. Running its documented replacement directly worked. That is one finding, not two:

> **Bootstrap — both setup paths call a retired binary**
>
> **Evidence / Reproduction:** On two clean checkouts the editor and CLI reached the same failing call in `bootstrap.sh`.
>
> **Impact / Workaround:** Setup blocked; invoking the replacement directly worked. Time not measured.
>
> **Duplicate check:** Symptoms merged; tracker not checked.
>
> **Proposed improvement / Verification:** Update the shared call and confirm both entry points work without the old binary.

If an existing issue covers both entry points and there is no new evidence, omit the finding. A required deployment approval, an overlooked documented flag or an isolated timeout are not findings either. If three obstacles qualify, report only the two with the strongest demonstrated impact.

**Optional project instruction.** Installing a Skill does not register a completion hook. To request this behaviour routinely, a project maintainer can add the following to the project’s existing agent instructions:

> At the end of substantive engineering work, if you encountered a recurring obstacle, use `friction-log` before the final reply. Omit the section when nothing qualifies. Report only; do not save, file or fix unrelated items.

To consolidate later, supply the earlier reports and ask for recurring causes ranked by observed impact. The Skill does not store a history. Use the [qualification guide](1.1.0/skills/friction-log/references/qualification.md), [report format](1.1.0/skills/friction-log/templates/friction-report.md) or [optional issue draft](1.1.0/skills/friction-log/templates/github-issue.md) as needed.

## Reviewing these procedures

Feedback is most useful with a specific prompt, the Skill selected, what you expected, and the smallest change that would improve the outcome. Which step would you remove? What failure would the procedure miss? Please omit private code, logs and credentials from public issues.