# Write the core page

## Status

- landed — 2026-11-10 ([entry](../history/2026-11-10-landed.md))

## Goal

One page, `core.md`, holds what must read the same in every skill: the move table, the roles, the
named settings, the shared guarantees G1–G4, the rung column and where the docs live. Canonical in
`fieldbook-bootstrap`, copied to every skill, identical by the gate.

## Touches

- `skills/fieldbook-bootstrap/references/core.md` (new), and its copy in each skill's
  `references/`
- `scripts/check.py`: the copies in `COPIES`
- every `SKILL.md`: cite the core instead of re-describing it
- `docs/contracts/`: G1–G4 cite the core

## Acceptance

- every skill's copy identical; every `SKILL.md` cites it where it used its own wording
- the docs root resolved once: from `AGENTS.md`'s markers, else `docs/`
- the gate passes
- the owner's judgement

## Steps

- Gaps from [gaps-found](../../skill-contracts/design/gaps-found.md): decide 2, lexicon 2 (docs root); audit 6 (terms); the "Why"
  pointers, archive 10, audit 7, decide 8.
- Draft the page from the [design](../design/core-design.md); settle new terms (move, role, view)
  in the lexicon first.

## Changed

- **Contracts:** all seven name their skill's core as their shared rules
- **ADRs:** none applied here; the core states what the six accepted ADRs decided
- **Packages:** `skills/*/references/core.md` (new, seven identical copies); every `SKILL.md`
  gains a Shared rules line; five "Why" pointers name `why.md` and say it is optional;
  `fieldbook-audit` defines "one small fix", the Status line and where explorations live
- **Beyond Touches:** `skills/fieldbook-bootstrap/SKILL.md`'s list of references names the core
  (the canonical copy is bootstrap's, so its own list should say so)
- **Not done:** the skills still describe moves, rungs and failure in their own words; the next
  three plans replace those with the core's
