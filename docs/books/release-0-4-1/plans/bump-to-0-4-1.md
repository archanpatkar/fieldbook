# Bump the suite to 0.4.1

## Status

- landed — 2026-11-07 ([entry](../history/2026-11-07-landed.md))

## Goal

Every version string the suite carries reads 0.4.1, and this repository's own setup is upgraded
to it with the bootstrap.

## Touches

- `skills/*/SKILL.md`: `metadata.version`
- `skills/fieldbook-bootstrap/assets/AGENTS-sections.md`: the four markers
- `README.md`: the Versioning section
- `AGENTS.md`, `docs/how-we-work.md`: the bootstrap's upgrade
- this book, the [how we work](../../how-we-work/) book, the books index

## Acceptance

- no `0.4.0` outside history entries and the record of the first install
- the installed docs match the 0.4.1 templates, apart from this repository's own lines
- the owner's judgement

## Steps

- Bump the seven `SKILL.md` files, the markers template and the README.
- Rerun the bootstrap here: upgrade the markers, compare every installed template, and record the
  upgrade in the how we work book.

## Changed

- **Contracts:** none
- **ADRs:** none
- **Packages:** `skills/` (versions only)
- **Beyond Touches:** none
- **Not done:** no tag; the owner tags, if wanted
