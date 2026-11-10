# Decisions (ADRs)

An ADR records one decision and why it was made, so a future reader does not undo it by accident.

## When to write one

All three must hold:

1. **Hard to reverse:** changing your mind later has a meaningful cost.
2. **Surprising without context:** a reader looking at the code would wonder why it is this way.
3. **A real trade-off:** there were genuine alternatives, and one was chosen for specific reasons.

If a decision is easy to reverse, unsurprising or had no real alternative, it belongs in the book's
history instead.

What usually qualifies:

- **Architectural shape:** how the system is divided and composed.
- **Integration patterns** between parts: how they talk, and what they never share.
- **Technology choices with lock-in:** the ones that would take long to swap, not every library.
- **Boundaries and scope:** who owns what, and the explicit no's.
- **Deliberate deviations from the obvious path,** so nobody "fixes" them later.
- **Constraints not visible in the code:** compliance, contracts, budgets.
- **Rejected alternatives,** when the rejection is not obvious.

## How it is written

Start from the [template](template.md).

- A file `<yyyy-mm-dd>-<slug>.md`: the day it was decided, and a slug stating the decision, for
  example `2026-03-04-money-is-integer-cents.md`. The slug is the identity; the date orders.
  References name the whole stem. The same slug twice on one day is refused.
- Front matter `status:`:
  - `proposed` while the owner has not accepted it (it constrains nothing yet, and may still change);
  - `accepted`;
  - `superseded by <stem>` once a newer ADR replaces it;
  - `accepted, partly superseded by <stem>` when a newer ADR replaces part of it (the newer ADR
    says which part).
- A short title stating the decision, then a few sentences: context, decision, why. Add
  "considered options" or "consequences" only when they add something.
- Who decided: the owner, or under the owner's delegation, with the history entry that records it.

## Never edited, except its status

An accepted ADR's text is not changed: its value is that it says what was decided then, and why.
A changed decision is a new ADR that says which ADR it supersedes, in whole or in part; the only edit
to the old one is its status line. A decision that stops applying is retired the same way: a new ADR
saying so, and the old one's status pointing to it.

## Index

<!-- One line per ADR, oldest first: stem, title, status. ADRs named before this scheme keep their
     names and are listed here too. -->

- [`2026-11-07-the-owner-is-a-role`](2026-11-07-the-owner-is-a-role.md) — The owner is a role, held
  by named people — accepted
- [`2026-11-07-choices-are-named-settings`](2026-11-07-choices-are-named-settings.md) — How-we-work
  choices are named settings — accepted
- [`2026-11-07-moves-are-ordered-by-time`](2026-11-07-moves-are-ordered-by-time.md) — Moves are
  ordered by a time in each entry's Status — accepted
-
  [`2026-11-07-the-books-index-is-a-rebuildable-view`](2026-11-07-the-books-index-is-a-rebuildable-view.md)
  — The books index is a view, rebuilt from the books — accepted
-
  [`2026-11-07-ask-through-the-harness-when-the-person-is-there`](2026-11-07-ask-through-the-harness-when-the-person-is-there.md)
  — Ask through the harness's question tool when the person is there — accepted
- [`2026-11-07-the-suite-ships-scripts`](2026-11-07-the-suite-ships-scripts.md) — The suite ships
  scripts — accepted
