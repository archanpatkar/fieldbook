# Books index: taken up

## Status

- Proposed by Archan Patkar, 2026-11-07
- Taken up: 2026-11-07, [add-a-taken-up-section](plans/add-a-taken-up-section.md)
- Landed 2026-11-07

## Scope

- **In:**
  - the books index template, in both skills that ship it
  - the `fieldbook-manage` moves that place a book's index line
  - this repository's own books index
- **Out:**
  - the suite's version (open question 1)
  - the book template's Status lines, which already say "taken up"

## Depends on

- ADRs: none
- Contracts: none
- Books: none

## Done means

- a book that is taken up or merged, with nothing landed, has a section in the books index
- `fieldbook-manage` says when a book's index line moves, and to where
- the owner's judgement

## Why

The books index had three sections: Landed, Partly landed and Proposed. A book taken up or
merged, but not landed, had nowhere to go: the `skills-folder` book sat under Proposed while its
Status said "merged, awaiting the owner's judgement". The index misreported where work stood, and
will again for every book that is taken up.

## Where it stands

**Landed**

- [Add a Taken up section](plans/add-a-taken-up-section.md) — 2026-11-07

**Merged**

- none

**Taken up**

- none

**Next**

- none

**Set aside**

- none

## Rules

1. The section is named **Taken up**, the method's word for the state, as in a book's "Where it
   stands"; not "In progress", which is not a lexicon term.
2. The index's sections run from Landed down to Proposed, latest state first.

## Constraints

- The owner commits.
- The two template copies stay identical.

## Open questions

- none. Releasing it was settled: Fieldbook 0.4.1, in the [release-0-4-1](../release-0-4-1/)
  book.

## History

Dated entries in `history/`, one file each: `history/<yyyy-mm-dd>-<slug>.md`. "Where it stands"
summarises; the history says what happened and why.
