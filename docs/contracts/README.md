# Contracts

A contract says what merged code guarantees, for one package or surface. It changes in the same
piece of work as the code, and never describes behaviour that has not merged. When a book and a
contract disagree, the contract wins.

- One file per package or surface: `<name>.md`.
- Start from the [template](template.md); sections beyond its opening are the contract's own.
- Rules still being built live in the book, not here.

## Contracts

<!-- One line per contract: name, one line of what it covers, its book. -->

- [fieldbook-archive](fieldbook-archive.md) — moving a named book to the archive on request: checks,
  the final entry, the move, the index and link updates, and the check afterwards; [skill-
  contracts](../books/skill-contracts/)
- [fieldbook-audit](fieldbook-audit.md) — what an audit of one change guarantees: scope, attribution
  to plans, checks A–F under the rung, and findings reported as blocking, for the owner or nits;
  [skill-contracts](../books/skill-contracts/)
- [fieldbook-bootstrap](fieldbook-bootstrap.md) — setting up, climbing and upgrading the method:
  survey, teaching and questions by rung, the confirmed write list, markers, the adoption book,
  reruns; [skill-contracts](../books/skill-contracts/)
- [fieldbook-decide](fieldbook-decide.md) — ADRs: the three tests, dated slug names, proposed to
  accepted, supersession by status line only, and follow-through in one change; [skill-
  contracts](../books/skill-contracts/)
- [fieldbook-lexicon](fieldbook-lexicon.md) — settling a term with the owner: neighbours first,
  owner-confirmed meaning, entry and index line together, rung-1 refusal, follow-through; [skill-
  contracts](../books/skill-contracts/)
- [fieldbook-manage](fieldbook-manage.md) — keeping a book through its moves, from proposed to
  landed and archived: history entries, index lines, plans, owner-only take-up and landing, parallel
  work offered; [skill-contracts](../books/skill-contracts/)
- [fieldbook-parallel](fieldbook-parallel.md) — running taken-up plans as parallel worktree streams:
  preparation, briefs, and serial merge-back with verification; [skill-contracts](../books/skill-
  contracts/)
