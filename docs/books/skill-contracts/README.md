# Skill contracts

## Status

- Proposed by Archan Patkar, 2026-11-07
- Taken up: 2026-11-07, all seven plans, run in parallel
- Landed 2026-11-07

## Scope

- **In:** one contract per skill, `docs/contracts/<skill>.md`: what the merged skill guarantees,
  numbered so books and the gate can cite it
- **Out:**
  - changing any skill's behaviour: a contract describes what has merged
  - the suite-wide rules (the README's "Rules and procedures"), unless a skill guarantees them

## Depends on

- ADRs: none
- Contracts: none
- Books: [gate-check](../gate-check/), so each contract's checkable guarantees can join the gate

## Done means

- each of the seven skills has a contract, listed in the contracts README
- each guarantee holds in the skill's `SKILL.md` as merged
- the owner's judgement

## Why

The skills' promises are scattered across the README and seven `SKILL.md` files: archive runs
only on request; every skill reads the rung and does not go past it; each skill is self-contained.
Nothing says which of these a change may break. A contract per skill states them in one place, so
an edit that breaks one is caught in review and, where it can be, by the gate.

## Where it stands

**Landed**

- [`fieldbook-archive`](plans/contract-archive.md) — 2026-11-07
- [`fieldbook-audit`](plans/contract-audit.md) — 2026-11-07
- [`fieldbook-bootstrap`](plans/contract-bootstrap.md) — 2026-11-07
- [`fieldbook-decide`](plans/contract-decide.md) — 2026-11-07
- [`fieldbook-lexicon`](plans/contract-lexicon.md) — 2026-11-07
- [`fieldbook-manage`](plans/contract-manage.md) — 2026-11-07
- [`fieldbook-parallel`](plans/contract-parallel.md) — 2026-11-07

**Merged**

- none

**Taken up**

- none

**Next**

- none here; the gaps moved to [suite-gaps](../suite-gaps/) and [skill-gaps](../skill-gaps/)

**Set aside**

- none

## Rules

1. A contract states only what the skill's merged `SKILL.md` does; a wanted change is a plan in
   the book for that change, not a guarantee.
2. Guarantees are numbered (G1, G2 …) and cited by that number.
3. One contract per skill. G1–G3 are shared, in these words, wherever the skill makes them:
   - **G1 The repository holds the rules:** the skill reads the repository's own documents first,
     and uses its bundled assets only where the repository has none.
   - **G2 The rung:** the skill reads the rung in `how-we-work.md` and does not go past it.
   - **G3 Self-contained:** every file the skill needs is in its own folder; where it hands off
     to another skill, it still works alone and says what to do without it.
   The numbers are fixed: a shared guarantee the skill does not make keeps its number, marked
   "not made", and is explained under Not promised. Since 2026-11-07 the shared guarantees are
   G1–G4, as the skills' core states them, and the skill's own guarantees start at G5.

## Constraints

- The owner commits.
- No skill's text changes in this book; a gap found becomes an open question.

## Open questions

- none here. The streams found 55 gaps in the skills' text, recorded in
  [design/gaps-found.md](design/gaps-found.md); they moved to two books
  ([entry](history/2026-11-07-gaps-moved.md)):
  - [suite-gaps](../suite-gaps/): the themes shared across skills, settled first;
  - [skill-gaps](../skill-gaps/): the rest, one plan per skill.

What was asked here, kept as it was:

1. **What happens when a step fails,** unstated in archive, audit, bootstrap and manage. —
   Recommend a book that adds a stop-and-report rule to each.
2. **Running streams without worktrees,** as this book did. — Recommend a shared-checkout variant
   in `fieldbook-parallel`, for disjoint allow-lists in repositories where the owner commits.
3. **Fallbacks that run out** (decide, parallel and lexicon bundle no template they need). —
   Recommend bundling them, kept identical by the gate.
4. **The rest,** skill by skill. — Recommend one book per skill, taking its list from the design
   file.

## History

Dated entries in `history/`, one file each: `history/<yyyy-mm-dd>-<slug>.md`. "Where it stands"
summarises; the history says what happened and why.
