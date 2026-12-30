# pytest fixtures replace setUp/tearDown

```python
import pytest

@pytest.fixture
def api_client():
    client = make_client()
    yield client          # test runs here
    client.close()        # teardown, runs even if the test fails

def test_health(api_client):
    assert api_client.get("/health").status_code == 200
```

Use `scope="session"` for expensive setup (a DB container), default function scope for anything a test can mutate.
