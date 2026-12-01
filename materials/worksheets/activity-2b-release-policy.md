# Activity 2B · Should we block the release?

**15 minutes · Individual**

Spend 8 minutes on the six cases and 7 drafting a short policy. For each case choose **block**, **investigate before approval**, or **accept with justification**. State evidence, consequence, decision owner and follow-up. In class the tutor can compare decisions after submission. For solo follow-up, use the separate exemplar.

| Case | Observed facts |
|---|---|
| 1 · Ownership bypass | An acceptance test confirms private ticket content was returned to a signed-in account without permission. The fix has yet to be checked. |
| 2 · High-severity package advisory | The complete runtime audit matches a high-severity advisory. The affected package and version are confirmed. The team has not assessed reachability of the affected capability. A fixed version exists. |
| 3 · Decorative random number | Bandit flags a pseudo-random choice. Review confirms that the chosen number controls only the order of a static help tip. |
| 4 · Unavailable advisory service | The audit exits with an error. The most recent successful report covers the previous release, which had a different manifest. |
| 5 · Passing checks and missing CSRF coverage | CI passed, but test review finds that no assertion establishes whether state-changing requests require a CSRF token. |
| 6 · Mutable third-party Action | A build job is configured to use a branch of a third-party Action and can write repository contents. The current revision has no independent review. |

| Case | Evidence and consequence | Decision | Approver or owner | Follow-up and review point |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |
| 5 | | | | |
| 6 | | | | |

## Draft a release policy

State which confirmed regressions block release. Describe how severity, exploitability and exposure affect other findings. Explain how you will handle non-applicable alerts, missing scanner data and test gaps. Include who may approve a decision, the scope and time limit of any exception, and when verification is required again. Indicate which conditions are technically enforced by required checks and which need a review decision.
