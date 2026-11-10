# Named settings and the shared-checkout mode

## Status

- 2026-11-07 05:28
- merged
- Plans: [named-settings](../plans/named-settings.md)
- Decided by: not a decision

## What happened

The bootstrap now asks for the owners and who commits at rung 1, and for the coordinator at rung
3, and writes every answer as a named setting; its upgrade rewrites prose choices into settings.
`fieldbook-parallel` reads its settings by key and picks its mode from `committer`: worktrees when
streams may commit, a shared checkout when only the owner does. The shared checkout is how this
repository ran its seven contract streams, now inside the skill rather than beside it.
`fieldbook-manage` takes the core's defaults when a setting is missing, and leaves commits to the
committer.

## Evidence

- **Commits:** none yet; the owner commits
- **Ran:** `python3 -I scripts/check.py`
- **Result:** 4 of 4 pass

## Changed

- **Contracts:** parallel, manage, bootstrap; see the plan's Changed
