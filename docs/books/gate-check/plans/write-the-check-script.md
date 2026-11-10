# Write the check script

## Status

- landed — 2026-11-07 ([entry](../history/2026-11-07-landed.md))

## Goal

`python3 -I scripts/check.py` checks that relative links resolve, template copies are identical, the
suite has one version, and no placeholders are left in the installed docs.

## Touches

- `scripts/check.py`
- `docs/how-we-work.md`: the gate command line
- this book, the books index

## Acceptance

- the gate passes on this repository
- each check fails on a copy of the repository broken for it, naming the file
- the owner's judgement

## Steps

- Write the four checks, one function each, and a main that runs them all.
- Run it here; break a scratch copy four ways and run it there.

## Changed

- **Contracts:** none
- **ADRs:** none
- **Packages:** `scripts/` (new)
- **Beyond Touches:** none
- **Not done:** CI (open question 1)
