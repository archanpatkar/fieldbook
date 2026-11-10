# Close the `fieldbook-bootstrap` gaps

## Status

- landed — 2026-11-10 ([entry](../history/2026-11-10-landed.md))

## Goal

`fieldbook-bootstrap`'s own gaps are each fixed or set aside with why.

## Touches

- `skills/fieldbook-bootstrap/`
- `docs/contracts/fieldbook-bootstrap.md`

## Acceptance

- each gap in its list is fixed, or set aside with why
- the contract describes the changed text
- the gate passes
- the owner's judgement

## Steps

- Take, from [`fieldbook-bootstrap`](../../skill-contracts/design/gaps-found.md#fieldbook-bootstrap): gap 6, findings the survey
  settled are listed in the step 3 plan and confirmed there; gap 8, Fieldbook sections keep the
  fixed order among themselves, after the repository's own text; gap 9, "several contexts" stops
  only that rung's migration, stated in `SKILL.md` §1.
- Update the contract to match.
- Closed before take-up: gap 5 (a question with no default): closed by method-core's asking-channel plan.

## Changed

- **Contracts:** `fieldbook-bootstrap`: G24 (settled findings confirmed in the plan), G25 (sections keep their fixed order), G26 (several contexts stop one migration); G7, G9 and G11 adjusted
- **ADRs:** none
- **Packages:** `skills/fieldbook-bootstrap/`, text only
- **Beyond Touches:** none
- **Not done:** none
