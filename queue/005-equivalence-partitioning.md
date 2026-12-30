# Equivalence partitioning: fewer tests, same coverage

Group inputs the system should treat the same way and test one value from each group.

Shipping cost by weight: `0–1 kg`, `1–5 kg`, `>5 kg`, plus invalid `≤0`. That's four partitions → four tests, instead of testing every weight.

Combine with boundary values: one value inside each partition, plus the edges between them.
