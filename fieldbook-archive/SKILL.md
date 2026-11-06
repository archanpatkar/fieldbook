---
name: fieldbook-archive
description: Move a book to the archive folder. Use only when the owner, or an agent the owner instructed, asks to archive a named book; never on your own initiative, and never just because a book landed or was set aside.
metadata:
  suite: fieldbook
  version: "0.4.0"
---

# Archive a book

Archiving moves a finished or set-aside book out of the working set, into the books' `archive/`
folder, where it stays readable; only on request, from the owner or an agent the owner instructed.
The repository holds the rules: read its `how-we-work.md` and archive README first; where it has
no archive README, install `assets/books/archive/README.md`.

**Why:** a working set that only grows stops teaching; readers can no longer see what is live.
Archiving keeps finished books readable but out of the way, and only the owner decides when.
The full reasoning: "Why Fieldbook works this way", in `fieldbook-bootstrap`.

## 1. Check

- The request names the book, and who asked.
- The book has nothing taken up or next: every plan is landed or set aside.
- List every live document linking into the book (READMEs, plans, contracts, lexicon). History
  entries and ADRs keep their links as written; the archive README's line makes them findable.

If anything blocks (open work, a link you cannot fix), stop and report it to whoever asked.

## 2. Archive

In one change:

1. A final history entry, kind `archived`, like the book's earlier ones: who asked, the outcome.
2. Move `books/<item>/` to `books/archive/<item>/`, whole.
3. Remove its line from the books index; add one to the archive README (name, outcome, landed or
   set-aside date, archived date).
4. Point live links at the new path. (Books local only: the same steps, without a commit.)

## 3. Verify

- The book's README and history are at the new path.
- No live document links to the old path.

**Done when** the book is out of the index, readable in the archive, and its final entry names the
request.
