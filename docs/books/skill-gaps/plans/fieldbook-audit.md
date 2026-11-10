# Close the `fieldbook-audit` gaps

## Status

- landed — 2026-11-10 ([entry](../history/2026-11-10-landed.md))

## Goal

`fieldbook-audit`'s own gaps are each fixed or set aside with why.

## Touches

- `skills/fieldbook-audit/`
- `docs/contracts/fieldbook-audit.md`

## Acceptance

- each gap in its list is fixed, or set aside with why
- the contract describes the changed text
- the gate passes
- the owner's judgement

## Steps

- Take, from [`fieldbook-audit`](../../skill-contracts/design/gaps-found.md#fieldbook-audit): gap 1, every finding has a tier (A3
  Blocking; any unlisted finding For the owner); gap 4, the lexicon is in §1's read list; gap 5,
  check E is not applicable where the repository has no "How we write docs".
- Update the contract to match.
- Closed before take-up: none.

## Changed

- **Contracts:** `fieldbook-audit`: G16 (every finding has a tier), G17 (the lexicon read for D), G18 (docs style follows the repository); G1 and G12 adjusted; the Not promised line about untiered checks removed
- **ADRs:** none
- **Packages:** `skills/fieldbook-audit/`, text only
- **Beyond Touches:** none
- **Not done:** none
