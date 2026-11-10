# Script tests

## Status

- Proposed by Archan Patkar, 2026-11-10
- Taken up: 2026-11-10, [test-the-scripts](plans/test-the-scripts.md)
- Landed 2026-11-10

## Scope

- **In:** tests for `scripts/check.py` and the two bundled scripts, `books_index.py` and
  `stamps.py`; the gate running them
- **Out:** new behaviour in any script

## Depends on

- ADRs: [the suite ships scripts](../../adr/2026-11-07-the-suite-ships-scripts.md)
- Contracts: none
- Books: [gate-check](../gate-check/), [method-core](../method-core/),
  [install-stamps](../install-stamps/)

## Done means

- every rule a script states has a test
- the gate fails when a test fails
- the owner's judgement

## Why

The code profile now covers the scripts, and its "complexity needs coverage" finds three scripts
with no tests. Each was checked by hand on scratch copies when written; tests make those checks
repeatable, before six streams change the skills around them.

## Where it stands

**Landed**

- [Test the scripts](plans/test-the-scripts.md) — 2026-11-10

**Merged**

- none

**Taken up**

- none

**Next**

- none

**Set aside**

- none

## Rules

1. Python standard library only: `unittest`, `tempfile`.
2. No test touches the repository's own files.

## Constraints

- The owner commits.

## Open questions

- none

## History

Dated entries in `history/`, one file each: `history/<yyyy-mm-dd>-<slug>.md`. "Where it stands"
summarises; the history says what happened and why.
