"""Stamp an installed file, or say whether an installed file was edited (core: Stamps).

Usage:
    python3 -I stamps.py stamp <file> <template> <version>   write or replace the stamp
    python3 -I stamps.py check <file>...                      unstamped, unedited or edited
    python3 -I stamps.py sections <AGENTS.md> [--stamp]       each Fieldbook section's state;
                                                              --stamp writes its marker's hash

Optional: without Python, the hash is `tail -n +2 <file> | shasum -a 256 | cut -c1-12` on a
stamped file, and the same without `tail` before stamping. Standard library only.

The rule:
- the stamp is the file's first line: <!-- fieldbook:installed <template> v<version> sha:<hash> -->
- <hash> is the first 12 hex digits of the SHA-256 of the file's text after the stamp line, taken
  as installed, placeholders filled;
- a file with no stamp counts as edited; a file whose text still hashes to its stamp is unedited;
  otherwise it is edited;
- an AGENTS.md section's begin marker carries the hash of the lines between its markers, the same
  way: <!-- fieldbook:begin <section> v<version> sha:<hash> -->. Without Python:
  `sed -n '/fieldbook:begin <section> /,/fieldbook:end <section> /p' AGENTS.md | sed '1d;$d'`
  piped to the same `shasum`.
"""

import hashlib
import re
import sys
from pathlib import Path

STAMP = re.compile(r"^<!-- fieldbook:installed (\S+) v(\d+\.\d+\.\d+) sha:([0-9a-f]{12}) -->$")
BEGIN = re.compile(
    r"^<!-- fieldbook:begin ([a-z-]+) v(\d+\.\d+\.\d+)(?: sha:([0-9a-f]{12}))? -->\n", re.M
)


def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()[:12]


def split(text):
    """The stamp's fields, if any, and the text after it."""
    first, _, rest = text.partition("\n")
    match = STAMP.match(first)
    return (match.groups(), rest) if match else (None, text)


def stamp(path, template, version):
    _, body = split(path.read_text())
    path.write_text(f"<!-- fieldbook:installed {template} v{version} sha:{digest(body)} -->\n{body}")


def state(path):
    fields, body = split(path.read_text())
    if fields is None:
        return "unstamped"
    return "unedited" if digest(body) == fields[2] else "edited"


def sections(path, write=False):
    """Each section's name and state; with write, its begin marker takes its hash."""
    text = path.read_text()
    found = []
    # Last to first: rewriting a marker shifts every later offset.
    for match in reversed(list(BEGIN.finditer(text))):
        name, version, recorded = match.groups()
        end = text.index(f"<!-- fieldbook:end {name} -->", match.end())
        body = text[match.end():end]
        found.append((name, "unhashed" if recorded is None else
                      "unedited" if digest(body) == recorded else "edited"))
        if write:
            new = f"<!-- fieldbook:begin {name} v{version} sha:{digest(body)} -->\n"
            text = text[:match.start()] + new + text[match.end():]
    if write:
        path.write_text(text)
    return found[::-1]


def main(argv):
    if len(argv) >= 5 and argv[1] == "stamp":
        stamp(Path(argv[2]), argv[3], argv[4])
        return 0
    if len(argv) >= 3 and argv[1] == "check":
        for name in argv[2:]:
            print(f"{state(Path(name))}  {name}")
        return 0
    if len(argv) >= 3 and argv[1] == "sections":
        for name, found in sections(Path(argv[2]), "--stamp" in argv):
            print(f"{found}  {name}")
        return 0
    print("\n".join(__doc__.strip().splitlines()[2:7]))
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
