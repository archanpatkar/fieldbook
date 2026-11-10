# fieldbook-manage

The skill that keeps a **book**, the record of one item of work, through its moves from proposed
to landed. Book: [skill-contracts](../books/skill-contracts/). ADRs: none. Source:
[SKILL.md](../../skills/fieldbook-manage/SKILL.md).

Shared rules: the skill's [core](../../skills/fieldbook-manage/references/core.md), identical in
every skill. Its terms, moves, roles and settings are the ones this contract uses.

## The model

- **Book:** a folder under the repository's books folder, one per item of work. Its `README.md`
  holds Status, Scope, Depends on, Done means, Why, Where it stands, Rules, Constraints and Open
  questions ([book template](../../skills/fieldbook-manage/assets/books/templates/book.md)).
- **Plan:** `plans/<intent-slug>.md`, one independently landable piece, named by intent. Its
  **Touches** is the allow-list
  ([plan template](../../skills/fieldbook-manage/assets/books/templates/plan.md)).
- **History entry:** `history/<yyyy-mm-dd>-<slug>.md`, one event, never numbered
  ([history entry template](../../skills/fieldbook-manage/assets/books/templates/history-entry.md)).
- **Books index:** `README.md` in the books folder, one line per book under its state
  ([index](../../skills/fieldbook-manage/assets/books/README.md)).
- **States** of a book, as index sections: Proposed, Taken up, Partly landed, Landed, Archived.
  A plan is proposed, taken up, merged, landed or set aside.
- **Moves:** open, write a plan, take up, offer parallel work, record a decision, merge a piece,
  land, send back, set aside, split or join, archive.

```
proposed ──take up──► taken up ──merge──► merged ──land──► landed ──archive──► archived
                          ▲                  │
                          └────send back─────┘
```

Example: opening a book writes its `README.md` with Status `Proposed by Ana, 2026-11-07` and
`Taken up: not yet`, the entry `history/2026-11-07-proposed.md`, and a line under **Proposed**.

## Guarantees

- **G1 The repository holds the rules:** the skill reads the repository's own documents first,
  and uses its bundled assets only where the repository has none.
  (SKILL.md, opening: read `how-we-work.md` first, start from the repository's book templates,
  `assets/books/` only where it has none.)
- **G2 The rung:** the skill reads the `rung` setting and applies only what the core's rung table
  allows for it.
  - Below rung 2 a decision is an entry only and a word an open question; below rung 3 a merge
    changes no contract and needs no gate (SKILL.md, The rung).
- **G3 Self-contained:** every file the skill needs is in its own folder; where it hands off
  to another skill, it still works alone and says what to do without it.
  (Assets under `assets/books/`; each hand-off has an "absent:" fallback: `fieldbook-parallel`,
  `fieldbook-decide`, `fieldbook-lexicon`, `fieldbook-audit`, `fieldbook-archive`.)
- **G4 Stop and report:** when a move's requirement fails, or a step cannot finish, the skill
  stops, leaves what it wrote consistent, and reports what failed and what is left to whoever
  asked.
  - A move whose requirement fails is not made; a merge with a Blocking finding or a failing gate
    is not merged; each is reported (SKILL.md, "Every move ends the same way"; Merge a piece).
- **G5 Every move ends with its entry:** a history entry and an updated **Where it stands**, in
  the same change; a move without its entry is not done. Entry files are dated, never numbered.
  (SKILL.md, Every move ends the same way.)
- **G6 The index repeats the Status:** the books index line repeats the book README's Status
  line, and the two are kept equal. (SKILL.md, Every move ends the same way.)
- **G7 One book per piece of work:** work that belongs to a book uses it; work spanning two
  belongs to the one whose Scope names it, and the other gets a one-line entry linking there; a
  new book is opened only when none fits and the work is more than one small change.
  (SKILL.md, Find the book.)
- **G8 Local books, one writer:** where books are local only, a session that is not the
  coordinating one writes nothing and puts its moves, decisions and history in its report.
  (SKILL.md, Find the book.)
  - The coordinating session writes what the report carries; until it does, the move is not
    done (SKILL.md, Find the book).
- **G9 A new book stands alone:** it starts from the book template, its Why says what it needs
  in its own words without relying on an exploration, its Status is `Proposed by <who>, <date>`
  with `Taken up: not yet`, its first entry is `<date>-proposed.md`, it gets an index line under
  **Proposed**, and its open questions are numbered, each with a recommendation.
  (SKILL.md, Moves › Open.)
- **G10 Plans are bounded:** one file per independently landable piece, named by intent;
  Touches is the allow-list, and anything else changed goes under **Beyond Touches** with a
  reason; Acceptance ends with the owner's judgement; a plan that grows is split, and a changed
  goal is a new plan with the old one set aside. (SKILL.md, Moves › Write a plan.)
- **G11 Only the owner takes up:** plans, or a whole book with none, are taken up by the owner
  only; the move records which plans, in what order, and what was left out; the index line
  moves from **Proposed** to **Taken up** once any plan is taken up. (SKILL.md, Moves › Take
  up.)
- **G12 Parallel work is offered, never started:** whenever two or more plans with
  non-overlapping Touches could move at once, the skill names them, why they are independent,
  what running them side by side saves, and recommends for or against; the owner decides.
  (SKILL.md, Moves › Offer parallel work.)
- **G13 Decisions are recorded with who decided:** an entry of kind `decision` with the
  question, the answer and who decided; a decision made under the owner's delegation says so
  and is reported to the owner; the plan or the Rules are updated to match.
  (SKILL.md, Moves › Record a decision.)
  - Who decided is who the agent was told decided, never another agent's report (SKILL.md,
    Record a decision; core: Roles).
- **G14 A merge carries its evidence:** the plan's Status becomes `merged <date>` linking the
  entry; the plan's **Changed** lists contracts, ADRs, packages, Beyond Touches with reasons and
  what was not done; the entry's **Evidence** lists commits, commands and results, and for a
  bug a test that failed before and passes after; the change is audited before committing.
  (SKILL.md, Moves › Merge a piece.)
- **G15 Only the owner lands:** a piece is landed only by the owner's judgement; the index
  line moves to **Partly landed** while any of the book is open and to **Landed** once nothing
  is. (SKILL.md, Moves › Land, send back, set aside, split.)
- **G16 Nothing is lost on the way back:** a sent-back plan records the owner's reason,
  verbatim where possible, and returns to taken up; a set-aside plan file stays, its Status
  saying deferred (until what), declined (why) or moved (to which book); a split or join gets
  an entry in each book and a line in the index's "Splits and joins".
  (SKILL.md, Moves › Land, send back, set aside, split.)
- **G17 Archive only on request:** a book is archived only when asked, through
  `fieldbook-archive` or, absent it, with a final `archived` entry naming who asked, the book
  moved whole to `books/archive/<item>/`, and both index lines updated.
  (SKILL.md, Moves › Archive.)
- **G18 Entries carry the move:** each entry's Status gives the move's date and time and its
  entry kind from the core's table; split and join are `redrawn boundary` (SKILL.md, "Every move
  ends the same way"; Land, send back, set aside, split).
- **G19 History is never rewritten:** a wrong entry is corrected by a later one (SKILL.md, "Every
  move ends the same way").
- **G20 Delegation is recorded:** the owner hands a role over by a `delegated` entry naming who,
  which moves and until when; the delegate's moves say so and are reported (SKILL.md, Delegate).
- **G21 Merging requires a clean audit:** no Blocking finding and, if a gate is set, the gate
  passing; otherwise the piece is not merged (SKILL.md, Merge a piece).
- **G22 An offer is not a move:** offering parallel work needs no entry; taking it up does
  (SKILL.md, Offer parallel work).
- **G23 Committing follows the committer:** where only the owner commits, the change is left, its
  entry written, for the owner (SKILL.md, Merge a piece).
- **G24 Missing settings take defaults:** with no `how-we-work.md`, or a key absent, the core's
  defaults apply, and the entry says so (SKILL.md, Find the book).
- **G25 The books index is a view:** each line is rebuilt from its book's Status line, under its
  state's section, and never hand-merged; the bundled script rebuilds it where Python is available,
  and the rule is followed by hand otherwise (SKILL.md, "Every move ends the same way";
  `scripts/books_index.py`).
- **G26 Installs are stamped:** where it installs the books index or templates, each starts with a
  stamp naming its template, the version and a hash of it as installed (core: Stamps) (SKILL.md,
  opening).

## Failures

The skill has no error codes; these are the outcomes where it stops short of a move or declines.

- **Not the coordinating session, books local only:** writes nothing to the books; reports the
  moves, decisions and history instead (G8). Retrying from the coordinating session helps.
- **Take up or land without the owner:** not done by the skill; only the owner takes up and
  lands (G11, G15).
- **Parallel work possible:** offered, never started; the owner decides (G12). Below rung 3 the
  offer says parallel streams come with rung 3 and that the bootstrap climbs there.
- **Archive not requested:** not done (G17).
- **Move without its entry:** the move is not done until the entry and Where it stands are
  written in the same change (G5).
- **Below the needed rung:** a decision is recorded as a history entry only, a contested word as
  an open question, and a merge changes no contract (G2). Climbing the rung is what helps.

## Not promised

- **All three shared guarantees are made;** none is absent.
- **History is not declared immutable:** the README says entries are never rewritten; the
  skill's text does not say so.
- **No check of who the owner is:** the skill states that only the owner takes up and lands, not
  how that is verified.
- **No commit:** the skill audits before committing but does not say who commits.
- **No outcome for a failed audit:** Merge a piece says to audit, not what happens when the audit
  finds a problem.
- **The ADR and lexicon entries themselves:** owned by `fieldbook-decide` and
  `fieldbook-lexicon`; this skill only calls them or falls back to the repository's README format.

## Limits

- **Markdown only:** nothing enforces the guarantees but the agent following the text; the index
  and Status lines are kept equal by hand.
- **Status lines are one line;** narrative goes in history (SKILL.md, Writing).
- **Plan size:** no numeric bound; a plan that grows is split, by judgement.
- **Version:** stated for `fieldbook-manage` 0.4.1.
