---
status: accepted
---

# How-we-work choices are named settings

- **Decided:** 2026-11-07, by Archan Patkar, recorded in the
  [method-core](../books/method-core/history/2026-11-07-taken-up.md) book
- **Supersedes:** none

## Context

Skills read the repository's choices from prose bullets in `how-we-work.md`'s "Our choices", and
some choices were never asked: who commits was a Constraint copied into each book, so the parallel
skill assumed agents commit.

## Decision

A setting is any choice a repository records in `how-we-work.md`. The method knows a fixed list of
keys its skills read: `rung`, `owners`, `committer`, `coordinator`, `books-live`, `explorations`,
`one-writer-per-book`, `verify`, `gate`. "Our choices" writes each as one named line; the bootstrap
asks for each and writes them, and skills read them by key. A repository may add settings of its
own, which skills ignore.

## Why

Named keys give every skill one way to read a choice, let the gate check them, and make a
missing choice visible. `committer` settles how parallel streams run: an owner who reserves commits,
with disjoint allow-lists, means a shared checkout.

## Considered options

- **Prose, as today:** readable; every skill parses it differently.
- **A data file** (YAML): checkable; a second format, and the suite stays Markdown.

## Consequences

- The bootstrap upgrade converts existing repositories' bullets into settings; text they edited
  is shown beside the new form, as for any upgrade.
- `fieldbook-parallel` gains a shared-checkout mode, chosen by the settings.
