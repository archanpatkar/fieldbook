---
name: fieldbook-decide
description: Record a decision as an ADR, or supersede one in whole or in part. Use when a choice is hard to reverse, surprising without context and a real trade-off, or when work contradicts an accepted ADR.
metadata:
  suite: fieldbook
  version: "0.4.0"
---

# Decide

An **ADR** records one hard-to-reverse decision and why, so nobody undoes it by accident; smaller
decisions are history entries. The repository holds the rules: read its ADR README and template
first; only where it has none, install `assets/adr/README.md` and `assets/adr/template.md`.

**Why:** an ADR crystallizes tacit knowledge, the "no, because…" a choice drew out, so the next
reader does not undo it. Three tests keep ADRs rare, and dated names keep them from colliding.
The full reasoning: "Why Fieldbook works this way", in `fieldbook-bootstrap`.

**The rung:** ADRs are rung 2. If `how-we-work.md` records rung 1, write a `decision` history entry
in the book instead, and say ADRs come with rung 2. No rung recorded: all rungs apply.

## 1. Test it

All three must hold:

1. **Hard to reverse:** changing your mind later has a real cost.
2. **Surprising without context:** a reader of the code would wonder why.
3. **A real trade-off:** genuine alternatives existed, and one was chosen for reasons.

Any one missing: it is a `decision` history entry of the book, not an ADR. Stop here.

## 2. Check what it touches

- Every accepted ADR in the same area. If the decision contradicts one, it **supersedes** it, in
  whole or in part; tell the owner before writing.
- The contracts it constrains, and the books whose Rules it changes.

**Done when** every related ADR is named as unaffected, superseded or partly superseded.

## 3. Write

- **File:** `<adr>/<yyyy-mm-dd>-<slug>.md`: the day it is decided, and a slug stating the decision.
  The slug is the identity; references name the whole stem. A slug already used that day is
  refused; pick a sharper one. Existing numbered ADRs keep their names.
- **Status:** `proposed` until the owner accepts; then `accepted`. A proposed ADR may still be
  revised; an accepted one is not.
- **Title:** the decision, stated; then the template's sections, optional ones only if they add.
- **Who decided:** the owner, or "under the owner's delegation" with the entry recording it.
- **Supersedes:** the ADR it replaces and, for a partial supersession, exactly which part.
- **The index line** in the ADR README.

## 4. Supersede

The only edit to an accepted ADR is its status line:

- whole: `superseded by <new ADR's stem>`;
- part: `accepted, partly superseded by <new ADR's stem>`; the new ADR says which part;
- a decision that simply stops applying: a new ADR saying so, and the old status pointing to it.

## 5. Follow through

- The book gets a `decision` history entry linking the ADR (`fieldbook-manage`, if installed), and
  lists it under Depends on.
- Terms the ADR settles go into the lexicon (`fieldbook-lexicon`, if installed); _Settled by_
  names the ADR.
- Contracts change only when code merges; until then the book's Rules carry the decision.

**Done when** the ADR, any status lines, the history entry and any lexicon entries are in one
change.
