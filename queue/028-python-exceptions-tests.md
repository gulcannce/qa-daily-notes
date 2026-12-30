# Assert exceptions with pytest.raises

```python
import pytest

def test_rejects_negative_amount():
    with pytest.raises(ValueError, match="must be positive"):
        charge(-10)
```

`match` is a regex checked against the message, so the test fails if the right type is raised for the wrong reason.
