# Moves, roles and failure

## Status

- landed — 2026-11-10 ([entry](../history/2026-11-10-landed.md))

## Goal

The move table: each move's target (book or plan), the role that may make it, what it requires,
what it leads to, its entry kind and its index section; the summary rule from plan states to a
book's state; the `delegated` move; G4, stop and report when a move's requirement fails.

## Touches

- `core.md` (from [core-page](core-page.md))
- `skills/fieldbook-manage/SKILL.md` and its history-entry template: entry kinds, the time in
  Status
- `skills/fieldbook-archive/`, `skills/fieldbook-audit/`, `skills/fieldbook-bootstrap/`,
  `skills/fieldbook-decide/`, `skills/fieldbook-lexicon/`: their moves and failure rules
- their contracts

## Acceptance

- merging requires no Blocking finding
- every entry kind is a move, and every move has a kind
- each skill's Failures section names G4; no "not stated" left for a failed step
- the gate passes
- the owner's judgement

## Steps

- Gaps from [gaps-found](../../skill-contracts/design/gaps-found.md): archive 3–5, audit 1 (the Blocking part), bootstrap 7,
  decide 1, 5 and 7, lexicon 3–4, manage 1, 3–4, 6–7.
- Apply ADRs [the owner is a role](../../../adr/2026-11-07-the-owner-is-a-role.md) and
  [moves are ordered by time](../../../adr/2026-11-07-moves-are-ordered-by-time.md).

## Changed

- **Contracts:** all seven gain the shared G4, and every skill's own guarantees now start at G5;
  archive, audit, bootstrap, decide, lexicon and manage cite where their text makes G4; audit
  gains G15 (Blocking stops a merge), lexicon G15 (every gap has a home), manage G18–G22 (entries
  carry the move, history never rewritten, delegation, a clean audit to merge, an offer is not a
  move); decide's G7, G9 and G12 follow its changed text; parallel's G4 is marked not made yet
- **ADRs:** [the owner is a role](../../../adr/2026-11-07-the-owner-is-a-role.md) and
  [moves are ordered by time](../../../adr/2026-11-07-moves-are-ordered-by-time.md), applied
- **Packages:** `fieldbook-manage` (moves, the delegate move, entries' time and kind, history
  never rewritten, merge requirements); both history-entry templates; `fieldbook-archive`,
  `fieldbook-audit`, `fieldbook-bootstrap`, `fieldbook-decide`, `fieldbook-lexicon` (failure rules)
- **Beyond Touches:** `docs/books/skill-contracts/README.md`, Rule 3: the shared guarantees grew
  to four, so its numbering rule changed (a one-line entry there links here)
- **Not done:** `fieldbook-parallel`'s failure rule moves with its shared-checkout mode, in
  [named-settings](named-settings.md)
