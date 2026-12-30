"""Move the next note from queue/ into notes/YYYY/MM/ and refresh the README.

Run once a day by .github/workflows/daily-note.yml. Exits 0 without changes
when today's note already exists or the queue is empty, so nothing fake is
ever committed.
"""
from __future__ import annotations

import datetime as dt
import pathlib
import os
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
QUEUE = ROOT / "queue"
NOTES = ROOT / "notes"
README = ROOT / "README.md"
START, END = "<!-- latest:start -->", "<!-- latest:end -->"


def title_of(path: pathlib.Path) -> str:
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return path.stem


def refresh_readme() -> None:
    notes = sorted(NOTES.rglob("*.md"), reverse=True)
    queued = len(list(QUEUE.glob("*.md")))
    lines = [f"**{len(notes)} note{'' if len(notes) == 1 else 's'} published · {queued} in the queue**", ""]
    for note in notes[:7]:
        rel = note.relative_to(ROOT).as_posix()
        lines.append(f"- `{note.stem}` · [{title_of(note)}]({rel})")
    block = "\n".join([START, *lines, END])
    text = README.read_text(encoding="utf-8")
    README.write_text(re.sub(re.escape(START) + ".*?" + re.escape(END), block, text, flags=re.S), encoding="utf-8")


def main() -> int:
    today = dt.datetime.now(dt.timezone.utc).date()
    target = NOTES / f"{today:%Y}" / f"{today:%m}" / f"{today:%Y-%m-%d}.md"
    if target.exists():
        print(f"{target.name} already published, nothing to do")
        return 0
    queued = sorted(QUEUE.glob("*.md"))
    if not queued:
        print("::warning::queue/ is empty - add new notes to keep the log going")
        return 0
    source = queued[0]
    target.parent.mkdir(parents=True, exist_ok=True)
    body = source.read_text(encoding="utf-8").rstrip() + f"\n\n_Published {today:%Y-%m-%d}_\n"
    target.write_text(body, encoding="utf-8")
    source.unlink()
    refresh_readme()
    print(f"published {source.name} -> {target.relative_to(ROOT)}")
    if out := os.environ.get("GITHUB_OUTPUT"):
        with open(out, "a", encoding="utf-8") as fh:
            fh.write(f"title={title_of(target)}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
