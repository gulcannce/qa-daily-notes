# Page Objects: keep them thin

A page object should expose **user intentions**, not every element.

```ts
class LoginPage {
  constructor(private page: Page) {}
  async login(email: string, password: string) {
    await this.page.getByLabel('Email').fill(email);
    await this.page.getByLabel('Password').fill(password);
    await this.page.getByRole('button', { name: 'Sign in' }).click();
  }
}
```

Keep assertions in the test, not in the page object, so the test reads like a specification.
