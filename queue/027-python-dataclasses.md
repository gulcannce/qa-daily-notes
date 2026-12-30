# Python dataclasses for test data

```python
from dataclasses import dataclass, replace

@dataclass(frozen=True)
class User:
    email: str
    role: str = "member"
    active: bool = True

base = User("qa@example.com")
admin = replace(base, role="admin")
```

`frozen=True` stops tests from mutating shared data; `replace` builds variants without repeating every field.
