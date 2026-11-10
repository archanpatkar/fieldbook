# Install complete, or not at all

## Status

- landed — 2026-11-10 ([entry](../history/2026-11-10-landed.md))

## Goal

A skill installs a file complete, or not at all, and never falls back to a template it does not
bundle.

## Touches

- `skills/fieldbook-lexicon/SKILL.md`: the README it creates carries the entry format
- `skills/fieldbook-decide/assets/`, `skills/fieldbook-parallel/assets/`: a history-entry template
- `scripts/check.py`: the new copies in `COPIES`
- their contracts

## Acceptance

- no skill points at a template it does not bundle
- each contract's G3 holds without a caveat
- the gate passes
- the owner's judgement

## Steps

- Gaps from [gaps-found](../../skill-contracts/design/gaps-found.md): lexicon 1, decide 6, parallel 4.

## Changed

- **Contracts:** decide (G16 a history entry has a template), parallel (G24 the same), lexicon (G10
  a created README is complete); stale Not promised lines dropped from archive, decide, lexicon and
  manage
- **ADRs:** none
- **Packages:** `fieldbook-decide` and `fieldbook-parallel` bundle the history-entry template;
  `fieldbook-lexicon` creates its README with the entry format; `scripts/check.py` keeps the new
  copies identical
- **Beyond Touches:** none
- **Not done:** none
