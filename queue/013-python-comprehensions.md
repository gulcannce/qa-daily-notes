# Python: list comprehensions vs loops

```python
squares = [n * n for n in range(10) if n % 2 == 0]
# [0, 4, 16, 36, 64]
```

Same as a 4-line loop with `append`. Use a comprehension when it fits on one readable line; switch back to a loop when you need several conditions or side effects.

Dict and set versions exist too: `{k: v for k, v in pairs}`, `{x for x in items}`.
