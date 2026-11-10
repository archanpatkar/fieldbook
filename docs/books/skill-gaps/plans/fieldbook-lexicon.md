# Close the `fieldbook-lexicon` gaps

## Status

- landed — 2026-11-10 ([entry](../history/2026-11-10-landed.md))

## Goal

`fieldbook-lexicon`'s own gaps are each fixed or set aside with why.

## Touches

- `skills/fieldbook-lexicon/`
- `docs/contracts/fieldbook-lexicon.md`

## Acceptance

- each gap in its list is fixed, or set aside with why
- the contract describes the changed text
- the gate passes
- the owner's judgement

## Steps

- Take, from [`fieldbook-lexicon`](../../skill-contracts/design/gaps-found.md#fieldbook-lexicon): gap 5, the description fires
  "when such a name uses a domain word".
- Update the contract to match.
- Closed before take-up: none.

## Changed

- **Contracts:** `fieldbook-lexicon`: G16 (only domain words)
- **ADRs:** none
- **Packages:** `skills/fieldbook-lexicon/`, text only
- **Beyond Touches:** none
- **Not done:** none
