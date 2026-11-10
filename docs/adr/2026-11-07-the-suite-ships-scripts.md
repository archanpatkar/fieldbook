---
status: accepted
---

# The suite ships scripts

- **Decided:** 2026-11-07, by Archan Patkar, recorded in the
  [method-core](../books/method-core/history/2026-11-07-taken-up.md) book
- **Supersedes:** none

## Context

The suite has been Markdown only. The books index script would be its first shipped code, and the
gate is already code in this repository. Code profile: declined at rung 3, since there was none.

## Decision

Skills may bundle scripts in their `scripts/` folder, as the Agent Skills format allows: Python
standard library only, each optional, its rule always stated in prose beside it. The code profile
is turned on for `scripts/` and `skills/*/scripts/`.

## Why

A script makes a rebuildable view exact and cheap; keeping each optional keeps every repository
working without Python.

## Considered options

- **Markdown only:** no code to version or test; views drift.
- **Required scripts:** exact; every repository then needs Python.

## Consequences

- Shipped scripts are versioned with the suite and checked by the gate here.
- The bootstrap reruns to turn on the code profile for scripts.
