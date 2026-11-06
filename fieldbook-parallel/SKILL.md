---
name: fieldbook-parallel
description: Run taken-up plans as parallel streams in git worktrees and merge them back into the working branch. Use only when the user asks to run work in parallel or in streams.
metadata:
  suite: fieldbook
  version: "0.4.0"
---

# Parallel streams

A **stream** is one or more taken-up plans built by an agent in its own worktree and branch, from
one book or several. You coordinate: the main checkout and the working branch stay the owner's, and
streams merge back one at a time.

The repository holds the rules: read `how-we-work.md` first for three things the bootstrap
recorded: **where books live**, **when to verify around merges** (before, after, or both), and
**the gate command**.

**Why:** a stream's agent has only its brief and the committed repository, so the repository must
teach everything the work needs; that is what makes parallel work safe. Allow-lists and one writer
per book keep streams from colliding. The full reasoning: "Why Fieldbook works this way", in
`fieldbook-bootstrap`.

**The rung:** parallel streams are rung 3. If `how-we-work.md` records a lower rung, stop and say
so: the bootstrap climbs to rung 3 and records the verify choice and the gate command. No rung
recorded: proceed.

## 1. Prepare

- **The briefs are committed.** A worktree sees only committed files. Every book and plan a stream
  needs is committed on the working branch first; anything it needs from an exploration is written
  into the book first.
- **Allow-lists:** each stream's allow-list is the union of its plans' Touches, with what they
  imply.
- **Overlaps:** compare the allow-lists before starting. Where two overlap, either run those
  streams in sequence, or split the files between them and say so in each brief.
- **Shared indexes** (the books index, the lexicon index, the ADR index) are yours: streams report
  the lines; you write them at merge.
- **One writer per book** is recommended: two streams on one book should not edit the same file.

**Done when** each stream has a name, its plans, an allow-list, and no unresolved overlap.

## 2. Make the worktrees

By hand, from the working branch, one per stream, in a folder git ignores:

    git worktree add -b <stream> <worktrees-folder>/<stream> <working-branch>

An agent's built-in worktree option may branch from the default branch instead; check, and make it
by hand when it does.

## 3. Brief each agent

The brief is all it has. Start from the repository's stream brief template if it has one;
otherwise fill `assets/stream-brief.md`, every line. It names:

- the absolute worktree path, the book and plans in build order, the allow-list and any files split
  away from it;
- **commits:** one per finished piece, audited before committing; **pausing** at a
  `wip: <what is left>` commit, from which a resumed stream starts;
- **beyond Touches** listed with a reason; **questions for the owner** recorded in the plan, that
  piece stopped, independent pieces continued;
- **the report:** per plan, merged or not, commits, evidence, open questions, index lines for you.

**Where books live** decides the "books" line:

- **Committed with the code:** the stream updates its books in the worktree.
- **A separate notes repository:** a paired notes worktree, merged back separately; or the local
  rule.
- **Local only:** the stream writes no book. It returns plan status, decisions and history entries
  in its report; you write them.

## 4. While streams run

- **An owner decision mid-stream:** a `decision` history entry, committed where the stream will see
  it (its branch, or the working branch merged into it).
- **The working branch moves:** merge it into the stream before the stream merges back.

## 5. Merge back

One stream at a time, with the owner's go-ahead.

1. **Before**, if chosen: in the stream, merge the working branch in and run the gate command.
2. In the main checkout, merge the stream into the working branch.
3. **After**, if chosen: run the gate command on the working branch. A failure is fixed before the
   next stream merges.
4. Write the shared index lines the stream reported.
5. Each merged plan: Status `merged <date>` and its history entry (`fieldbook-manage`, if
   installed; otherwise from the repository's history-entry template).
6. Remove the worktree once its branch is merged.

**Done when** every stream is merged with the chosen verification passing, or reported with why
not, and every merged plan has its history entry.
