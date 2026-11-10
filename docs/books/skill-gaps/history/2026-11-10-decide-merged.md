# The fieldbook-decide gaps closed

## Status

- 2026-11-10 12:15
- merged
- Plans: [fieldbook-decide](../plans/fieldbook-decide.md)
- Decided by: not a decision

## What happened

A stream in the shared checkout closed the plan's gaps. §3 Write gives "Supersedes: none", says a proposed ADR constrains nothing yet, and puts the status on the index line; §4 Supersede gives a retired decision `superseded by <stem>` and changes the old ADR's index line in the same change.

At merge: The coordinator dropped the contract's hard-coded version. The stream offered wording for the bundled ADR README, a gate-checked copy; not taken, since `SKILL.md` now states it.

## Evidence

- **Commits:** none yet; the owner commits
- **Ran:** the stream's `python3 -I scripts/check.py`; the coordinator's check of every changed
  path against the six allow-lists; the gate after merging
- **Result:** no file outside any allow-list changed, and no gate-checked copy; 7 of 7 checks pass

## Changed

- **Contracts:** `fieldbook-decide`
