# Negative API tests catch the real incidents

Happy paths are usually tested by the developer. Production breaks on the rest:

- missing / extra / wrong-type fields → `400`
- no token, expired token → `401`
- valid token, someone else's resource → `403` or `404`
- unknown id → `404`
- duplicate create → `409`

The `403` case (accessing another user's data) is also the most common security bug in APIs (OWASP API1: BOLA).
