# Boundary value analysis in one example

Bugs cluster at the edges. For a field that accepts ages 18–65, test:

| Value | Expected |
|---|---|
| 17 | rejected |
| 18 | accepted |
| 65 | accepted |
| 66 | rejected |

Four cases cover most off-by-one mistakes (`>` vs `>=`). Add one invalid type (e.g. `"abc"`) and an empty value.
