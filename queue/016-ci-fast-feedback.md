# Make CI fail fast

Order pipeline steps from cheapest to most expensive:

1. lint / type check (seconds)
2. unit tests
3. build
4. API / integration tests
5. E2E

A typo should fail in 30 seconds, not after a 15-minute E2E run. Cache dependencies and run independent jobs in parallel.
