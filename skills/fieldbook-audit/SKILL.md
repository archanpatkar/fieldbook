---
name: fieldbook-audit
description: Audit a change against the repository's method before it is committed, merged or reported done. Use on a working-tree diff, a commit range or a stream's branch.
metadata:
  suite: fieldbook
  version: "0.5.1"
---

# Audit

Check one change against the repository's rules and report every finding. The audit reads; it
fixes only what the caller asked it to fix.

**Why:** the rules only teach if they hold; an audit catches drift while it is one change wide, not
months later. Each finding states the rule in the repository's words, so it teaches as it reports.
The full reasoning, optional reading: `fieldbook-bootstrap/references/why.md`.

**Shared rules:** [`references/core.md`](references/core.md): the moves, roles, settings, the docs
root, the rung table, how to ask, and the shared guarantees G1–G4. Where this skill names one of
them, it means what the core says.

## 1. Scope

- **What:** the working tree's diff, a commit range, or a branch against the branch it came from.
- **Which plans:** from the caller, or the book whose plans name the changed paths. A change with
  no plan is a finding only when it is more than one small fix: one concern, readable in one
  sitting, changing no rule, contract or ADR.
- **Read** the repository's rules, which win over the checks below: `AGENTS.md`, `how-we-work.md`,
  the plans, the book's Rules and Constraints, the contracts and ADRs the change touches, and the
  lexicon (core: the docs root), which group D checks names against.

- **The rung** (the `rung` setting; the core's rung table): a check of a part the rung does not
  include is not applicable. From rung 2: B1 (explorations), C3–C4 (ADRs) and D (the lexicon).
  From rung 3: C1–C2 (contracts) and F (code). The rung wins: below rung 3, F is not applicable
  even where `AGENTS.md` has "How we write code". No rung recorded: 3, all apply.

**Done when** every changed path is attributed to a plan, or listed as unattributed.

## 2. Check

Each check yields **pass**, **finding** (path and line) or **not applicable** (why). A blank check
is not done. Checks that a script can do, do by script when the repository has one.

**A. Touches**

1. Every changed path is in its plan's Touches, or implied by it (the listed packages' tests,
   fixtures, own configuration).
2. Any other changed path is under the plan's Beyond Touches, with a reason.
3. Paths the Constraints put off-limits are untouched.

**B. Documents**

1. No committed document outside explorations (core: the docs root) links into an exploration.
2. Every accepted ADR's diff changes only its status line.
3. Every changed plan Status or "Where it stands" has a history entry in the same change, and they
   agree; the books index line matches the book's Status line (core: Terms).
4. Plans: Status one line; Acceptance ends with the owner's judgement; Changed filled once merged.
5. History entries: dated file name; Evidence names commits and commands.
6. Relative links in changed documents resolve.

**C. Contracts and ADRs**

1. A changed contract describes only what is in this change or already merged.
2. Code whose guarantees changed has its contract changed in the same change.
3. No accepted ADR is contradicted without being named and superseded (or a superseding ADR
   proposed).
4. New ADRs: dated name, unique slug that day, status set, the three tests met, index line added.

**D. Lexicon**

1. Domain words in new identifiers, failure codes, test names and headings are lexicon terms, and
   none is a _Don't say_ word.
2. A new concept has an entry with its example, or an open question saying it needs one.

**E. Docs style:** the repository's "How we write docs". Where the repository has none, E is not
applicable.

**F. Code:** from rung 3, and only if `AGENTS.md` has "How we write code". Check the changed code
against each heuristic there. Where the change sets one aside, it says why (commit, plan's Changed,
or comment).

## 3. Report

- **Blocking:** beyond Touches without a reason; an accepted ADR's text edited; a contract ahead
  of the code; a committed link into an exploration; a contradicted ADR not flagged; a move without
  its history entry; a path the Constraints put off-limits touched (A3).
- **For the owner:** beyond Touches with a reason; an undeclared term; a heuristic set aside with
  its reason.
- **Nits:** docs style, naming.

Any finding not named in a tier above is For the owner.

A Blocking finding stops a merge: merging requires none (core: Moves). If the audit itself cannot
finish (the change does not resolve, a rule cannot be read), stop and report why (G4).

Lead with blocking findings. For each: the rule, in the repository's words, and the smallest change
that resolves it.
