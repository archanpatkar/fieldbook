# Stop and report on failure

## Status

- set aside: moved to [method-core](../../method-core/plans/moves-and-roles.md) — 2026-11-07
  ([entry](../history/2026-11-07-joined.md))

## Goal

Every skill whose steps can fail says what follows: stop, keep or undo what was written, and
report to whoever asked.

## Touches

- `skills/fieldbook-archive/SKILL.md`, `skills/fieldbook-audit/SKILL.md`,
  `skills/fieldbook-bootstrap/SKILL.md`, `skills/fieldbook-manage/SKILL.md`
- their contracts in `docs/contracts/`

## Acceptance

- one shared wording, in each of the four skills
- each contract's Failures section names it, with no "not stated" left for a failed step
- the gate passes
- the owner's judgement

## Steps

- Draft the shared wording; take each skill's failure gaps from [gaps-found](../../skill-contracts/design/gaps-found.md):
  archive 3–4, audit 1, bootstrap 7, manage 7.
- Apply it to each skill and its contract.

## Changed

<Once merged.>
