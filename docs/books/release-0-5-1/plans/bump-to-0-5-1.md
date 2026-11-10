# Bump the suite to 0.5.1

## Status

- landed — 2026-11-10 ([entry](../history/2026-11-10-landed.md))

## Goal

Every version string the suite carries reads 0.5.1.

## Touches

- `skills/*/SKILL.md`: `metadata.version`
- `skills/fieldbook-bootstrap/assets/AGENTS-sections.md`: the markers
- `README.md`: Versioning
- this book, the books index

## Acceptance

- no 0.5.0 outside history entries, stamps and installed docs
- the gate passes
- the owner's judgement

## Steps

- Bump the seven `SKILL.md` files, the markers template and the README.
- Rerun the bootstrap here: upgrade by stamps and marker hashes.

## Changed

- **Contracts:** none
- **ADRs:** none
- **Packages:** `skills/` (versions only)
- **Beyond Touches:** none
- **Not done:** no tag; the owner tags, if wanted
