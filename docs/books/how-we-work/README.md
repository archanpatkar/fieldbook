# How we work

<!-- The adoption book: installed by the Fieldbook bootstrap at
     docs/books/how-we-work/README.md. -->

## Status

- Proposed by Archan Patkar, 2026-11-07, with Fieldbook 0.4.0
- Taken up: 2026-11-07, the setup to rungs 1, 2 and 3
- Rungs 1–3 and 0.5.1 landed 2026-11-10

## Scope

- **In:** how documents are organised and how work moves from an idea to landed code:
  - books, the lexicon, ADR rules, explorations, contracts, rung by rung
  - `AGENTS.md`'s Fieldbook sections
  - moving existing documents into that shape (one plan per kind)
  - climbing a rung, and later Fieldbook versions, one history entry each
- **Out:**
  - the content of any contract or design (each moves as it is)
  - the repository's tools and their configuration
  - where the skills themselves live: [skills-folder](../skills-folder/)

## Depends on

- ADRs: none
- Contracts: none
- Books: none

## Done means

- every kind of document lives where [how we work](../../how-we-work.md) says
- no committed document links into an exploration
- the docs index and the books index describe what is there
- the owner's judgement

## Why

This repository is Fieldbook's own source: seven skills and a README, and no documents about the
work on them. Decisions about the suite lived in conversations and were lost when they ended. Using
the method here gives the suite's own work a book and a history, and tests the skills on the
repository that ships them.

## Where it stands

**Landed**

- The method set up to rung 1 — 2026-11-07: `AGENTS.md`'s how we work, how we write docs and
  how we ask for judgment sections, `CLAUDE.md` linking to it, `docs/how-we-work.md`, the books
  index, templates and archive README
- Climbed to rung 2 — 2026-11-07: the lexicon with the method's terms, the ADR README and
  template, the explorations README, local explorations in `.gitignore`, and `AGENTS.md`'s rung 2
  parts
- Upgraded to Fieldbook 0.4.1 — 2026-11-07: `AGENTS.md`'s markers; the books index already had
  its Taken up section
- Climbed to rung 3 — 2026-11-07: the contracts README and template, `AGENTS.md`'s contracts
  bullet, and the rung 3 choices in `docs/how-we-work.md`; the code profile declined, then
  turned on for scripts with 0.5.0
- Upgraded to Fieldbook 0.5.0 — 2026-11-10: settings, the code profile for scripts, the new asking
  section, stamps
- Upgraded to Fieldbook 0.5.1 — 2026-11-10: by stamps; markers only

**Merged**

- none

**Taken up**

- none

**Next**

- none

**Set aside**

- none: there were no design documents, RFCs or specs to migrate; `README.md` is the product's
  description and stays as it is
- Reference documents (rung 3): none to migrate; the skills' guarantees are written fresh in the
  [skill-contracts](../skill-contracts/) book

## Rules

The standing rules are how we work's "What must stay true". Migrations add:

1. **A path moves once, in one piece of work,** with every link into it updated in that piece.
2. **No stubs at old paths.**
3. **Moving is not rewriting.** Content moves as it is; only the opening sections, "Where it
   stands" and the split into history entries are new.
4. **Accepted ADRs keep their text and names;** only status lines are added or changed.

## Constraints

- The owner commits.
- No new dependencies, and no change to the repository's tools.

## Open questions

1. The skills existed twice, at the root (tracked) and in `.agents/skills/` (untracked). Which is
   the source? — Settled 2026-11-07: `skills/` is the source, and `.agents/` and `.claude/` link
   to it; see the [entry](history/2026-11-07-skills-source-settled.md).

## History

Dated entries in `history/`, one file each.
