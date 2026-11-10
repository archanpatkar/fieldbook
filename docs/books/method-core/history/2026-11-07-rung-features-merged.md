# The rung, feature by feature

## Status

- 2026-11-07 05:29
- merged
- Plans: [rung-features](../plans/rung-features.md)
- Decided by: not a decision

## What happened

Every skill's rung rule now reads the `rung` setting and cites the core's rung table, so no skill
keeps its own mapping. Audit names the rung of each check, and the rung wins over "How we write
code" for check F. Archive states that it applies at every rung. Parallel, with no gate set, asks
the owner before the first merge. G2 is now worded so bootstrap makes it too: it writes only the
parts the table gives each rung climbed. All seven skills make G1–G4.

## Evidence

- **Commits:** none yet; the owner commits
- **Ran:** `python3 -I scripts/check.py`; a search for "not made" in the contracts
- **Result:** 4 of 4 pass; no shared guarantee is marked "not made"

## Changed

- **Contracts:** all seven, G2
