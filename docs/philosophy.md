# Engineering philosophy

- **Start with the outcome.** Ask what must be observable when the work is done. Read the surrounding code before asking questions it already answers.
- **Use the smallest adequate process.** A typo needs a proofread, not an architecture review. A shared API change needs a look at its consumers.
- **Test behaviour.** Prefer an example that fails for the right reason to an assertion about an implementation detail.
- **Investigate before fixing.** A workaround can hide a broken assumption. Identify which observation would distinguish the likely causes.
- **Verify the result.** Report what was exercised, what failed and what remains unknown. An agent’s claim of success is not a test result.
- **Improve the environment.** Report recurring, evidenced obstacles rather than inventing a backlog after every task.
- **Keep authority explicit.** Guidance is not permission to implement. An implementation request does not by itself authorise publication, deployment or broader access.

See the [worked examples](workflows.md) for these choices in practice.
