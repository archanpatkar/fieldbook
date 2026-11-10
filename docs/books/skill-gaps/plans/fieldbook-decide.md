# Close the `fieldbook-decide` gaps

## Status

- landed — 2026-11-10 ([entry](../history/2026-11-10-landed.md))

## Goal

`fieldbook-decide`'s own gaps are each fixed or set aside with why.

## Touches

- `skills/fieldbook-decide/`
- `docs/contracts/fieldbook-decide.md`

## Acceptance

- each gap in its list is fixed, or set aside with why
- the contract describes the changed text
- the gate passes
- the owner's judgement

## Steps

- Take, from [`fieldbook-decide`](../../skill-contracts/design/gaps-found.md#fieldbook-decide): gap 3, the ADR index line's status
  changes in the same change as a supersession; gap 4, a retired decision's status reads
  `superseded by <stem>`; gap 9, `SKILL.md` §3 states "Supersedes: none" and that a proposed ADR
  constrains nothing yet.
- Update the contract to match.
- Closed before take-up: none.

## Changed

- **Contracts:** `fieldbook-decide`: G17 (the index follows the status), G18 (a retired decision's wording), G19 (Supersedes none; proposed constrains nothing); the Not promised line about the index removed
- **ADRs:** none
- **Packages:** `skills/fieldbook-decide/`, text only
- **Beyond Touches:** none
- **Not done:** none
