# Bundle fallback templates

## Status

- set aside: moved to [install-stamps](../../install-stamps/plans/complete-installs.md) — 2026-11-07
  ([entry](../history/2026-11-07-joined.md))

## Goal

No skill falls back to a template it does not bundle.

## Touches

- `skills/fieldbook-decide/assets/`, `skills/fieldbook-parallel/assets/`: a history-entry template
- `skills/fieldbook-lexicon/SKILL.md`: the README it creates carries the entry format
- `scripts/check.py`: the new copies in `COPIES`
- their contracts in `docs/contracts/`

## Acceptance

- each new copy is identical to `fieldbook-manage`'s, and the gate checks it
- each contract's G3 holds without a caveat
- the gate passes
- the owner's judgement

## Steps

- Take the gaps from [gaps-found](../../skill-contracts/design/gaps-found.md): decide 6, parallel 4, lexicon 1.
- Copy the templates, add them to `COPIES`, update the skills and contracts.

## Changed

<Once merged.>
