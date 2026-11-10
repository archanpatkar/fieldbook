# The rung, feature by feature

## Status

- landed — 2026-11-10 ([entry](../history/2026-11-10-landed.md))

## Goal

The core's rung column says from which rung each feature applies; G2 becomes "applies only what
the rung column allows for the recorded rung", which bootstrap makes too.

## Touches

- `core.md`
- `skills/fieldbook-audit/SKILL.md` (per-check rungs), `skills/fieldbook-archive/SKILL.md`,
  `skills/fieldbook-lexicon/SKILL.md`, `skills/fieldbook-parallel/SKILL.md`
- the contracts' G2, all seven

## Acceptance

- each skill's rung rule cites the column; no skill keeps its own mapping
- G2 made by all seven skills
- the gate passes
- the owner's judgement

## Steps

- Gaps from [gaps-found](../../skill-contracts/design/gaps-found.md): archive 1, audit 2–3, bootstrap 2, lexicon 6, parallel 3.

## Changed

- **Contracts:** all seven state G2 in the core's words, each citing where its skill makes it;
  archive and bootstrap, which did not make G2, now do; their Not promised lines for it are gone
- **ADRs:** none
- **Packages:** every skill's rung rule cites the core's rung table and reads the `rung` setting;
  `fieldbook-audit` names each check's rung and lets the rung win over "How we write code";
  `fieldbook-archive` gains a rung rule; `fieldbook-parallel` asks the owner when there is no gate
- **Beyond Touches:** `skills/fieldbook-decide/SKILL.md`, `skills/fieldbook-manage/SKILL.md` and
  `skills/fieldbook-bootstrap/SKILL.md`: their rung rules cite the same table, so no skill keeps
  its own mapping (the plan's acceptance asks this of every skill)
- **Not done:** none
