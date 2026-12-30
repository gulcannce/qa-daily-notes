# Each test owns its data

Tests that share a user or a record fail randomly when run in parallel.

- Create what you need in the test (or a fixture), with a unique suffix.
- Clean up, or use data that's safe to leave behind.
- Never depend on "the order from yesterday" existing.

```ts
const email = `qa+${Date.now()}@example.com`;
```
