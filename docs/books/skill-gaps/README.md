# Skill gaps

## Status

- Proposed by Archan Patkar, 2026-11-07
- Taken up: not yet
- Proposed; six plans, one per skill, none taken up

## Scope

- **In:** each skill's own gaps, the ones no shared cause explains, one plan per skill:
  - [`fieldbook-archive`](plans/fieldbook-archive.md): 3 gaps
  - [`fieldbook-audit`](plans/fieldbook-audit.md): 3 gaps
  - [`fieldbook-bootstrap`](plans/fieldbook-bootstrap.md): 4 gaps
  - [`fieldbook-decide`](plans/fieldbook-decide.md): 3 gaps
  - [`fieldbook-lexicon`](plans/fieldbook-lexicon.md): 1 gap
  - [`fieldbook-parallel`](plans/fieldbook-parallel.md): 1 gap
- **Out:** gaps with a shared cause, in [method-core](../method-core/) and
  [install-stamps](../install-stamps/)

## Depends on

- ADRs: none
- Contracts: each skill's, changed with it
- Books: [skill-contracts](../skill-contracts/), whose
  [gaps-found](../skill-contracts/design/gaps-found.md) lists every gap;
  [method-core](../method-core/) and [install-stamps](../install-stamps/), which go first

## Done means

- each gap is fixed, or set aside with why
- each changed skill's contract changes with it
- the owner's judgement

## Why

Of the 55 gaps the contracts found, about 15 belong to one skill each and share no cause: a finding
with no tier, links a moved book breaks, a step that does not match its asset. Fixed per skill, they
are small and independent. The rest have shared causes and moved to method-core and install-stamps.

## Where it stands

**Landed**

- none yet

**Merged**

- none

**Taken up**

- none

**Next**

- [`fieldbook-archive`](plans/fieldbook-archive.md)
- [`fieldbook-audit`](plans/fieldbook-audit.md)
- [`fieldbook-bootstrap`](plans/fieldbook-bootstrap.md)
- [`fieldbook-decide`](plans/fieldbook-decide.md)
- [`fieldbook-lexicon`](plans/fieldbook-lexicon.md)
- [`fieldbook-parallel`](plans/fieldbook-parallel.md)

**Set aside**

- [`fieldbook-manage`](plans/fieldbook-manage.md) — every gap had a shared cause; moved to
  [method-core](../method-core/)

## Rules

1. A skill's text and its contract change in the same piece.
2. A gap may be set aside, with why, in the plan's Changed; not every recommendation must be taken.

## Constraints

- The owner commits.
- No plan here starts until [method-core](../method-core/) and [install-stamps](../install-stamps/)
  land: their changes rewrite the text these fixes would touch.

## Open questions

1. Run the six plans in parallel? — Recommend yes, once method-core and install-stamps land: each
   touches one skill and its contract, so their Touches don't overlap.
2. Ship in 0.5.0 or a later release? — Recommend a later one: 0.5.0 already changes rules.

## History

Dated entries in `history/`, one file each: `history/<yyyy-mm-dd>-<slug>.md`. "Where it stands"
summarises; the history says what happened and why.
