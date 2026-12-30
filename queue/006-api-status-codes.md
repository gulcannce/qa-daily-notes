# Assert more than the status code

`200 OK` only says the server didn't crash. A good API test also checks:

- the response **schema** (required fields, types)
- the **business value** (`total == sum(items)`)
- **headers** that matter (`Content-Type`, caching, CORS)
- the **side effect** (was the record actually created?)

```ts
const res = await request.post('/orders', { data: order });
expect(res.status()).toBe(201);
const body = await res.json();
expect(body.total).toBe(59.9);
```
