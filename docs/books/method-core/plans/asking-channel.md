# Asking through the harness

## Status

- landed — 2026-11-10 ([entry](../history/2026-11-10-landed.md))

## Goal

`AGENTS.md`'s "How we ask for judgment" names the channel: the harness's structured question
tool when the person is present, else the numbered list, never both; the book holds the question
and the entry the answer.

## Touches

- `skills/fieldbook-bootstrap/assets/AGENTS-sections.md`: the asking-judgment section
- `skills/fieldbook-bootstrap/SKILL.md` §2 and `references/teaching.md`: asking by rung in batches
  the tool allows
- `skills/fieldbook-parallel/assets/stream-brief.md`: background agents record and stop
- this repository's `AGENTS.md` through the upgrade

## Acceptance

- skills name the capability, never a tool
- the bootstrap's own questions follow the rule
- the gate passes
- the owner's judgement

## Steps

- Apply ADR [ask through the harness](../../../adr/2026-11-07-ask-through-the-harness-when-the-person-is-there.md).

## Changed

- **Contracts:** bootstrap G7 (questions through the tool, else numbered), parallel G14 (a stream
  never asks through a tool)
- **ADRs:** [ask through the harness](../../../adr/2026-11-07-ask-through-the-harness-when-the-person-is-there.md),
  applied
- **Packages:** `fieldbook-bootstrap` (`assets/AGENTS-sections.md`'s asking-judgment section,
  `SKILL.md` §2, `references/teaching.md`), `fieldbook-parallel` (`assets/stream-brief.md`)
- **Beyond Touches:** none
- **Not done:** this repository's own `AGENTS.md` takes the new section through the bootstrap
  upgrade at the release, as its Touches said
