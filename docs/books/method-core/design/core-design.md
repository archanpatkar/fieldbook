# The core design

How the method is represented once, and why. The reasoning behind the
[method-core](../README.md) book; the book's Rules and the ADRs are what bind.

## The representation

Three were compared:

| | Prose in each skill | Data read by a tool | One page of tables |
|---|---|---|---|
| Shows | each skill's procedure | everything checkable | the shared concepts, readably |
| Hides | the shared concepts | reasoning and nuance | nothing essential |
| Cost | 55 gaps | a runtime and a schema | one page, copied seven times |

Chosen: **one page of Markdown tables with stable IDs**, canonical in `fieldbook-bootstrap`, copied
to each skill and kept identical by the gate, as templates already are.

## What the core holds

1. **The move table.** A history entry records a move; Status, Where it stands and the index line
   are views of the latest one. Columns: move, target (book or plan), role, requires, leads to,
   entry kind, index section, rung.
2. **Roles:** proposer, owner, committer, coordinator, delegate. The table names roles, the
   settings name people.
3. **Named settings:** `rung`, `owners`, `committer`, `coordinator`, `books-live`,
   `explorations`, `one-writer-per-book`, `verify`, `gate`.
4. **Shared guarantees:** G1 the repository holds the rules; G2 applies only what the rung column
   allows; G3 self-contained; G4 stops and reports when a move's requirement fails.
5. **The docs root:** from `AGENTS.md`'s markers, else `docs/`.

Left out on purpose: each skill's own steps, the reasoning (`why.md`), examples, generated book
views, configurable moves, quorums.

## How it was tested

Against what went wrong in this repository: the missing Taken up section (the take-up row names
it), streams without worktrees (`committer` selects the mode), a Blocking finding that blocked
nothing (merge requires none), bootstrap not making G2 (the rung column), the lexicon README cycle
([install-stamps](../../install-stamps/)).

Then a stress test, with teams and asking through the harness added:

| Variation | Result | Answer |
|---|---|---|
| several moves on one day | latest move undefined | a time in each entry's Status |
| a book with plans in different states | views need a rule | targets, and a summary rule |
| owner away | work stops | the `delegated` move |
| two owners disagree | unresolvable by the method | out of scope, recorded as such |
| ten people, fifty books | the index conflicts on every merge | the index as a rebuildable view |
| who said it | unverifiable | record who the agent was told; never an agent's report |
| nobody present | the tool cannot be used | the book holds the question; that piece stops |
| tool limits | batches of about four | asking split by rung |
| another harness | tool names differ | name the capability |
| an installed skill edited | copies drift outside this repository | stamps on `core.md` too |

What held throughout: one entry per move, the fixed set of moves, the question's shape, and the
shared guarantees.
