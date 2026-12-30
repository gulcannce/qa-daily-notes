# Prefer role-based locators in Playwright

CSS selectors break when markup changes. Role locators follow what the user sees and double as an accessibility check.

```ts
await page.getByRole('button', { name: 'Sign in' }).click();
await expect(page.getByRole('heading', { name: 'Dashboard' })).toBeVisible();
```

Order of preference: `getByRole` → `getByLabel` → `getByText` → `getByTestId`. Reach for CSS/XPath last.
