# When to mock the network

Mock when you need:
- deterministic edge cases (`500`, timeouts, empty lists)
- to isolate the UI from an unstable dependency

Don't mock when you're testing the integration itself.

```ts
await page.route('**/api/orders', r => r.fulfill({ status: 500 }));
await expect(page.getByText('Something went wrong')).toBeVisible();
```
