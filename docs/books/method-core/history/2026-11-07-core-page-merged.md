# The core page written

## Status

- 2026-11-07 05:24
- merged
- Plans: [core-page](../plans/core-page.md)
- Decided by: not a decision

## What happened

`core.md` holds the method's shared rules on one page: terms (move, role, view, setting, one
change, the Status line, live document), the docs root, the five roles, the eleven moves with what
each requires, the views and the summary rule for a book's state, the nine settings with their
defaults, the rung table, how to ask, and G1–G4. It is canonical in `fieldbook-bootstrap`; the other
six skills carry identical copies, and the gate checks all six.

The moves table first wrapped long cells across rows, which breaks how a table renders and the
docs style; its requirements moved to bullets under a short table.

## Evidence

- **Commits:** none yet; the owner commits
- **Ran:** `python3 -I scripts/check.py`
- **Result:** 4 of 4 pass; "template copies are identical" now covers 13 pairs, 6 of them the core

## Changed

- **Contracts:** all seven gain a Shared rules line
- **Lexicon:** none here; the four terms were settled first
