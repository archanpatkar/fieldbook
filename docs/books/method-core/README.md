# Method core

## Status

- Proposed by Archan Patkar, 2026-11-07
- Taken up: 2026-11-07, all six plans
- Landed 2026-11-10

## Scope

- **In:** what must read the same in every skill, written once and copied to each:
  - [Write the core page](plans/core-page.md)
  - [Moves, roles and failure](plans/moves-and-roles.md)
  - [Named settings, and the shared-checkout mode](plans/named-settings.md)
  - [The rung, feature by feature](plans/rung-features.md)
  - [Asking through the harness](plans/asking-channel.md)
  - [The books index as a view](plans/index-as-view.md)
- **Out:**
  - installed files over time, in [install-stamps](../install-stamps/)
  - each skill's own gaps, in [skill-gaps](../skill-gaps/)
  - quorums and approval chains: a team that needs one writes it as a book's Constraint

## Depends on

- ADRs, all accepted:
  - [`2026-11-07-the-owner-is-a-role`](../../adr/2026-11-07-the-owner-is-a-role.md)
  - [`2026-11-07-choices-are-named-settings`](../../adr/2026-11-07-choices-are-named-settings.md)
  - [`2026-11-07-moves-are-ordered-by-time`](../../adr/2026-11-07-moves-are-ordered-by-time.md)
  - [`2026-11-07-the-books-index-is-a-rebuildable-view`](../../adr/2026-11-07-the-books-index-is-a-rebuildable-view.md)
  - [`2026-11-07-ask-through-the-harness-when-the-person-is-there`](../../adr/2026-11-07-ask-through-the-harness-when-the-person-is-there.md)
  - [`2026-11-07-the-suite-ships-scripts`](../../adr/2026-11-07-the-suite-ships-scripts.md)
- Contracts: all seven, each changed with its skill
- Books: [skill-contracts](../skill-contracts/) (the gaps), [gate-check](../gate-check/) (the
  checks), [install-stamps](../install-stamps/) (before the release)

## Done means

- `core.md` is in every skill, identical, and every skill cites it for moves, roles, settings,
  rungs, the docs root and G1–G4
- a solo repository and a team are both expressed by settings alone
- every skill asks through the harness when the person is there, and records the answer
- the books index rebuilds from the books, by rule or by script
- one release carries it, and the bootstrap upgrade of this repository keeps its edits
- the owner's judgement

## Why

Writing the seven contracts found 55 gaps; most were symptoms of a few shared causes: the method's
unit of action (the move) was never defined, the rung was too coarse for features, who commits was
never asked, and skills that each held alone did not compose (a Blocking finding blocked nothing).
Each skill re-described the same concepts and they drifted. The design in
[design/core-design.md](design/core-design.md) writes them once, as a page of tables, and extends
them to teams and to asking through the harness.

## Where it stands

**Landed**

- [Write the core page](plans/core-page.md) — 2026-11-10
- [Moves, roles and failure](plans/moves-and-roles.md) — 2026-11-10
- [Named settings, and the shared-checkout mode](plans/named-settings.md) — 2026-11-10
- [The rung, feature by feature](plans/rung-features.md) — 2026-11-10
- [Asking through the harness](plans/asking-channel.md) — 2026-11-10
- [The books index as a view](plans/index-as-view.md) — 2026-11-10

**Merged**

- none

**Taken up**

- none

**Next**

- none

**Set aside**

- none

## Rules

1. The core holds only what must read the same everywhere; a skill's own steps stay in its
   `SKILL.md`.
2. A concept joins the core when it recurs in at least three skills, has drifted, and the gate can
   check it.
3. The moves are fixed; only the named settings vary.
4. A skill's text and its contract change in the same piece.
5. No plan applies an ADR until the owner accepts it.

## Constraints

- The owner commits.
- One release, 0.5.0, after this book and [install-stamps](../install-stamps/) land.
- New terms (move, role, view, setting) are settled in the lexicon before the core uses them.

## Open questions

- none. The ADRs were accepted and the order settled at take-up
  ([entry](history/2026-11-07-taken-up.md)).

## History

Dated entries in `history/`, one file each: `history/<yyyy-mm-dd>-<slug>.md`. "Where it stands"
summarises; the history says what happened and why.
