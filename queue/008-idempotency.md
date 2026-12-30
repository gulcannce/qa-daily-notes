# Test idempotency on PUT and DELETE

Calling `PUT` or `DELETE` twice must leave the system in the same state as calling it once. Networks retry; your API must survive it.

Test: send the same request twice, then assert the final state (and that the second call didn't return `500`).

`POST` is not idempotent by default; if duplicates are dangerous (payments), check for an idempotency key.
