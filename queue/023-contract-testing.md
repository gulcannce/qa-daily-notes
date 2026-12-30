# Contract tests catch breaking API changes early

When a frontend and backend deploy separately, an E2E suite finds breaking changes late.

A contract test checks that the provider still returns what consumers rely on (fields, types, status codes). Lightweight start: validate responses against the OpenAPI schema in your API tests.

Removing or renaming a field should fail a test before it fails a user.
