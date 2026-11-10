# Close the `fieldbook-parallel` gaps

## Status

- landed — 2026-11-10 ([entry](../history/2026-11-10-landed.md))

## Goal

`fieldbook-parallel`'s own gaps are each fixed or set aside with why.

## Touches

- `skills/fieldbook-parallel/`
- `docs/contracts/fieldbook-parallel.md`

## Acceptance

- each gap in its list is fixed, or set aside with why
- the contract describes the changed text
- the gate passes
- the owner's judgement

## Steps

- Take, from [`fieldbook-parallel`](../../skill-contracts/design/gaps-found.md#fieldbook-parallel), gap 5: after merge-back, ask the
  owner before deleting a stream's branch, never on the agent's own discretion. And a gap found
  since: the description still says "in git worktrees"; it names the shared checkout too.
- Update the contract to match.
- Closed before take-up: gap 5's other points: one writer per book is now a setting (`one-writer-per-book`); the
  shared-checkout review checks files against the allow-list.

## Changed

- **Contracts:** `fieldbook-parallel`: G25 (branches deleted only with permission), G26 (the description names both modes); the opening and Limits name both modes; the Not promised line about branch deletion removed
- **ADRs:** none
- **Packages:** `skills/fieldbook-parallel/`, text only
- **Beyond Touches:** none
- **Not done:** none
