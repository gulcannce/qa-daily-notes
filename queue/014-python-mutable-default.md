# Python's mutable default argument trap

```python
def add(item, bucket=[]):   # one list shared by every call!
    bucket.append(item)
    return bucket

add(1)  # [1]
add(2)  # [1, 2]  <- surprise
```

Defaults are evaluated once, when the function is defined. Fix:

```python
def add(item, bucket=None):
    bucket = [] if bucket is None else bucket
    bucket.append(item)
    return bucket
```
