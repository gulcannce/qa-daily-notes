# A flaky test is a bug, not bad luck

Common root causes, roughly in order:

1. Waiting for time instead of state
2. Shared test data between parallel tests
3. Order dependence (test B needs test A's leftovers)
4. Real network / third-party calls
5. Time zones and "now"

Quarantine it, reproduce with `--repeat-each=20`, fix the cause. Retrying forever just hides the bug.
