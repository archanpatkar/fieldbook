---
status: accepted
---

# Moves are ordered by a time in each entry's Status

- **Decided:** 2026-11-07, by Archan Patkar, recorded in the
  [method-core](../books/method-core/history/2026-11-07-taken-up.md) book
- **Supersedes:** none

## Context

Book views (Status, Where it stands, the index line) are to follow from a book's latest move.
History file names carry only the date, and one book has five entries on 2026-11-07, so "latest"
is undefined. Numbered names would order them, but collide across branches, which is why names are
dated.

## Decision

Each history entry's Status gives the date and time of the move, `2026-11-07 04:29`. File names
stay `<yyyy-mm-dd>-<slug>.md`. Entries are ordered by that time; the same minute is ordered by the
move table's sequence.

## Why

It orders moves without giving up collision-free names, and costs one field.

## Considered options

- **Precedence from the move table:** no new field; fails when decisions interleave with moves.
- **Numbered suffixes:** exact; collide across parallel branches.

## Consequences

- Entries written before this ADR have dates only; they order by the move table, then name.
- The gate can check that each book's views match its latest move.
