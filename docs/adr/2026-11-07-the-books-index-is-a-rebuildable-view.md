---
status: accepted
---

# The books index is a view, rebuilt from the books

- **Decided:** 2026-11-07, by Archan Patkar, recorded in the
  [method-core](../books/method-core/history/2026-11-07-taken-up.md) book
- **Supersedes:** none

## Context

Every move edits `books/README.md`. With a team, or parallel streams without one coordinator,
that one shared file conflicts on almost every merge.

## Decision

The books index is a view: each line is rebuilt from its book's Status, and its conflicts are
never resolved by hand, only by rebuilding. The rule, in prose, is the authority.
`fieldbook-manage` bundles an optional script that rebuilds it; agents use it when Python is
available and follow the rule otherwise. A book's own views stay hand-written, checked by the gate.

## Why

A rebuildable file makes its merge conflicts trivial. Keeping the rule in prose keeps the suite
usable with no tool; the script is a convenience, not a dependency.

## Considered options

- **Hand-written, as today:** no tooling; conflict-prone for teams.
- **Generate every view:** least drift; makes the suite depend on a tool for every move.
- **Script required:** cleanest; every repository then needs Python.

## Consequences

- The gate checks, in this repository, that the script's output equals what the rule describes.
- See [the suite ships scripts](2026-11-07-the-suite-ships-scripts.md).
