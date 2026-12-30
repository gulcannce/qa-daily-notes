# The test pyramid is about feedback speed

Many unit tests, fewer integration/API tests, a handful of end-to-end tests.

The reason isn't dogma, it's cost: a unit test fails in milliseconds and points at one function; an E2E test fails in minutes and points at "somewhere in the stack".

Rule of thumb: test each behaviour at the lowest level where it can actually break.
