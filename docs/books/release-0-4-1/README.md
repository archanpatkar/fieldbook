# Release 0.4.1

## Status

- Proposed by Archan Patkar, 2026-11-07
- Taken up: 2026-11-07, [bump-to-0-4-1](plans/bump-to-0-4-1.md)
- Landed 2026-11-07

## Scope

- **In:**
  - the suite's version, in every `SKILL.md`, the `AGENTS.md` section markers the bootstrap
    writes, and the README
  - upgrading this repository's own setup to the new version, with the bootstrap
- **Out:**
  - any change to the skills' behaviour: 0.4.1 ships what
    [books-index-taken-up](../books-index-taken-up/) landed, and nothing else

## Depends on

- ADRs: none
- Contracts: none
- Books: [books-index-taken-up](../books-index-taken-up/), [how we work](../how-we-work/)

## Done means

- every version string the suite carries reads 0.4.1, and no 0.4.0 is left outside history
- a bootstrap rerun here finds the markers at v0.4.1 and nothing to change
- the owner's judgement

## Why

The books index template gained a Taken up section, and the Take up and Land moves now say where a
book's line goes. The README's Versioning rule is one version for the suite, changed together, so a
rerun of the bootstrap can tell which version a repository's docs came from. A patch release: one
section added, no rule of how we work changed.

## Where it stands

**Landed**

- [Bump to 0.4.1](plans/bump-to-0-4-1.md) — 2026-11-07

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
2. History entries keep the version they were written under.

## Constraints

- The owner commits, and tags the release if tags are wanted.

## Open questions

- none. A changelog: not kept; each release's book is its changelog
  ([entry](history/2026-11-07-landed.md)).

## History

Dated entries in `history/`, one file each: `history/<yyyy-mm-dd>-<slug>.md`. "Where it stands"
summarises; the history says what happened and why.
