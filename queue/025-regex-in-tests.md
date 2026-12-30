# Use regex for dynamic text assertions

Exact text breaks on counts, dates and ids.

```ts
await expect(page.getByText(/^\d+ results$/)).toBeVisible();
await expect(page).toHaveURL(/\/orders\/\d+$/);
```

Python equivalent:

```python
import re
assert re.fullmatch(r"ORD-\d{6}", order_id)
```
