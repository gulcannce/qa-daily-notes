# Five-minute accessibility check

Before any release:

1. Navigate the whole flow with **Tab** only. Is focus always visible?
2. Every image/icon button has an accessible name.
3. Text contrast ≥ 4.5:1 for body text (WCAG AA).
4. Zoom to 200% — nothing overlaps or disappears.
5. Turn on VoiceOver/TalkBack for the main path.

Automate the basics with `@axe-core/playwright`, but keep the manual pass.
