# Python: `is` vs `==`

`==` compares values, `is` compares identity (same object in memory).

```python
a = [1, 2]; b = [1, 2]
a == b   # True
a is b   # False
```

Use `is` only for singletons: `x is None`, `x is True`. Small ints and short strings may *look* like they work with `is` because of interning — don't rely on it.
