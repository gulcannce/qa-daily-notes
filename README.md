# QA Daily Notes

One short, practical note a day on test automation, API testing, Python and software quality.
Each note is written ahead of time into `queue/` and a GitHub Actions workflow publishes the next one every morning.

## Latest

<!-- latest:start -->
**4 notes published · 26 in the queue**

- `2027-01-02` · [Boundary value analysis in one example](notes/2027/01/2027-01-02.md)
- `2027-01-01` · [The test pyramid is about feedback speed](notes/2027/01/2027-01-01.md)
- `2026-12-31` · [Stop writing sleep() in UI tests](notes/2026/12/2026-12-31.md)
- `2026-12-30` · [Prefer role-based locators in Playwright](notes/2026/12/2026-12-30.md)
<!-- latest:end -->

## How it works

- `queue/` holds upcoming notes (`NNN-slug.md`, published in file-name order).
- `.github/workflows/daily-note.yml` runs daily, moves the next note into `notes/YYYY/MM/YYYY-MM-DD.md` and updates this README.
- If the queue is empty, the workflow commits nothing.

## Topics

Playwright · API testing · test design · CI · Python · flaky tests · accessibility
