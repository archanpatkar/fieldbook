# Named settings, and the shared-checkout mode

## Status

- landed — 2026-11-10 ([entry](../history/2026-11-10-landed.md))

## Goal

`how-we-work.md`'s choices become named settings the bootstrap asks for and every skill reads,
`committer` among them; `fieldbook-parallel` gains a shared-checkout mode those settings select.

## Touches

- `skills/fieldbook-bootstrap/` (`SKILL.md`, `references/teaching.md`, `assets/docs/how-we-work.md`)
- `skills/fieldbook-parallel/` (`SKILL.md`, `assets/stream-brief.md`)
- `skills/fieldbook-manage/SKILL.md`: who commits, defaults when settings are missing
- their contracts; this repository's `docs/how-we-work.md` through the upgrade

## Acceptance

- the bootstrap asks every setting; each skill reads settings by key
- the shared-checkout mode: disjoint allow-lists, no stream commits, the coordinator reviews, the
  committer commits
- the gate passes
- the owner's judgement

## Steps

- Gaps from [gaps-found](../../skill-contracts/design/gaps-found.md): archive 6, manage 2 and 5, parallel 1–2.
- Apply ADR [choices are named settings](../../../adr/2026-11-07-choices-are-named-settings.md).

## Changed

- **Contracts:** parallel (G4 now made; G6, G7 and G11 by mode; G22 the mode follows the settings;
  G23 settings by key), manage (G8 the coordinating session writes; G23 committing follows the
  committer; G24 missing settings take defaults), bootstrap (G13 every answer a named setting; G19
  prose choices rewritten on upgrade)
- **ADRs:** [choices are named settings](../../../adr/2026-11-07-choices-are-named-settings.md),
  applied
- **Packages:** `fieldbook-bootstrap` (`SKILL.md`, `references/teaching.md`: owners, committer,
  coordinator; `assets/docs/how-we-work.md`: choices as settings), `fieldbook-parallel`
  (`SKILL.md`, `assets/stream-brief.md`: the shared-checkout mode and its failure rule),
  `fieldbook-manage` (settings by key, defaults, who commits), `fieldbook-archive` ("one change"
  cites the core)
- **Beyond Touches:** `skills/fieldbook-archive/SKILL.md`, one phrase: archive 6 was this plan's
  gap
- **Not done:** this repository's own `docs/how-we-work.md` takes the settings form through the
  bootstrap upgrade at the release, as its Touches said
