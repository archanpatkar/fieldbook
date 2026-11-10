---
name: fieldbook-decide
description: Record a decision as an ADR, or supersede one in whole or in part. Use when a choice is hard to reverse, surprising without context and a real trade-off, or when work contradicts an accepted ADR.
metadata:
  suite: fieldbook
  version: "0.5.1"
---

# Decide

An **ADR** records one hard-to-reverse decision and why, so nobody undoes it by accident; smaller
decisions are history entries. The repository holds the rules: read its ADR README and template
first; only where it has none, install `assets/adr/README.md` and `assets/adr/template.md`,
stamped (core: Stamps).

**Why:** an ADR crystallizes tacit knowledge, the "no, because…" a choice drew out, so the next
reader does not undo it. Three tests keep ADRs rare, and dated names keep them from colliding.
The full reasoning, optional reading: `fieldbook-bootstrap/references/why.md`.

**Shared rules:** [`references/core.md`](references/core.md): the moves, roles, settings, the docs
root, the rung table, how to ask, and the shared guarantees G1–G4. Where this skill names one of
them, it means what the core says.

**The rung:** ADRs are rung 2 (core: The rung). If the `rung` setting is 1, write a `decision`
history entry in the book instead, and say ADRs come with rung 2. At rung 2 or 3, proceed. No rung
recorded: the core's default, 3.

## 1. Test it

All three must hold:

1. **Hard to reverse:** changing your mind later has a real cost.
2. **Surprising without context:** a reader of the code would wonder why.
3. **A real trade-off:** genuine alternatives existed, and one was chosen for reasons.

Any one missing: it is a `decision` history entry of the book, not an ADR. Stop here.

## 2. Check what it touches

- Every accepted ADR in the same area. If the decision contradicts one, it **supersedes** it, in
  whole or in part; ask the owner, and write only once they agree.
- The contracts it constrains, and the books whose Rules it changes.

**Done when** every related ADR is named as unaffected, superseded or partly superseded.

## 3. Write

- **File:** `<adr>/<yyyy-mm-dd>-<slug>.md`: the day it is decided, and a slug stating the decision.
  The slug is the identity; references name the whole stem. A slug already used that day is
  refused; pick a sharper one. Existing numbered ADRs keep their names.
- **Status:** `proposed` until the owner accepts; then `accepted`. A proposed ADR may still be
  revised, and constrains nothing yet; an accepted one is not revised. Accepting is the owner's,
  in its own change, with a `decision` entry in the book.
- **Title:** the decision, stated; then the template's sections, optional ones only if they add.
- **Who decided:** the owner, or "under the owner's delegation" with the entry recording it.
- **Supersedes:** the ADR it replaces and, for a partial supersession, exactly which part; or
  `none`.
- **The index line** in the ADR README, with the ADR's status.

## 4. Supersede

The only edit to an accepted ADR is its status line:

- whole: `superseded by <new ADR's stem>`;
- part: `accepted, partly superseded by <new ADR's stem>`; the new ADR says which part;
- a decision that simply stops applying: a new ADR saying so, and the old status
  `superseded by <new ADR's stem>`, as for a whole supersession.

The old ADR's index line in the ADR README takes the new status in the same change.

## 5. Follow through

- The book gets a `decision` history entry linking the ADR (`fieldbook-manage`, if installed), and
  lists it under Depends on; without `fieldbook-manage`, the entry starts from the repository's
  history-entry template, else from `assets/books/templates/history-entry.md`. With no book for
  the decision, open one (`fieldbook-manage`; absent,
  from the repository's book template), or ask the owner where it belongs.
- Terms the ADR settles go into the lexicon (`fieldbook-lexicon`, if installed); _Settled by_
  names the ADR.
- Contracts change only when code merges; until then the book's Rules carry the decision.

**Done when** the ADR, any status lines, the history entry and any lexicon entries are in one
change; acceptance follows in its own. If any step cannot be done, stop and report it (G4).
