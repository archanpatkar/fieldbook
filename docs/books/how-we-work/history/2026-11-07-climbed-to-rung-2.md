# Climbed to rung 2

## Status

- 2026-11-07
- merged
- Plans: none
- Decided by: Archan Patkar

## What happened

The owner asked to climb to rung 2, with Fieldbook 0.4.0 (the same version as rung 1). The
owner's answers:

- **Explorations:** local. `docs/explorations/` is git-ignored except its README, and so is any
  book's `explorations/` folder.
- **Existing terms file or ADR folder:** none existed; nothing to migrate.

## Evidence

- **Commits:** none yet; the owner commits
- **Ran:** a relative-link check over `README.md`, `AGENTS.md`, `docs/` and `skills/`; a second
  survey of the markers and the rung
- **Result:** 11 files created, 2 `AGENTS.md` sections extended between their markers (how we
  work, how we write docs), `.gitignore` created; no broken links; the second survey found the
  markers at v0.4.0, rung 2 recorded, and nothing to change

## Changed

- `AGENTS.md`: how-we-work gains Concepts and language, and the ADR and explorations bullets;
  how-we-write-docs gains "use the lexicon's terms"
- `.gitignore`: local explorations
- docs/: `lexicon/` (README and the seven method terms), `adr/` (README, template),
  `explorations/README.md`; `README.md` and `how-we-work.md` updated for rung 2
