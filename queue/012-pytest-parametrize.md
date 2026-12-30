# One test, many cases: pytest.mark.parametrize

```python
import pytest

@pytest.mark.parametrize("age, ok", [(17, False), (18, True), (65, True), (66, False)])
def test_age_validation(age, ok):
    assert is_valid_age(age) is ok
```

Each tuple is reported as its own test, so a failure tells you exactly which input broke.
