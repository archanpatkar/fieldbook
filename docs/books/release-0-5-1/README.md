# Release 0.5.1

## Status

- Proposed by Archan Patkar, 2026-11-10
- Taken up: 2026-11-10, [bump-to-0-5-1](plans/bump-to-0-5-1.md)
- Landed 2026-11-10

## Scope

- **In:** the suite's version, in every `SKILL.md`, the section markers and the README
- **Out:** this repository's upgrade, in the [how we work](../how-we-work/) book

## Depends on

- ADRs: none
- Contracts: none
- Books: [skill-gaps](../skill-gaps/), [script-tests](../script-tests/)

## Done means

- every version string the suite carries reads 0.5.1
- the bootstrap upgrades this repository by stamps, with no question needed
- the owner's judgement

## Why

0.5.1 carries what [skill-gaps](../skill-gaps/) landed: fourteen gaps closed across six skills,
wording and small rules, none changing how we work; and the scripts' tests, which ship with the
repository, not the skills. A patch release.

## Where it stands

**Landed**

- [Bump to 0.5.1](plans/bump-to-0-5-1.md) — 2026-11-10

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

## Constraints

- The owner commits, and tags the release if tags are wanted.

## Open questions

- none

## History

Dated entries in `history/`, one file each: `history/<yyyy-mm-dd>-<slug>.md`. "Where it stands"
summarises; the history says what happened and why.
