# Close the `fieldbook-archive` gaps

## Status

- landed — 2026-11-10 ([entry](../history/2026-11-10-landed.md))

## Goal

`fieldbook-archive`'s own gaps are each fixed or set aside with why.

## Touches

- `skills/fieldbook-archive/`
- `docs/contracts/fieldbook-archive.md`

## Acceptance

- each gap in its list is fixed, or set aside with why
- the contract describes the changed text
- the gate passes
- the owner's judgement

## Steps

- Take, from [`fieldbook-archive`](../../skill-contracts/design/gaps-found.md#fieldbook-archive): gap 2, repoint the book's own
  outbound links when it moves one folder deeper, checked in §3; gap 7, the archive line's date
  for a book with plans both landed and set aside: the last plan's date, saying which.
- Update the contract to match.
- Closed before take-up: gap 9 (who asked cannot be verified): closed by the core's Roles, which say "decided by" records
  who the agent was told.

## Changed

- **Contracts:** `fieldbook-archive`: G15 (the book's own links follow it), G16 (one date, named); G8 and G11 adjusted; the Not promised line about outbound links removed
- **ADRs:** none
- **Packages:** `skills/fieldbook-archive/`, text only
- **Beyond Touches:** none
- **Not done:** none
