# What earns a finding?

These examples are fictional. A single observation can qualify if the next clean checkout will reliably hit the same obstacle. Repetition alone is not enough.

| Observation | Decision | Reason |
|---|---|---|
| The quick start specifies a runtime rejected by the repository’s version check. The CI runtime works. | **Report** | Cite both locations and the failure. Verify the corrected instructions on a clean checkout. |
| The test command and the editor runner both invoke the same broken setup script. | **Merge** | One cause, two entry points. Keep both reproduction paths under one finding. |
| An open issue already describes the same failure and the same workaround. | **Skip** | A repeated description adds no evidence. If a new platform is affected, reference the issue rather than proposing a duplicate. |
| A closed issue covered the failure. A later revision reproduces it after the documented fix. | **Regression** | Reference the earlier issue and record the affected revision. Do not reopen it automatically. |
| A deployment needed approval, or a command worked after reading its documented prerequisites. | **Skip** | Neither is evidence of a defective workflow. |
| A test failed once and passed on retry, without supporting diagnostics. | **Skip** | Preserve the failed run in the normal verification report. Do not call the test flaky without evidence. |
| Reproduction risks changing customer data. A sanitised trace already isolates the repeated setup fault. | **Report** | Use the trace rather than repeating the operation. If unsafe to disclose, use the private reporting route. |

When ranking, prefer a reproducible blocker with no workaround over repeated minor inconvenience. Break ties with measured impact or the number of distinct affected tasks. Do not assign invented scores.
