# Record traces only when tests fail

Playwright traces show every action, network call and DOM snapshot — perfect for debugging CI failures you can't reproduce locally.

```ts
// playwright.config.ts
use: { trace: 'retain-on-failure', screenshot: 'only-on-failure', video: 'retain-on-failure' }
```

Open with `npx playwright show-trace trace.zip`. Upload the `test-results/` folder as a CI artifact.
