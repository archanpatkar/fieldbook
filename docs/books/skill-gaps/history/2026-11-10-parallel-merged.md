# The fieldbook-parallel gaps closed

## Status

- 2026-11-10 12:15
- merged
- Plans: [fieldbook-parallel](../plans/fieldbook-parallel.md)
- Decided by: not a decision

## What happened

A stream in the shared checkout closed the plan's gaps. §5 Merge back gains step 7: a stream's branch is deleted only with the owner's permission, never at the coordinator's discretion; an unmerged branch is kept and reported. The description names both modes.

At merge: The coordinator fixed two older lines its own named-settings plan had left: the Model's stream and worktree now name both modes, and the Not promised line "Who commits", untrue since the shared checkout, is gone.

## Evidence

- **Commits:** none yet; the owner commits
- **Ran:** the stream's `python3 -I scripts/check.py`; the coordinator's check of every changed
  path against the six allow-lists; the gate after merging
- **Result:** no file outside any allow-list changed, and no gate-checked copy; 7 of 7 checks pass

## Changed

- **Contracts:** `fieldbook-parallel`
