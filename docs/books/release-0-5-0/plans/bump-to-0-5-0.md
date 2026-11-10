# Bump the suite to 0.5.0

## Status

- landed — 2026-11-10 ([entry](../history/2026-11-10-landed.md))

## Goal

Every version string the suite carries reads 0.5.0, and the README describes the skills as they
now are.

## Touches

- `skills/*/SKILL.md`: `metadata.version`
- `skills/fieldbook-bootstrap/assets/AGENTS-sections.md`: the markers
- `README.md`: Layout and Versioning
- this book, the books index

## Acceptance

- no 0.4.1 outside history entries and installed docs
- the gate passes
- the owner's judgement

## Steps

- Bump the seven `SKILL.md` files, the markers template and the README.
- Describe each skill's `references/core.md` and `scripts/` in the README's Layout.

## Changed

- **Contracts:** none; they describe the skills' text, unchanged by the bump
- **ADRs:** none
- **Packages:** `skills/` (versions only)
- **Beyond Touches:** none
- **Not done:** no tag; the owner tags, if wanted. This repository's upgrade to 0.5.0 is the
  [how we work](../../how-we-work/) book's
