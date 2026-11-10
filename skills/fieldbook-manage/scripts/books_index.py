"""Rebuild the books index from the books: the index is a view (core: Views).

Usage:
    python3 -I books_index.py <books folder>           rewrite the index's book lines
    python3 -I books_index.py <books folder> --check   report differences, write nothing

Optional: the rule it follows is stated in fieldbook-manage's SKILL.md, and an agent without
Python follows the same rule by hand. Standard library only.

The rule:
- every folder under the books folder with a README.md is a book, except `templates/` and
  `archive/`;
- its line is "- [<title>](<folder>/) — <its Status line>", the Status line being the last bullet
  of its Status section;
- its section comes from its "Where it stands": nothing landed and nothing merged or taken up is
  Proposed; nothing landed but something merged or taken up is Taken up; something landed and
  something still merged, taken up or next is Partly landed; otherwise Landed;
- a book whose Status line starts "Set aside" leaves the index;
- lines are sorted by title, wrapped at 100 columns; an empty section reads "- none yet".
"""

import sys
import textwrap
from pathlib import Path

SECTIONS = ["Landed", "Partly landed", "Taken up", "Proposed"]
SKIPPED = {"templates", "archive"}
WIDTH = 100


def section_lines(text, heading, level="## "):
    """The lines under a heading, up to the next heading of the same level."""
    lines = text.splitlines()
    start = None
    for number, line in enumerate(lines):
        if line.strip() == f"{level}{heading}":
            start = number + 1
        elif start is not None and line.startswith(level):
            return lines[start:number]
    return lines[start:] if start is not None else []


def bullets(lines):
    """Bullets, with their wrapped continuation lines joined."""
    items = []
    for line in lines:
        if line.startswith("- "):
            items.append(line[2:].strip())
        elif line.startswith("  ") and items:
            items[-1] += " " + line.strip()
    return items


def stands(text):
    """Which parts of "Where it stands" have something in them."""
    found = {}
    current = None
    for line in section_lines(text, "Where it stands"):
        if line.startswith("**") and line.endswith("**"):
            current = line.strip("*")
            found[current] = []
        elif current:
            found[current].append(line)
    return {
        part: any(not item.lower().startswith("none") for item in bullets(lines))
        for part, lines in found.items()
    }


def state(text):
    parts = stands(text)
    landed = parts.get("Landed", False)
    moving = parts.get("Merged", False) or parts.get("Taken up", False)
    waiting = parts.get("Next", False)
    if not landed:
        return "Taken up" if moving else "Proposed"
    return "Partly landed" if moving or waiting else "Landed"


def book_line(folder):
    text = (folder / "README.md").read_text()
    title = next(line[2:].strip() for line in text.splitlines() if line.startswith("# "))
    status = bullets(section_lines(text, "Status"))
    if not status:
        raise ValueError(f"{folder.name}: no Status bullets")
    line = f"- [{title}]({folder.name}/) — {status[-1]}"
    wrapped = textwrap.fill(
        line, WIDTH, subsequent_indent="  ", break_long_words=False, break_on_hyphens=False
    )
    return title, status[-1], wrapped


def lines_by_section(books):
    sections = {name: [] for name in SECTIONS}
    for folder in sorted(p for p in books.iterdir() if p.is_dir() and p.name not in SKIPPED):
        if not (folder / "README.md").exists():
            continue
        title, status, wrapped = book_line(folder)
        if status.lower().startswith("set aside"):
            continue
        sections[state((folder / "README.md").read_text())].append((title.lower(), wrapped))
    return {name: [w for _, w in sorted(items)] or ["- none yet"] for name, items in sections.items()}


def rebuild(index_text, sections):
    """Replace each section's bullets; keep everything else in the index as it is."""
    out = []
    lines = index_text.splitlines()
    current = None
    for line in lines:
        if line.startswith("## "):
            current = line[3:].strip()
            out.append(line)
            if current in sections:
                out.append("")
                kept = [
                    l for l in section_lines(index_text, current)
                    if l and not l.startswith(("- ", "  "))
                ]
                if kept:
                    out.extend(kept + [""])
                out.extend(sections[current] + [""])
            continue
        if current in sections:
            continue
        out.append(line)
    return "\n".join(out).rstrip("\n") + "\n"


def main(argv):
    if len(argv) < 2:
        print(__doc__.strip().splitlines()[2])
        return 2
    books = Path(argv[1])
    index = books / "README.md"
    old = index.read_text()
    new = rebuild(old, lines_by_section(books))
    if "--check" in argv:
        if old != new:
            print(f"{index}: not what the books say; rebuild it")
            return 1
        return 0
    if old != new:
        index.write_text(new)
        print(f"{index}: rebuilt")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
