---
name: fieldbook-manage
description: Keep a book, the record of one item of work. Use when work starts, a plan is written or redrawn, work is taken up, a decision is made, a piece is merged, landed, sent back or set aside, or a history entry is due.
metadata:
  suite: fieldbook
  version: "0.5.0"
---

# Book

A **book** is one item of work's brief and history, from proposed to landed. The repository holds
the rules: read its `how-we-work.md` (path in `AGENTS.md`) before the first move in a session, and
start every new file from its book templates. Only where it has none, install this skill's
`assets/books/`: the books index (`README.md`) and `templates/` (book, plan, history entry),
stamped (core: Stamps).

**Why:** a book is situational knowledge, put where anyone can pick the work up from it alone.
Templates are its scaffold: each heading asks one small question, so the record stays cheap
enough to keep. The full reasoning, optional reading: `fieldbook-bootstrap/references/why.md`.

**Shared rules:** [`references/core.md`](references/core.md): the moves, roles, settings, the docs
root, the rung table, how to ask, and the shared guarantees G1–G4. Where this skill names one of
them, it means what the core says.

**The rung** (the `rung` setting; none recorded: 3) decides what a move may touch, by the core's
rung table: below rung 2, a decision is a history entry only and a word is an open question; below
rung 3, merging changes no contract and needs no gate.

## Find the book

- Read the books index. Work that belongs to a book uses it. Work spanning two belongs to the one
  whose Scope names it; the other gets a one-line history entry linking there.
- No book fits and the work is more than one small change: open one.
- **Where books live** is the `books-live` setting. If they are local only and you are not the
  coordinating session, write nothing: put the moves, decisions and history entries in your
  report. The coordinating session writes them; until it does, the move is not done.
- **Settings missing** (no `how-we-work.md`, or a key absent): use the core's defaults, and say so
  in the entry.

## Every move ends the same way

A **history entry** (`history/<yyyy-mm-dd>-<slug>.md`, never numbered) and an updated **Where it
stands**, in one change (core: Terms). A move without its entry is not done.

- **The entry's Status** gives the date and time of the move, `2026-11-07 04:29`, and its kind:
  the move's entry kind in the core's table.
- **Views follow the move:** the plan's Status, the book's Where it stands and its Status line,
  and the books index line, by the core's Views. The index line repeats the Status line.
- **History is never rewritten.** A wrong entry is corrected by a later one.
- **The books index is a view** (core: Views): each line rebuilt from its book's Status line,
  under its state's section. Never hand-merge it; on a conflict, rebuild it.
  `scripts/books_index.py <books folder>` rebuilds it where Python is available (`--check` reports
  without writing); otherwise rebuild it by the same rule, stated at the top of the script.
- **A move whose requirement fails** (core: Moves) is not made: stop and report what is missing
  (G4).

## Moves

### Open

- From the book template. The Why says what it needs **in its own words**; it never relies on an
  exploration.
- Status `Proposed by <who>, <date>`, `Taken up: not yet`; entry `<date>-proposed.md`, kind
  `proposed`; a line in the index under **Proposed**.
- Open questions numbered, each with a recommendation (the repository's "How we ask for judgment").

### Write a plan

- One file per independently landable piece: `plans/<intent-slug>.md`, named by intent.
- **Touches** is the allow-list. The listed packages' tests, fixtures and own configuration are
  implied; anything else changed goes under **Beyond Touches**, with a reason.
- **Acceptance** ends with the owner's judgement.
- A plan that grows is split; a changed goal is a new plan and the old one is set aside.
- The move is `plan`: entry kind `proposed`, naming the plan.

### Take up

Only the owner takes up work: plans, or a whole book that has none. Record which plans, in what
order, and what was explicitly left out: in the book's `Taken up:` Status line, and in the entry,
kind `taken up`. A book is taken up once any of its plans is; its index line moves from
**Proposed** to **Taken up**.

### Delegate

The owner hands a role over: who stands in, for which moves, until when. Entry kind `delegated`.
Moves the delegate makes say "under the owner's delegation" and are reported to the owner.

### Offer parallel work

Whenever two or more plans could move at once, say so, so the owner always knows it is an option:
plans ready in this book or across books, whose Touches don't overlap (or can be split cleanly).

- Name the plans, why they are independent, and what running them side by side saves; recommend
  for or against (shared files, a plan that changes what another builds on).
- At rung 3: offer `fieldbook-parallel` (absent: worktrees from the working branch, one per plan).
- Below rung 3: say parallel streams come with rung 3, and that the bootstrap climbs there.
- An offer, never a start: the owner decides. An offer is not a move and needs no entry; taking
  it up is.

Example: "Refunds and the order-history page touch different packages; they could run in
parallel. Recommend yes."

### Record a decision

- Entry kind `decision`: the question, the answer, who decided: who the agent was told decided,
  never another agent's report (core: Roles). When the owner handed the decision back, say
  "decided under the owner's delegation" and report it to the owner.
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
- **Merging requires no Blocking finding** and, if a gate is set, the gate passing. Either fails:
  the piece is not merged; report the findings (G4).
- **Committing** follows the `committer` setting. Where only the owner commits, leave the change,
  its entry written, for the owner.

### Land, send back, set aside, split

- **Landed** only by the owner's judgement: Status `landed <date>`; move the index line if the
  book's state changed (core: Views): to **Partly landed** while any of it is still open, to
  **Landed** once nothing is.
- **Sent back:** the owner's reason in the entry, verbatim where possible; the plan returns to
  taken up.
- **Set aside:** deferred (until what), declined (why) or moved (to which book). The plan file
  stays; its Status says which.
- **Split or join books:** an entry in each book, kind `redrawn boundary`, and a line in the index's
  "Splits and joins".

### Archive

Only on request; use `fieldbook-archive`. Absent: a final `archived` history entry naming who
asked, the book moved whole to `books/archive/<item>/`, both index lines updated.

## Writing

The repository's "How we write docs" applies. Use the lexicon's words; a new word is settled
first. Status lines are one line; narrative goes in history.
