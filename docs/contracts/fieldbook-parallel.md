# `fieldbook-parallel`

What [`fieldbook-parallel`](../../skills/fieldbook-parallel/SKILL.md) guarantees as merged: it runs
taken-up plans as parallel streams, in git worktrees or in a shared checkout, and merges them back
into the working branch one at a time. Book: [skill-contracts](../books/skill-contracts/).

Shared rules: the skill's [core](../../skills/fieldbook-parallel/references/core.md), identical in
every skill. Its terms, moves, roles and settings are the ones this contract uses.

## The model

- **Stream:** one or more taken-up plans, from one book or several, built by one agent: in its own
  worktree and branch, or, in a shared checkout, in the main checkout without committing. Example:
  stream `refunds` builds the refunds book's two plans.
- **Worktree:** in worktree mode, a git worktree per stream, made from the working branch in a
  folder git ignores. It sees only committed files.
- **Allow-list:** the files a stream may change: the union of its plans' Touches, with what they
  imply, less any files split away to another stream.
- **Working branch:** the branch the streams start from and merge back into. It and the main
  checkout stay the owner's.
- **Coordinator:** the agent running this skill. It prepares the streams, makes the worktrees,
  writes the briefs, writes the shared index lines, and merges each stream back.
- **Brief:** all a stream's agent has: the repository's stream brief template, or the skill's
  [`assets/stream-brief.md`](../../skills/fieldbook-parallel/assets/stream-brief.md).

## Guarantees

### Shared

- **G1 The repository holds the rules:** the skill reads the repository's own documents first,
  and uses its bundled assets only where the repository has none.
  - It reads `how-we-work.md` first for where books live, when to verify around merges, and the
    gate command (SKILL.md, opening); it fills its bundled brief only where the repository has no
    stream brief template (SKILL.md, §3 Brief each agent).
- **G2 The rung:** the skill reads the `rung` setting and applies only what the core's rung table
  allows for it.
  - Below rung 3 it stops and says so; with no gate it asks the owner before the first merge
    (SKILL.md, The rung).
- **G3 Self-contained:** every file the skill needs is in its own folder; where it hands off
  to another skill, it still works alone and says what to do without it.
  - Its one asset is `assets/stream-brief.md`. History entries use `fieldbook-manage` if
    installed, otherwise the repository's history-entry template (SKILL.md, §5 Merge back, step
    5); the brief audits with `fieldbook-audit` if installed, otherwise against the plan's Touches
    and the repository's rules (stream-brief.md, How).

### Its own

- **G4 Stop and report:** when a move's requirement fails, or a step cannot finish, the skill
  stops, leaves what it wrote consistent, and reports what failed and what is left to whoever
  asked.
  - A failed stream, a failing gate after a merge, or files changed outside an allow-list stop the
    merging, and are reported (SKILL.md, §5, last paragraph).
- **G5 User-invoked only:** the skill runs only when the user asks to run work in parallel or in
  streams (SKILL.md, frontmatter description).
- **G6 The owner keeps the main checkout:** in worktree mode, streams work in their own worktrees
  and branches; in a shared checkout, streams change only their allow-lists' files and never
  commit, and the committer commits (SKILL.md, §1 The mode).
- **G7 Briefs are in reach first:** in worktree mode, every book and plan a stream needs is
  committed on the working branch first; in a shared checkout, the stream reads the working tree;
  either way, what it needs from an exploration is written into the book first (SKILL.md, §1).
- **G8 Allow-lists from Touches:** each stream's allow-list is the union of its plans' Touches,
  with what they imply (SKILL.md, §1 Prepare).
- **G9 No unresolved overlap:** allow-lists are compared before starting; overlapping streams run
  in sequence, or the files are split and each brief says so. Preparation is not done while an
  overlap is unresolved (SKILL.md, §1 Prepare, "Done when").
- **G10 Shared indexes stay with the coordinator:** the books, lexicon and ADR indexes are written
  only by the coordinator, at merge, from the lines streams report (SKILL.md, §1 Prepare; §5 Merge
  back, step 4).
- **G11 Worktrees from the working branch:** one per stream, made by hand from the working branch
  in a folder git ignores; an agent's built-in worktree option is checked, and replaced by the
  hand-made one when it branches from elsewhere (SKILL.md, §2 Make the worktrees).
  - Worktree mode only (SKILL.md, §2).
- **G12 A complete brief:** every line of the brief is filled ("none" rather than left out). It
  names the absolute worktree path, the book and plans in build order, the allow-list and files
  split away, and the rules for commits, Beyond Touches, questions, pausing and the report
  (SKILL.md, §3 Brief each agent; stream-brief.md).
- **G13 Books line by where books live:** committed with the code, the stream updates its books
  in the worktree; a separate notes repository, a paired notes worktree merged back separately, or
  the local rule; local only, the stream writes no book and the coordinator writes what it reports
  (SKILL.md, §3 Brief each agent).
- **G14 Stream rules in the brief:** one commit per finished piece, audited first; a question for
  the owner is recorded in the plan, that piece stopped and independent pieces continued; a pause
  is a `wip: <what is left>` commit a resumed stream starts from; work beyond Touches is listed
  with a reason, never changed silently (SKILL.md, §3; stream-brief.md, How).
  - A stream never asks through a tool, since nobody is present: it records the question in the
    plan and stops that piece (stream brief, Questions for the owner).
- **G15 Mid-stream decisions reach the stream:** an owner decision is a `decision` history entry,
  committed on the stream's branch or on the working branch merged into it (SKILL.md, §4 While
  streams run).
- **G16 Current before merge:** when the working branch has moved, it is merged into the stream
  before the stream merges back (SKILL.md, §4 While streams run).
- **G17 One at a time, on the owner's go-ahead:** streams merge back singly, each only with the
  owner's go-ahead (SKILL.md, §5 Merge back).
- **G18 Verification as recorded:** the gate runs before (in the stream, after merging the working
  branch in), after (on the working branch), or both, as `how-we-work.md` chose. A failure after
  a merge is fixed before the next stream merges (SKILL.md, §5 Merge back, steps 1 and 3).
- **G19 Merged plans are recorded:** each merged plan gets Status `merged <date>` and its history
  entry (SKILL.md, §5 Merge back, step 5).
- **G20 Worktrees are removed:** a stream's worktree is removed once its branch is merged
  (SKILL.md, §5 Merge back, step 6).
- **G21 Every stream accounted for:** the run is done only when every stream is merged with the
  chosen verification passing, or reported with why not, and every merged plan has its history
  entry (SKILL.md, §5 Merge back, "Done when").
- **G22 The mode follows the settings:** worktrees when streams may commit; a shared checkout
  when only the owner commits, with allow-lists that do not overlap at all and a review of each
  stream's diff in place of a git merge (SKILL.md, §1 The mode; §5).
- **G23 Settings by key:** the skill reads `books-live`, `committer`, `coordinator`, `verify` and
  `gate`, taking the core's default for any missing (SKILL.md, opening).
- **G24 A history entry has a template:** without `fieldbook-manage`, a merged plan's entry starts
  from the repository's history-entry template, else from the bundled one (SKILL.md, §5 step 5).
- **G25 Branches are deleted only with permission:** a stream's branch is deleted only with the
  owner's permission, never at the coordinator's own discretion; an unmerged branch is kept and
  reported (SKILL.md, §5 Merge back, step 7).
- **G26 The description names both modes:** git worktrees or a shared checkout, as the
  `committer` setting chooses (SKILL.md, frontmatter description; §1 The mode).

## Failures

- **Rung below 3:** the skill stops and says so; the bootstrap climbs to rung 3. Retrying helps
  only after the climb (SKILL.md, "The rung").
- **Unresolved overlap:** preparation is not done; the streams run in sequence or the files are
  split before any starts (SKILL.md, §1).
- **Built-in worktree on the wrong base:** not used; the worktree is made by hand (SKILL.md, §2).
- **A stream's question for the owner:** that piece stops and the question is recorded in its plan;
  independent pieces continue (SKILL.md, §3).
- **A stream told to stop, or unable to finish:** it commits `wip: <what is left>` and reports; a
  resumed stream starts there (stream-brief.md, How).
- **No go-ahead from the owner:** the stream is not merged (SKILL.md, §5).
- **Gate fails after a merge:** fixed on the working branch before the next stream merges
  (SKILL.md, §5, step 3).
- **A stream that cannot merge:** reported with why not (SKILL.md, §5, "Done when").

## Not promised

- **All three shared guarantees are made;** none is absent.
- **One writer per book** is only recommended: two streams on one book may both edit it, so long as
  not the same file (SKILL.md, §1).
- **Enforcement:** nothing checks that a stream stays within its allow-list or follows its brief;
  the brief and the audit are the only means.
- **No rung recorded:** the skill proceeds, and does not say what it does when no verify choice or
  gate command is recorded either.
- **The worktrees folder:** its name and place are not fixed, only that git ignores it.

## Limits

- **Two modes only:** git worktrees, one worktree and branch per stream, or a shared checkout in
  which no stream commits (SKILL.md, description, §1 The mode and §2).
- **Committed state only:** a stream sees only what is committed on the working branch when its
  worktree is made, plus what is merged or committed into its branch later (SKILL.md, §1, §4).
- **Serial merge-back:** however many streams run, they merge back one at a time (SKILL.md, §5).
- **Rung 3 and up** (SKILL.md, "The rung").
