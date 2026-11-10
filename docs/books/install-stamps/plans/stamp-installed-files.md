# Stamp installed files

## Status

- landed — 2026-11-10 ([entry](../history/2026-11-10-landed.md))

## Goal

Every file a skill installs carries one comment line naming the Fieldbook version and the
template it came from; the bootstrap's upgrade compares against the stamped version's text.

## Touches

- `skills/fieldbook-bootstrap/` (`SKILL.md` Rerun, every template under `assets/`)
- `skills/fieldbook-archive/`, `skills/fieldbook-decide/`, `skills/fieldbook-lexicon/`,
  `skills/fieldbook-manage/`: what they install
- `scripts/check.py`: stamps on every template
- their contracts

## Acceptance

- an upgrade tells edited from unedited text in every stamped file
- a file without a stamp counts as edited: the one-time rule for files installed before 0.5.0
- `core.md` copies carry stamps, so a bootstrap survey sees drift in installed skills
- the gate passes
- the owner's judgement

## Steps

- Gaps from [gaps-found](../../skill-contracts/design/gaps-found.md): bootstrap 3–4 and 10, archive 8.

## Changed

- **Contracts:** bootstrap (G19 upgrades by stamps and marker hashes; G22 installs stamped; G23
  the survey sees what is installed), archive, decide and manage (installs stamped)
- **ADRs:** none
- **Packages:** the core gains Stamps; `fieldbook-bootstrap/scripts/stamps.py` (new: stamps files,
  checks them, hashes `AGENTS.md` sections), copied to archive, decide, lexicon and manage;
  `fieldbook-bootstrap` (survey of installed files and core copies, stamps on write, upgrades by
  stamp, a missing file reinstalled); four skills' install steps say "stamped"; the archive
  README's claim made true
- **Beyond Touches:** `scripts/check.py`'s `MARKER` accepts a marker with a hash, or the version
  check would stop reading stamped `AGENTS.md` markers
- **Not done:** this repository's installed docs have no stamps yet; the bootstrap rerun at the
  release counts them as edited, as the one-time rule says, and stamps what it writes
