# Shared-checkout streams

## Status

- set aside: moved to [method-core](../../method-core/plans/named-settings.md) — 2026-11-07
  ([entry](../history/2026-11-07-joined.md))

## Goal

`fieldbook-parallel` gains a mode for streams that each write disjoint files in the main
checkout, without committing, and says who commits when the owner reserves commits.

## Touches

- `skills/fieldbook-parallel/` (`SKILL.md`, `assets/stream-brief.md`)
- `skills/fieldbook-manage/SKILL.md`: who commits, in Merge a piece
- `docs/contracts/fieldbook-parallel.md`, `docs/contracts/fieldbook-manage.md`

## Acceptance

- the mode's conditions: disjoint allow-lists, no stream commits, the coordinator reviews
  the diff, the owner commits
- the worktree mode is unchanged
- likely a changed rule of how we work: an ADR, `proposed`
- the gate passes
- the owner's judgement

## Steps

- Take the gaps from [gaps-found](../../skill-contracts/design/gaps-found.md): parallel 1–3, manage 7.
- Write the mode, its brief lines, and who commits; update both contracts.

## Changed

<Once merged.>
