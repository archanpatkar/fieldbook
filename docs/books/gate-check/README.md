# Gate check

## Status

- Proposed by Archan Patkar, 2026-11-07
- Taken up: 2026-11-07, [write-the-check-script](plans/write-the-check-script.md)
- Landed 2026-11-07

## Scope

- **In:**
  - `scripts/check.py`, the gate: one command that says whether the suite and its docs hold
    together
  - its first four checks: relative links, template copies, one version, no placeholders
- **Out:**
  - checks of the skills' behaviour: that is what the contracts state, in
    [skill-contracts](../skill-contracts/)
  - CI: the owner runs the gate; wiring it into CI is its own book

## Depends on

- ADRs: none
- Contracts: none
- Books: [how we work](../how-we-work/), whose rung 3 needs a gate

## Done means

- `python3 -I scripts/check.py` exits 0 on this repository, and 1 with one line per finding when a check
  fails
- each check is shown to catch a break
- the owner's judgement

## Why

From rung 3, a piece is merged only when the gate passes, and this repository had none. Every
check it now runs was done by hand while setting up the method: links after moving the skills,
template copies after adding the Taken up section, version strings for 0.4.1. A script makes them
the same every time, for every stream.

## Where it stands

**Landed**

- [Write the check script](plans/write-the-check-script.md) — 2026-11-07

**Merged**

- none

**Taken up**

- none

**Next**

- none

**Set aside**

- none

## Rules

1. The gate uses only the Python standard library; nothing to install.
2. One line per finding, naming the file; exit 1 on any finding, 0 on none.
3. Local explorations, `.agents/` and `.claude/` are never checked: they are not committed.
4. A template shipped by two skills is listed in `COPIES`; the copies stay identical.

## Constraints

- The owner commits.
- No new dependencies.

## Open questions

1. Run the gate in CI? — Recommend later, as its own book, once the repository has a remote.

## History

Dated entries in `history/`, one file each: `history/<yyyy-mm-dd>-<slug>.md`. "Where it stands"
summarises; the history says what happened and why.
