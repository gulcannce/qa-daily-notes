# Log in once, reuse the session

Logging in through the UI before every test wastes minutes. Authenticate once and save the state:

```ts
// auth.setup.ts
await page.goto('/login');
// ...fill and submit...
await page.context().storageState({ path: '.auth/user.json' });
```

Then `use: { storageState: '.auth/user.json' }` in the project config. Keep `.auth/` out of git.
