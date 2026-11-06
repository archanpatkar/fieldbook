---
name: fieldbook-manage
description: Keep a book, the record of one item of work. Use when work starts, a plan is written or redrawn, work is taken up, a decision is made, a piece is merged, landed, sent back or set aside, or a history entry is due.
metadata:
  suite: fieldbook
  version: "0.4.0"
---

# Book

A **book** is one item of work's brief and history, from proposed to landed. The repository holds
the rules: read its `how-we-work.md` (path in `AGENTS.md`) before the first move in a session, and
start every new file from its book templates. Only where it has none, use this skill's
`assets/books/`: the books index (`README.md`) and `templates/` (book, plan, history entry).

**Why:** a book is situational knowledge, put where anyone can pick the work up from it alone.
Templates are its scaffold: each heading asks one small question, so the record stays cheap
enough to keep. The full reasoning: "Why Fieldbook works this way", in `fieldbook-bootstrap`.

**The rung** (in `how-we-work.md`; none recorded: all apply) decides what a move may touch: below
rung 2, a decision is a history entry only and a word is an open question; below rung 3, merging
changes no contract.

## Find the book

- Read the books index. Work that belongs to a book uses it. Work spanning two belongs to the one
  whose Scope names it; the other gets a one-line history entry linking there.
- No book fits and the work is more than one small change: open one.
- **Where books live** is in `how-we-work.md`. If they are local only and you are not the
  coordinating session, write nothing: put the moves, decisions and history in your report.

## Every move ends the same way

A **history entry** (`history/<yyyy-mm-dd>-<slug>.md`, never numbered) and an updated **Where it
stands**, in the same change. A move without its entry is not done. The books index line repeats
the README's Status line; keep the two equal.

## Moves

### Open

- From the book template. The Why says what it needs **in its own words**; it never relies on an
  exploration.
- Status `Proposed by <who>, <date>`, `Taken up: not yet`; entry `<date>-proposed.md`; a line in
  the index under **Proposed**.
- Open questions numbered, each with a recommendation (the repository's "How we ask for judgment").

### Write a plan

- One file per independently landable piece: `plans/<intent-slug>.md`, named by intent.
- **Touches** is the allow-list. The listed packages' tests, fixtures and own configuration are
  implied; anything else changed goes under **Beyond Touches**, with a reason.
- **Acceptance** ends with the owner's judgement.
- A plan that grows is split; a changed goal is a new plan and the old one is set aside.

### Take up

Only the owner takes up work: plans, or a whole book that has none. Record which plans, in what
order, and what was explicitly left out. A book is taken up once any of its plans is.

### Offer parallel work

Whenever two or more plans could move at once, say so, so the owner always knows it is an option:
plans ready in this book or across books, whose Touches don't overlap (or can be split cleanly).

- Name the plans, why they are independent, and what running them side by side saves; recommend
  for or against (shared files, a plan that changes what another builds on).
- At rung 3: offer `fieldbook-parallel` (absent: worktrees from the working branch, one per plan).
- Below rung 3: say parallel streams come with rung 3, and that the bootstrap climbs there.
- An offer, never a start: the owner decides.

Example: "Refunds and the order-history page touch different packages; they could run in
parallel. Recommend yes."

### Record a decision

- Entry kind `decision`: the question, the answer, who decided. When the owner handed the decision
  back, say "decided under the owner's delegation" and report it to the owner.
- Update the plan or the Rules to match.
- Meets the three ADR tests, at rung 2 or above: use `fieldbook-decide` as well (absent: write
  the ADR as the repository's ADR README says).
- Settles a word, at rung 2 or above: `fieldbook-lexicon` (absent: write the entry in the lexicon
  README's format: meaning, don't say, example).

### Merge a piece

The piece's code and, at rung 3, its contract change together in the working branch.

- Plan Status, one line: `merged <date>` with a link to the entry.
- Plan **Changed:** contracts, ADRs, packages, Beyond Touches with reasons, what was not done.
- Entry **Evidence:** the commits, the commands run, the results in summary; for a bug, a test that
  failed before and passes after.
- Audit it before committing: `fieldbook-audit`; absent, check paths against Touches yourself.

### Land, send back, set aside, split

- **Landed** only by the owner's judgement: Status `landed <date>`; move the index line if the
  book as a whole changed state.
- **Sent back:** the owner's reason in the entry, verbatim where possible; the plan returns to
  taken up.
- **Set aside:** deferred (until what), declined (why) or moved (to which book). The plan file
  stays; its Status says which.
- **Split or join books:** an entry in each book, and a line in the index's "Splits and joins".

### Archive

Only on request; use `fieldbook-archive`. Absent: a final `archived` history entry naming who
asked, the book moved whole to `books/archive/<item>/`, both index lines updated.

## Writing

The repository's "How we write docs" applies. Use the lexicon's words; a new word is settled
first. Status lines are one line; narrative goes in history.
