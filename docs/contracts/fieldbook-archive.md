# fieldbook-archive

`fieldbook-archive` owns one move: a finished or set-aside book leaves the working set for the
books' `archive/` folder, where it stays readable, and only on request. Its book:
[skill-contracts](../books/skill-contracts/). No ADR constrains it.

Source: [SKILL.md](../../skills/fieldbook-archive/SKILL.md) and its one asset,
[assets/books/archive/README.md](../../skills/fieldbook-archive/assets/books/archive/README.md).

Shared rules: the skill's [core](../../skills/fieldbook-archive/references/core.md), identical in
every skill. Its terms, moves, roles and settings are the ones this contract uses.

## The model

- **Book:** the record of one item of work, a folder `books/<item>/` with its README, plans,
  design and history.
- **Working set:** the books listed in the books index; an archived book is out of it.
- **Archive:** the folder `books/archive/`, with a README listing each archived book on one line.
- **Request:** the owner, or an agent the owner instructed, asks to archive a named book.
- **Live document:** a document that is kept current and links into the book (READMEs, plans,
  contracts, lexicon). History entries and ADRs are not live; they keep their links as written.
- **Archived entry:** the book's final history entry, kind `archived`.

Example: the owner asks to archive the shop's `checkout-redesign` book, whose plans have all
landed. The skill writes an `archived` entry naming the owner and the outcome, moves the folder to
`books/archive/checkout-redesign/`, swaps its index line for an archive README line, and repoints
the plans and READMEs that linked to it, in one change.

## Guarantees

- **G1 The repository holds the rules:** the skill reads the repository's own documents first,
  and uses its bundled assets only where the repository has none.
  - It reads `how-we-work.md` and the archive README first; it installs its bundled
    `assets/books/archive/README.md` only where the repository has no archive README
    (SKILL.md, opening).
- **G2 The rung:** the skill reads the `rung` setting and applies only what the core's rung table
  allows for it.
  - Archiving is part of books, rung 1, so it applies at every rung (SKILL.md, The rung).
- **G3 Self-contained:** every file the skill needs is in its own folder; where it hands off
  to another skill, it still works alone and says what to do without it.
  - Its one asset is in its folder. It hands off to no skill; the pointer to `fieldbook-bootstrap`
    is for the reasoning only (SKILL.md, **Why**).
- **G4 Stop and report:** when a move's requirement fails, or a step cannot finish, the skill
  stops, leaves what it wrote consistent, and reports what failed and what is left to whoever
  asked.
  - It stops on a request naming no book or no one, open work, or a link it cannot fix; a
    failed verify check is fixed in the same change or the move undone, and reported (SKILL.md,
    §1 Check; §3 Verify).
- **G5 Only on request.** The skill runs only when the owner, or an agent the owner instructed,
  asks to archive a named book; never on its own initiative, and never just because a book landed
  or was set aside (SKILL.md, description and opening).
- **G6 The request is named.** Before acting it checks that the request names the book and who
  asked (SKILL.md, §1 Check).
- **G7 No open work is archived.** It archives a book only when nothing in it is taken up or next:
  every plan is landed or set aside (SKILL.md, §1 Check; archive README, second paragraph).
- **G8 One change.** The final entry, the move, the index and archive README lines, and the
  repointed and rewritten links are made in one change; where books are local only, the same steps
  without a commit (SKILL.md, §2 Archive).
- **G9 A final entry names the request.** It writes a last history entry, kind `archived`, like
  the book's earlier ones, saying who asked and the outcome (SKILL.md, §2 step 1;
  §3 **Done when**).
- **G10 Moved whole.** `books/<item>/` moves to `books/archive/<item>/` whole, so the book's README,
  plans, design and history stay readable there as they were (SKILL.md, §2 step 2; archive README,
  first paragraph).
- **G11 The indexes agree.** The book's line leaves the books index, and one line joins the archive
  README with its name, outcome, landed or set-aside date (see G16), and archived date (SKILL.md,
  §2 step 3).
- **G12 Live links follow; history does not move.** Every live document linking into the book is
  listed first and pointed at the new path; history entries and ADRs keep their links as written,
  and the archive README line makes the book findable from them (SKILL.md, §1 Check; §2 step 4).
- **G13 Verified.** Afterwards it checks that the book's README and history are at the new path
  and that no live document links to the old path (SKILL.md, §3 Verify).
- **G14 Installs are stamped:** the file it installs starts with a stamp naming its template, the
  version and a hash of it as installed (core: Stamps) (SKILL.md, opening).
- **G15 The book's own links follow it.** Its relative links out to other documents are rewritten
  for its new depth, one folder deeper; links inside the book stay as they are. Afterwards it
  checks that every such link resolves from the new path (SKILL.md, §2 step 5; §3 Verify).
- **G16 One date, named.** For a book whose plans both landed and were set aside, the archive
  README line takes the last plan's date and says whether that plan landed or was set aside
  (SKILL.md, §2 step 3).

## Failures

- **Not requested.** Nobody asked, or the book merely landed or was set aside: the skill does not
  run (SKILL.md, description). Retrying helps only once the owner asks.
- **Open work.** A plan is still taken up or next: it stops and reports this to whoever asked
  (SKILL.md, §1 Check). Retrying helps once the plans are landed or set aside.
- **A link it cannot fix.** A live link into the book cannot be repointed: it stops and reports it
  to whoever asked (SKILL.md, §1 Check). Retrying helps once the link is resolvable.
- **Request incomplete.** The request does not name the book or who asked: it stops and reports
  this (G4). Retrying helps once the request names both.

## Not promised

- **Who asked is not verified.** The skill records who asked; it does not prove that an agent was
  in fact instructed by the owner.
- **Old paths keep working** is not promised: links from history entries and ADRs point at the old
  path after the move, by design.
- **Live documents** beyond the listed kinds (READMEs, plans, contracts, lexicon) are not named;
  whether `how-we-work.md` or `AGENTS.md` count is left to the reader.
- **Undoing an archive** (moving a book back) is not described.

## Limits

- One named book per request (SKILL.md, description); no other bound is stated.
