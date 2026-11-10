# Move the skills into `skills/`

## Status

- landed — 2026-11-07 ([entry](../history/2026-11-07-landed.md))

## Goal

The seven skills live in one `skills/` folder, the only copy; `.agents/skills/` and
`.claude/skills/` link to it.

## Touches

- `fieldbook-*/` → `skills/fieldbook-*/`, moved whole with `git mv`
- `.agents/skills/` (the copies replaced by links)
- `.claude/skills/` (the links repointed)
- `README.md`, only where a path is wrong after the move
- this book, the books index, and the [how we work](../../how-we-work/) book's open question 1

## Acceptance

- `skills/` holds all seven skills, unchanged; nothing named `fieldbook-*` is left at the root
- every link in `.agents/skills/` and `.claude/skills/` resolves into `skills/`
- every relative link in `README.md`, `AGENTS.md`, `docs/` and `skills/` resolves
- the owner's judgement

## Steps

- Check that the `.agents/skills/` copies match the root folders, so deleting them loses nothing.
- `git mv` the seven folders into `skills/`.
- Replace the copies in `.agents/skills/` and the links in `.claude/skills/` with links to
  `skills/<name>`.
- Check every relative link.

## Changed

- **Contracts:** none
- **ADRs:** none
- **Packages:** `skills/` (moved from the root, content unchanged)
- **Beyond Touches:** none
- **Not done:** `README.md` needed no change: its Layout section and `why.md` link already
  described `skills/`
