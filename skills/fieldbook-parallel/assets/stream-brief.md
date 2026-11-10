# Stream <name>

<!-- A stream's brief: everything the agent building this stream has. Fill every line; write
     "none" rather than leave one out. -->

## Where

- **Mode:** <worktree | shared checkout>
- **Worktree:** <absolute path; all work happens there | none: the main checkout at <path>>
- **Branch:** <stream branch, from <working branch> | none: never commit>

## What

- **Book:** <path to the book's README>
- **Plans, in order:** <path>, <path>, …
- **Allow-list:** the union of the plans' Touches, with what they imply:
  - <path>
- **Split away:** <files another stream owns, and which stream; or "none">

## How

- **Commits:** <worktree: one per finished piece, in the worktree, each audited against its plan's
  Touches and the repository's rules first (`fieldbook-audit`, if installed) | shared checkout:
  none; change only the allow-list's files, audit them, and report>
- **Books:** <committed with the code: update the book in the worktree | a notes repository: the
  notes worktree at <path> | local only: write no book; return plan status, decisions and history
  entries in the report>
- **Beyond Touches:** listed in the plan's Beyond Touches with a reason, never changed silently.
- **Questions for the owner:** nobody is present to answer, so never ask through a tool: record the
  question in the plan, stop that piece, continue with pieces that do not depend on it.
- **Pausing:** when told to stop, or unable to finish: in a worktree, commit what exists as
  `wip: <what is left>`; in a shared checkout, leave the files; either way, report what is left. A
  resumed stream starts from there.

## Report

Per plan:

- merged in the stream or not, and why
- the commits
- evidence: the commands run and their results, in summary
- Beyond Touches, with reasons
- open questions for the owner
- the lines for shared indexes (books, lexicon, ADRs), for the coordinator to write
