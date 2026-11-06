# How we work

<!-- The adoption book: installed by the Fieldbook bootstrap at
     {{docs}}/books/how-we-work/README.md. -->

## Status

- Proposed by {{owner}}, {{date}}, with Fieldbook {{version}}
- Taken up: {{taken-up}}
- The method is set up to rung {{rung}} of 3; {{migration-count}} migrations wait as plans

## Scope

- **In:** how documents are organised and how work moves from an idea to landed code:
  - books, the lexicon, ADR rules, explorations, contracts, rung by rung
  - `AGENTS.md`'s Fieldbook sections
  - moving existing documents into that shape (one plan per kind)
  - climbing a rung, and later Fieldbook versions, one history entry each
- **Out:**
  - the content of any contract or design (each moves as it is)
  - the repository's tools and their configuration

## Depends on

- ADRs: {{existing-adrs-or-none}}
- Contracts: none
- Books: none

## Done means

- every kind of document lives where [how we work](../../how-we-work.md) says
- no committed document links into an exploration
- the docs index and the books index describe what is there
- the owner's judgement

## Why

{{why: one paragraph from the survey, in plain words: what documents existed, what went stale or
was hard to find, and what one shape for people and agents buys this repository.}}

## Where it stands

**Landed**

- none yet

**Merged**

- The method set up to rung {{rung}} — {{date}}: {{what the rungs set up: `AGENTS.md` sections,
  `{{docs}}/how-we-work.md`, the books index and templates (rung 1); the lexicon's method terms,
  the ADR and explorations READMEs (rung 2); the contracts README (rung 3)}}; awaiting the owner's
  judgement

**Taken up**

- none

**Next**

{{one line per migration chosen as "later", each linking its plan}}

**Set aside**

{{one line per kind of document the owner chose to leave, with why}}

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

{{the survey's overlaps and contradictions with the existing AGENTS.md or CLAUDE.md, numbered, each
with a recommendation}}

## History

Dated entries in `history/`, one file each.
