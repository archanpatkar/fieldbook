# Skill gaps

## Status

- Proposed by Archan Patkar, 2026-11-07
- Taken up: 2026-11-10, six plans; after [script-tests](../script-tests/)
- Landed 2026-11-10

## Scope

- **In:** each skill's own gaps, the ones no shared cause explains, one plan per skill:
  - [`fieldbook-archive`](plans/fieldbook-archive.md): 2 gaps
  - [`fieldbook-audit`](plans/fieldbook-audit.md): 3 gaps
  - [`fieldbook-bootstrap`](plans/fieldbook-bootstrap.md): 3 gaps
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

- [`fieldbook-archive`](plans/fieldbook-archive.md) — 2026-11-10
- [`fieldbook-audit`](plans/fieldbook-audit.md) — 2026-11-10
- [`fieldbook-bootstrap`](plans/fieldbook-bootstrap.md) — 2026-11-10
- [`fieldbook-decide`](plans/fieldbook-decide.md) — 2026-11-10
- [`fieldbook-lexicon`](plans/fieldbook-lexicon.md) — 2026-11-10
- [`fieldbook-parallel`](plans/fieldbook-parallel.md) — 2026-11-10

**Merged**

- none

**Taken up**

- none

**Next**

- none

**Set aside**

- [`fieldbook-manage`](plans/fieldbook-manage.md) — every gap had a shared cause; moved to
  [method-core](../method-core/)

## Rules

1. A skill's text and its contract change in the same piece.
2. A gap may be set aside, with why, in the plan's Changed; not every recommendation must be taken.

## Constraints

- The owner commits.
- No plan here starts until [script-tests](../script-tests/) lands.
- A stream's branch is deleted only with the owner's permission.

## Open questions

- none. Shipped as [0.5.1](../release-0-5-1/).

Settled at take-up ([entry](history/2026-11-10-taken-up.md)): run in parallel, in the shared checkout,
after script-tests.

## History

Dated entries in `history/`, one file each: `history/<yyyy-mm-dd>-<slug>.md`. "Where it stands"
summarises; the history says what happened and why.
