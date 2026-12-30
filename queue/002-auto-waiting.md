# Stop writing sleep() in UI tests

Fixed waits make suites slow *and* flaky: too short on a slow CI runner, wasted time on a fast one.

Playwright's web-first assertions retry until the condition holds or the timeout ends:

```ts
// bad
await page.waitForTimeout(3000);
// good
await expect(page.getByText('Saved')).toBeVisible();
```

If you need a wait, wait for a *state* (a response, an element, a URL), never for a duration.
