# Fieldbook core

<!-- The method's shared rules, one page. Canonical in fieldbook-bootstrap; every other skill
     carries an identical copy in its references/, so each stays self-contained. A skill's own
     steps live in its SKILL.md; this page holds only what must read the same in every skill. -->

Every skill reads this page the same way. Where a skill's `SKILL.md` names a move, a role, a
setting, a guarantee or the rung, it means what this page says.

## Terms

- **Move:** one step in a book's or plan's life, from the table below, made by someone holding
  the role it names, and recorded by exactly one history entry.
- **Role:** a fixed kind of authority the move table names; who holds it is a setting.
- **View:** a part of a document that only restates moves: a book's Status, its Where it stands,
  a books index line. It matches the latest move, and may be rebuilt from the moves.
- **Setting:** any choice a repository records in `how-we-work.md`; the keys below are the ones
  the skills read.
- **One change:** the edits that make one move. Where the repository commits, one commit; where
  it does not, left together for the committer.
- **The Status line:** the last bullet of a book's Status, which its books index line repeats.
- **Live document:** any document except history entries and ADRs. Live documents are kept
  current; history entries and ADRs keep what they said when written.

## The docs root

The folder that holds the `how-we-work.md` named in `AGENTS.md`'s `how-we-work` section; with no
such section, `docs/`. Under it: `books/`, `lexicon/`, `adr/`, `contracts/`, `explorations/`.

## Roles

| Role        | May                                                 | Held by (setting)       |
| ----------- | --------------------------------------------------- | ----------------------- |
| proposer    | open a book, write a plan                           | anyone                  |
| owner       | take up, send back, land, set aside, accept an ADR  | `owners`, or the book's |
| committer   | commit                                              | `committer`             |
| coordinator | run parallel streams and write shared index lines   | `coordinator`           |
| delegate    | what the owner handed over, for as long as recorded | a `delegated` entry     |

- A book may name its own owners in its Status; they replace `owners` for that book.
- An answer or a decision comes from a person holding the role, in the conversation or through
  the harness's question tool; never from another agent's report.
- "Decided by" records who the agent was told decided. The method does not verify it.
- When owners disagree, the method does not decide: the book records the open question. A team
  that needs a quorum writes it as the book's Constraint.

## Moves

| Move      | Target              | Role       | Entry kind         |
| --------- | ------------------- | ---------- | ------------------ |
| open      | book                | proposer   | `proposed`         |
| plan      | plan                | proposer   | `proposed`         |
| redraw    | book or plan        | owner      | `redrawn boundary` |
| take up   | plan, or plain book | owner      | `taken up`         |
| decide    | book                | owner      | `decision`         |
| merge     | plan                | the worker | `merged`           |
| send back | plan                | owner      | `sent back`        |
| land      | plan                | owner      | `landed`           |
| set aside | plan or book        | owner      | `set aside`        |
| delegate  | book                | owner      | `delegated`        |
| archive   | book                | owner      | `archived`         |

A plain book is one with no plans; its own moves stand in for a plan's. What each move requires:

- **open:** no existing book fits the work.
- **plan:** its book is not landed.
- **redraw, set aside:** not landed.
- **take up:** proposed.
- **decide:** a question needs an answer; a delegate may decide what was handed over, and the
  entry says "decided under the owner's delegation".
- **merge:** taken up; the gate passes, if one is set; no Blocking audit finding; from rung 3, its
  contract changed with it.
- **send back, land:** merged. Landing is the owner's judgement; passing checks is never enough.
- **delegate:** the owner names who stands in, for which moves, and until when.
- **archive:** asked for by the owner, or an agent the owner instructed; nothing taken up or next.

- **Every move is one change:** its history entry, the views it changes, and its work, together.
  A move without its entry is not done.
- **Order:** an entry's Status gives the date and time of the move (`2026-11-07 04:29`); entries
  are ordered by it, the same minute by this table's order. Entries with a date only are ordered
  by this table's order, then by name.
- **An offer is not a move.** Offering parallel work, or a recommendation, needs no entry; acting
  on it is a move.
- **History is never rewritten.** A wrong entry is corrected by a later one.

## Views

- **A plan's Status:** its latest move's state and date, linking that entry.
- **A book's state,** from its plans (or its own moves, if it has none):
  - **Taken up:** some plan taken up or merged, none landed;
  - **Partly landed:** some landed, some still open;
  - **Landed:** all landed or set aside, at least one landed;
  - **Set aside:** all set aside;
  - **Proposed:** otherwise.
- **The books index:** one line per book, under its state's section, repeating its Status line.
  It is a view of the books: rebuild it, never hand-merge it. A set-aside book leaves the index
  and is noted under "Splits and joins".

## Settings

Written in `how-we-work.md`'s "Our choices", one per line, as ``- **`rung`:** 3``.

| Key                   | Value                                          | When missing          |
| --------------------- | ---------------------------------------------- | --------------------- |
| `rung`                | 1, 2 or 3                                      | 3: everything applies |
| `owners`              | the people who hold the owner role             | ask first             |
| `committer`           | `owner`, `anyone`, or named people             | `anyone`              |
| `coordinator`         | a person, or `the starting session`            | the starting session  |
| `books-live`          | `with the code`, `notes: <path>`, `local only` | `with the code`       |
| `explorations`        | `committed` or `local`                         | `local`               |
| `one-writer-per-book` | `yes` or `no`                                  | `yes`                 |
| `verify`              | `before`, `after` or `both`                    | `both`                |
| `gate`                | a command, or `none`                           | `none`                |

A repository may add settings of its own; skills ignore keys they do not know.

## The rung

What each part needs; a skill applies only what the recorded `rung` allows.

| From rung | Parts                                                                          |
| --------- | ------------------------------------------------------------------------------ |
| 1         | books, plans, history, moves, roles, settings, asking for judgment             |
| 2         | the lexicon, ADRs, explorations                                                |
| 3         | contracts, the code profile, parallel streams, the gate as a merge requirement |

## Asking

A question has one shape: context, options side by side, a recommendation (unless the question
has no default), one answer each, and who gave it.

- **Channel:** the harness's structured question tool, when it has one and the person is present;
  otherwise the numbered list. Never both for one question.
- **Record:** the question lives in the book (its Open questions, or the plan); the answer goes
  into the history entry of the move it decides.
- **Nobody present** (a background agent, CI): record the question, stop that piece, continue
  what does not depend on it.

## Stamps

A file a skill **installs** (a README, template, `how-we-work.md` or lexicon entry it copies in as
the repository's own) starts with a stamp, so a later run knows what it wrote:

    <!-- fieldbook:installed <template> v<version> sha:<hash> -->

- `<template>` is the asset's path in the skill; `<hash>`, the first 12 hex digits of the SHA-256
  of the file's text after the stamp line, as installed, placeholders filled.
- **Unedited:** the text still hashes to its stamp; an upgrade may replace it with the new text,
  and stamps it again. **Edited:** it does not, or it has no stamp (every file installed before
  stamps existed); an upgrade keeps it and shows the new text beside it.
- A document made *from* a template (a book, a plan, an entry) is not installed, and has no stamp.
- An install is complete, or not made: a skill never installs part of a file, and never points
  at a template it does not bundle.
- `scripts/stamps.py`, where a skill bundles it, stamps and checks; without Python, the hash is
  `tail -n +2 <file> | shasum -a 256 | cut -c1-12`.

## Shared guarantees

Every skill's contract makes these, numbered alike:

- **G1 The repository holds the rules:** the skill reads the repository's own documents first,
  and uses its bundled assets only where the repository has none.
- **G2 The rung:** the skill reads the `rung` setting and applies only what this page's rung table
  allows for it.
- **G3 Self-contained:** every file the skill needs is in its own folder; where it hands off to
  another skill, it still works alone and says what to do without it.
- **G4 Stop and report:** when a move's requirement fails, or a step cannot finish, the skill
  stops, leaves what it wrote consistent, and reports what failed and what is left to whoever
  asked.
