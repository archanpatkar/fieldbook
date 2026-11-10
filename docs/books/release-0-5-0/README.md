# Release 0.5.0

## Status

- Proposed by Archan Patkar, 2026-11-10
- Taken up: 2026-11-10, [bump-to-0-5-0](plans/bump-to-0-5-0.md)
- Landed 2026-11-10

## Scope

- **In:** the suite's version, in every `SKILL.md`, the section markers and the README; the
  README's Layout
- **Out:** this repository's upgrade, in the [how we work](../how-we-work/) book

## Depends on

- ADRs: the six of [method-core](../method-core/), all accepted
- Contracts: none
- Books: [method-core](../method-core/), [install-stamps](../install-stamps/)

## Done means

- every version string the suite carries reads 0.5.0
- a bootstrap rerun here upgrades this repository and keeps its edits
- the owner's judgement

## Why

0.5.0 carries what [method-core](../method-core/) and [install-stamps](../install-stamps/) landed:
the core page in every skill, roles and named settings, moves ordered by time, asking through the
harness, the books index as a view, the suite's first scripts, and stamps on installed files. A
minor release: it adds a mode and changes rules of how we work, each by an accepted ADR.

## Where it stands

**Landed**

- [Bump to 0.5.0](plans/bump-to-0-5-0.md) — 2026-11-10

**Merged**

- none

**Taken up**

- none

**Next**

- none

**Set aside**

- none

## Rules

1. One version for the suite: every `SKILL.md` and every marker change together.
2. History entries and installed docs keep the version they were written under.

## Constraints

- The owner commits, and tags the release if tags are wanted.

## Open questions

- none

## History

Dated entries in `history/`, one file each: `history/<yyyy-mm-dd>-<slug>.md`. "Where it stands"
summarises; the history says what happened and why.
