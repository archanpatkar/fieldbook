---
name: fieldbook-parallel
description: Run taken-up plans as parallel streams, in git worktrees or in a shared checkout as the committer setting chooses, and merge them back into the working branch. Use only when the user asks to run work in parallel or in streams.
metadata:
  suite: fieldbook
  version: "0.5.1"
---

# Parallel streams

A **stream** is one or more taken-up plans built by an agent in its own worktree and branch, from
one book or several. You coordinate: the main checkout and the working branch stay the owner's, and
streams merge back one at a time.

The repository holds the rules: read `how-we-work.md` first for the settings the streams depend on
(core: Settings): `books-live`, `committer`, `coordinator`, `verify` and `gate`. A missing one takes
the core's default.

**Why:** a stream's agent has only its brief and the committed repository, so the repository must
teach everything the work needs; that is what makes parallel work safe. Allow-lists and one writer
per book keep streams from colliding. The full reasoning, optional reading:
`fieldbook-bootstrap/references/why.md`.

**Shared rules:** [`references/core.md`](references/core.md): the moves, roles, settings, the docs
root, the rung table, how to ask, and the shared guarantees G1–G4. Where this skill names one of
them, it means what the core says.

**The rung:** parallel streams are rung 3 (core: The rung). If the `rung` setting is lower, stop
and say so: the bootstrap climbs to rung 3 and records `verify`, `gate` and `coordinator`. No rung
recorded: the core's default, 3; `verify` defaults to both. With `gate` missing or `none`, there is
nothing to verify with: ask the owner for the command, or for a go-ahead without one, before the
first merge (G4).

## 1. Prepare

- **The mode,** from the `committer` setting:
  - **Worktrees,** when streams may commit (`committer` is `anyone`, or names the coordinator):
    one worktree and branch per stream, as below.
  - **A shared checkout,** when only the owner commits: every stream works in the main checkout
    and never commits; allow-lists must not overlap at all, not even split; the coordinator
    reviews each stream's diff and the committer commits.
- **The briefs are in reach.** A worktree sees only committed files: in worktree mode, every book
  and plan a stream needs is committed on the working branch first. In a shared checkout, the
  stream reads the working tree. Either way, anything it needs from an exploration is written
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

Worktree mode only. By hand, from the working branch, one per stream, in a folder git ignores:

    git worktree add -b <stream> <worktrees-folder>/<stream> <working-branch>

An agent's built-in worktree option may branch from the default branch instead; check, and make it
by hand when it does.

## 3. Brief each agent

The brief is all it has. Start from the repository's stream brief template if it has one;
otherwise fill `assets/stream-brief.md`, every line. It names:

- the absolute worktree path, the book and plans in build order, the allow-list and any files split
  away from it;
- **commits:** in worktree mode, one per finished piece, audited before committing, and **pausing**
  at a `wip: <what is left>` commit, from which a resumed stream starts; in a shared checkout, no
  commits: the stream leaves its files and reports;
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

One stream at a time, with the owner's go-ahead. In a shared checkout, "merge" is a review: check
the stream's changed files against its allow-list, run the gate if one is set, and leave the
change for the committer.

1. **Before**, if chosen: in the stream, merge the working branch in and run the gate command.
2. In the main checkout, merge the stream into the working branch.
3. **After**, if chosen: run the gate command on the working branch. A failure is fixed before the
   next stream merges.
4. Write the shared index lines the stream reported.
5. Each merged plan: Status `merged <date>` and its history entry (`fieldbook-manage`, if
   installed; otherwise from the repository's history-entry template, else from
   `assets/books/templates/history-entry.md`).
6. Remove the worktree once its branch is merged.
7. **The stream's branch** is deleted only with the owner's permission, never at your own
   discretion. An unmerged branch is kept, and reported.

**Done when** every stream is merged with the chosen verification passing, or reported with why
not, and every merged plan has its history entry.

If a stream fails, its gate fails after a merge, or a stream changed files outside its allow-list,
stop merging and report which stream, what failed and what is left (G4).
