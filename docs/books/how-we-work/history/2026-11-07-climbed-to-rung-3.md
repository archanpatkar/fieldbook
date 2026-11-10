# Climbed to rung 3

## Status

- 2026-11-07
- merged
- Plans: none
- Decided by: Archan Patkar

## What happened

The owner asked to climb to rung 3, with Fieldbook 0.4.1. The owner's answers:

- **Code profile:** declined for now; the only code is the gate script. Turned on by a rerun of
  the bootstrap once the scripts grow. Not a universal section, so nothing moves into
  `how-we-work.md`.
- **One writer per book:** kept.
- **Verify around merges:** both, before and after.
- **The gate command:** `python3 -I scripts/check.py`, built first, in the [gate-check](../../gate-check/)
  book.
- **Existing reference documents:** none; the skills' contracts are written in their own book,
  [skill-contracts](../../skill-contracts/), proposed.

## Evidence

- **Commits:** none yet; the owner commits
- **Ran:** `python3 -I scripts/check.py`; a second survey of the markers and the rung
- **Result:** 2 files created (`docs/contracts/`), the how-we-work section extended between its
  markers; the gate passes; markers at v0.4.1, rung 3 recorded, nothing to change

## Changed

- `AGENTS.md`: how-we-work gains the contracts bullet of "Before a change"
- docs/: `contracts/` (README, template); `README.md` and `how-we-work.md` updated for rung 3
