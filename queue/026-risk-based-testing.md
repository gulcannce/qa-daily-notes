# Risk-based testing: test where it hurts

You can't test everything. Rank features by **impact × likelihood**:

- Impact: money, data loss, legal, many users
- Likelihood: new code, complex logic, past bugs, many integrations

Payment flow with new code → test deeply. Static "About" page → smoke check. Write the ranking down so the trade-off is visible.
