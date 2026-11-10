---
name: fieldbook-archive
description: Move a book to the archive folder. Use only when the owner, or an agent the owner instructed, asks to archive a named book; never on your own initiative, and never just because a book landed or was set aside.
metadata:
  suite: fieldbook
  version: "0.5.1"
---

# Archive a book

Archiving moves a finished or set-aside book out of the working set, into the books' `archive/`
folder, where it stays readable; only on request, from the owner or an agent the owner instructed.
The repository holds the rules: read its `how-we-work.md` and archive README first; where it has
no archive README, install `assets/books/archive/README.md`, stamped (core: Stamps).

**Why:** a working set that only grows stops teaching; readers can no longer see what is live.
Archiving keeps finished books readable but out of the way, and only the owner decides when.
The full reasoning, optional reading: `fieldbook-bootstrap/references/why.md`.

**Shared rules:** [`references/core.md`](references/core.md): the moves, roles, settings, the docs
root, the rung table, how to ask, and the shared guarantees G1–G4. Where this skill names one of
them, it means what the core says.

**The rung:** archiving is part of books, rung 1 (core: The rung): it applies at every rung.

## 1. Check

- The request names the book, and who asked.
- The book has nothing taken up or next: every plan is landed or set aside.
- List every live document (core: Terms) linking into the book. History entries and ADRs keep
  their links as written; the archive README's line makes them findable.

If anything blocks (no book or no one named, open work, a link you cannot fix), stop and report it
to whoever asked (G4).

## 2. Archive

In one change (core: Terms):

1. A final history entry, kind `archived`, like the book's earlier ones: who asked, the outcome.
2. Move `books/<item>/` to `books/archive/<item>/`, whole.
3. Remove its line from the books index; add one to the archive README (name, outcome, landed or
   set-aside date, archived date). Where its plans both landed and were set aside, the date is the
   last plan's, and the line says which: `landed <date>` or `set aside <date>`.
4. Point live links at the new path.
5. Rewrite the book's own relative links out to other documents for its new depth, one folder
   deeper (`../` becomes `../../`); links inside the book stay as they are. (Books local only: the
   same steps, without a commit.)

## 3. Verify

- The book's README and history are at the new path.
- No live document links to the old path.
- Every relative link in the book that leads out of it resolves from the new path.

If a check fails, fix it in the same change, or undo the move, and report which (G4).

**Done when** the book is out of the index, readable in the archive, and its final entry names the
request.
