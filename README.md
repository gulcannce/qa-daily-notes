# QA Daily Notes

One short, practical note a day on test automation, API testing, Python and software quality.
Each note is written ahead of time into `queue/` and a GitHub Actions workflow publishes the next one every morning.

## Latest

<!-- latest:start -->
<!-- latest:end -->

## How it works

- `queue/` holds upcoming notes (`NNN-slug.md`, published in file-name order).
- `.github/workflows/daily-note.yml` runs daily, moves the next note into `notes/YYYY/MM/YYYY-MM-DD.md` and updates this README.
- If the queue is empty, the workflow commits nothing.

## Topics

Playwright · API testing · test design · CI · Python · flaky tests · accessibility
