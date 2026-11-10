# Moves, roles and failure applied to the skills

## Status

- 2026-11-07 05:27
- merged
- Plans: [moves-and-roles](../plans/moves-and-roles.md)
- Decided by: not a decision

## What happened

The skills now use the core's moves. `fieldbook-manage` states the entry's time and kind, that
history is never rewritten, the `delegate` move, that an offer is not a move, and that a merge
requires no Blocking finding and a passing gate. Both history-entry templates carry the time and
the `delegated` kind. Five skills gained a failure rule naming G4, closing the gaps where a failed
step had no rule.

The shared guarantees grew from three to four, so every contract's own guarantees moved up one,
to start at G5. Nothing outside the contracts cited those numbers, except the skill-contracts
book's Rule 3, which now says so.

## Evidence

- **Commits:** none yet; the owner commits
- **Ran:** a search for every guarantee number cited outside the contracts' Guarantees sections;
  `python3 -I scripts/check.py`
- **Result:** numbers G1–G4 shared in all seven, own guarantees sequential from G5; 4 of 4 gate
  checks pass

## Changed

- **Contracts:** all seven; see the plan's Changed
