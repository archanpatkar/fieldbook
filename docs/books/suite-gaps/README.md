# Suite gaps

## Status

- Proposed by Archan Patkar, 2026-11-07
- Taken up: not yet
- Set aside 2026-11-07: joined into method-core and install-stamps

## Scope

- **In:** gaps that several skills share, found while writing their contracts, each settled once
  for every skill it touches:
  - [what a skill does when a step fails](plans/stop-and-report-on-failure.md)
  - [streams in a shared checkout, where the owner commits](plans/shared-checkout-streams.md)
  - [bundling the templates a fallback needs](plans/bundle-fallback-templates.md)
- **Out:** each skill's own gaps, in [skill-gaps](../skill-gaps/)

## Depends on

- ADRs: none
- Contracts: every skill contract a plan touches; each changes with its skill
- Books: [skill-contracts](../skill-contracts/), whose
  [gaps-found](../skill-contracts/design/gaps-found.md) lists every gap

## Done means

- each skill these themes touch says what it does when a step fails
- `fieldbook-parallel` has a shared-checkout mode, and says who commits when the owner does
- no fallback names a template the skill does not bundle; the gate keeps the copies identical
- each changed skill's contract changes with it, and a release carries them
- the owner's judgement

## Why

Writing the seven contracts showed the same silence in several skills: a step can fail with no
rule for what follows, a fallback can point at a template nobody bundled, and the parallel skill
has no mode for how this repository actually ran its streams. Settled skill by skill, each would
be worded differently; settled once here, each reads the same everywhere.

## Where it stands

**Landed**

- none yet

**Merged**

- none

**Taken up**

- none

**Next**

- none

**Set aside**

- [Stop and report on failure](plans/stop-and-report-on-failure.md) — moved to
  [method-core: moves and roles](../method-core/plans/moves-and-roles.md)
- [Shared-checkout streams](plans/shared-checkout-streams.md) — moved to
  [method-core: named settings](../method-core/plans/named-settings.md)
- [Bundle fallback templates](plans/bundle-fallback-templates.md) — moved to
  [install-stamps: complete installs](../install-stamps/plans/complete-installs.md)

## Rules

1. A skill's text and its contract change in the same piece; the contract describes the text.
2. A rule shared by several skills is worded identically in each, as G1–G3 are.
3. A changed rule of how we work is drafted as an ADR, `proposed`, for the owner.

## Constraints

- The owner commits.
- The changes ship together as one release, after the three plans land.

## Open questions

1. A release per plan, or one at the end? — Recommend one at the end (0.5.0: it adds a mode and
   changes rules), so repositories upgrade once.
2. Run the three plans in parallel? — Recommend in sequence: two of them touch
   `fieldbook-parallel`'s `SKILL.md`.

## History

Dated entries in `history/`, one file each: `history/<yyyy-mm-dd>-<slug>.md`. "Where it stands"
summarises; the history says what happened and why.
