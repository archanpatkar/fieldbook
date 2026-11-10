# Install stamps

## Status

- Proposed by Archan Patkar, 2026-11-07
- Taken up: 2026-11-10, both plans
- Landed 2026-11-10

## Scope

- **In:** what a skill installs, over time:
  - [Stamp installed files](plans/stamp-installed-files.md)
  - [Install complete, or not at all](plans/complete-installs.md)
- **Out:** what the installed files say, in [method-core](../method-core/)

## Depends on

- ADRs: none
- Contracts: bootstrap, archive, decide, lexicon, manage, parallel
- Books: [skill-contracts](../skill-contracts/) (the gaps); [method-core](../method-core/) ships in
  the same release

## Done means

- every installed file is stamped, and an upgrade keeps what the repository edited
- no skill installs a file incomplete, or points at one it does not bundle
- the owner's judgement

## Why

The repository holds the rules: once a skill installs a file, the repository's copy wins over the
skill's. Followed over time, a skill's output becomes its input. A lexicon README created without
the entry format makes every later run follow a README with none; a template the bootstrap
installed cannot later be told apart from one the repository edited. A stamp says what was
installed, so a later run knows what it wrote.

## Where it stands

**Landed**

- [Stamp installed files](plans/stamp-installed-files.md) — 2026-11-10
- [Install complete, or not at all](plans/complete-installs.md) — 2026-11-10

**Merged**

- none

**Taken up**

- none

**Next**

- none

**Set aside**

- none

## Rules

1. A stamp is one comment line: the source template, the version, and a hash of the file as
   installed; nothing else.
2. A file without a stamp counts as edited.

## Constraints

- The owner commits.
- Lands before the 0.5.0 release: without stamps, that release's upgrade cannot keep edits.

## Open questions

- none. The stamp's format was settled at take-up ([entry](history/2026-11-10-taken-up.md)).

## History

Dated entries in `history/`, one file each: `history/<yyyy-mm-dd>-<slug>.md`. "Where it stands"
summarises; the history says what happened and why.
