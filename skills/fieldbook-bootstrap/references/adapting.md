# Adapting to an existing repository

Where each kind of existing document goes, for the bootstrap's plan. "Now" is part of the
bootstrap's write list; "later" is a plan of the adoption book.

## Agents files (rung 1)

- **`AGENTS.md` exists:** add the chosen sections between markers after its content, in their
  fixed order (`assets/AGENTS-sections.md`). List rules in the existing text that overlap or
  contradict them, for the owner; rewrite none.
- **Only `CLAUDE.md` exists:** recommend renaming it to `AGENTS.md` with `CLAUDE.md` a symlink to
  it, so every agent reads one file. If declined, add the sections to `CLAUDE.md`.
- **Both, as separate files:** add the sections to `AGENTS.md`; recommend making `CLAUDE.md` a
  symlink, and list what it says that `AGENTS.md` does not.

Each kind belongs to a rung; it is asked about when that rung is climbed.

## Lexicon (rung 2)

- **A terms file** (`CONTEXT.md`, a wiki page, a glossary): one lexicon entry per term, in the
  lexicon's format, with an example sentence for each. Implementation detail goes to the book or
  contract it belongs to. The old file is removed when the plan lands; no stub.
- **Several contexts** (several lexicons or ADR folders): one context per repository for now.
  Report it and stop this rung's migration for the owner's decision; the rest of the bootstrap
  goes on.

## Decisions (rung 2)

- **An ADR folder exists:** keep it and its file names; new ADRs are dated beside them; one index
  lists both. ADRs without a status line get one, the only edit allowed.
- **Decisions recorded elsewhere:** each meeting the three tests may become an ADR in a migration
  plan; the rest become history entries of the book they belong to.

## Design documents, RFCs and specs (rung 1)

Each becomes a book, moved, not rewritten:

- its opening sections (Status, Scope, Depends on, Done means) and "Where it stands" are new;
- its rules move into the README's Rules;
- its dated decisions become history entries, one per dated section, verbatim;
- its reasoning moves into `design/`.

Write the old-to-new mapping as `design/document-mapping.md` in the adoption book.

## Reference and API documents (rung 3)

- **Describing merged behaviour:** contracts, moved; links updated in the same piece.
- **Describing intended behaviour:** the book for that work; a contract never runs ahead of code.

## Notes, research, scratch folders (rung 2)

- Explorations, committed or local per the answer.
- A committed document linking into them: copy what it needs in its own words, then drop the link.

## Other languages

The method and the docs style are language-free. For the code profile, ask how each rule marked
_language_ reads here, and install the answer as the rule's text.
