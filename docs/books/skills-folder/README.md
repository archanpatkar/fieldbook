# Skills folder

## Status

- Proposed by Archan Patkar, 2026-11-07
- Taken up: 2026-11-07, [move-skills-into-skills-folder](plans/move-skills-into-skills-folder.md)
- Landed 2026-11-07

## Scope

- **In:**
  - where the suite's skills live in this repository: one `skills/` folder, the source
  - how agents in this repository load them: the local `.agents/skills/` and `.claude/skills/`
    link to it, and are not committed
- **Out:**
  - the skills' content (moved as it is)
  - how other repositories install the suite (the README's Install section)

## Depends on

- ADRs: none
- Contracts: none
- Books: [how we work](../how-we-work/), whose open question 1 this settles

## Done means

- the skills live in `skills/`, one folder each, and nowhere else as copies
- the local `.agents/skills/` and `.claude/skills/` link to `skills/`, so agents run the source
  being edited
- every relative link into the skills resolves, the README's included
- the owner's judgement

## Why

The seven skills sat as flat folders at the root, with an untracked copy in `.agents/skills/` that
could drift from them. With `docs/` and `AGENTS.md` now at the root too, the product and the
process were mixed. The README already described a `skills/` folder, so its `why.md` link was
broken: a symptom of the layout, not of the README. One `skills/` folder works like `src/` in a
code repository: what ships is in one place, and how we work on it is in `docs/`.

## Where it stands

**Landed**

- [Move the skills into `skills/`](plans/move-skills-into-skills-folder.md) — 2026-11-07

**Merged**

- none

**Taken up**

- none

**Next**

- none

**Set aside**

- none

## Rules

1. `skills/` is the only copy of the skills in this repository; everything else links to it.
2. Each skill stays self-contained: no relative link leaves its own folder.

## Constraints

- The owner commits.
- No skill's content changes in this book.

## Open questions

- none. Committing `.agents/` and `.claude/` was settled: they stay local
  ([entry](history/2026-11-07-links-stay-local.md)).

## History

Dated entries in `history/`, one file each: `history/<yyyy-mm-dd>-<slug>.md`. "Where it stands"
summarises; the history says what happened and why.
