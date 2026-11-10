# The books index as a view

## Status

- 2026-11-07 05:32
- merged
- Plans: [index-as-view](../plans/index-as-view.md)
- Decided by: not a decision

## What happened

`fieldbook-manage` now says the books index is a view, rebuilt from the books and never
hand-merged, and bundles `scripts/books_index.py`, the suite's first shipped code: standard
library only, its rule stated at the top so an agent without Python can follow it by hand.

On a copy of this repository's books, the script rebuilt the hand-written index exactly, sections
and order, apart from where one line wraps; a second run changed nothing. It then rebuilt the real
index.

The gate gained two checks. Their first run here found a mismatch of the coordinator's own: the
`skill-gaps` manage plan said `set aside` but linked a `redrawn boundary` entry. A `set aside`
entry now records that move.

## Evidence

- **Commits:** none yet; the owner commits
- **Ran:**
  - `books_index.py` on a scratch copy of `docs/books`, with and without `--check`, twice
  - `python3 -I scripts/check.py` here, and on a scratch copy with a plan's Status and a book's
    Status line each changed
- **Result:**
  - the rebuilt index differs from the hand-written one by one line's wrapping; a rerun is a no-op
  - 29 of 29 plans parsed; on the broken copy both new checks fail, naming the files
  - here, after the fix: 6 of 6 pass

## Changed

- **Contracts:** manage G25
