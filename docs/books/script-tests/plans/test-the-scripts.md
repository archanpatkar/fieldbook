# Test the scripts

## Status

- landed — 2026-11-10 ([entry](../history/2026-11-10-landed.md))

## Goal

Each of the three scripts has tests of its rules, and the gate runs them.

## Touches

- `tests/` (new): `test_check.py`, `test_books_index.py`, `test_stamps.py`
- `scripts/check.py`: a check that runs the tests

## Acceptance

- one test per rule, by the code profile: invariants, not implementations
- each test builds what it needs in a temporary folder; none touches the repository
- the gate runs the tests and fails when one does
- the owner's judgement

## Steps

- `stamps.py`: stamp then check is unedited; an edit is edited; restamping keeps one stamp; the
  hash equals the shell fallback's definition; section hashes, and an edit marks one section only.
- `books_index.py`: the summary rule's four states; a set-aside book leaves the index; rebuilding
  twice changes nothing; `--check` fails on a stale index.
- `check.py`: each check fails on a repository broken for it, and passes on one that is not.

## Changed

- **Contracts:** none
- **ADRs:** none
- **Packages:** `tests/` (new: 26 tests across the three scripts); `scripts/check.py` (a seventh
  check, which runs them)
- **Beyond Touches:** `.gitignore`: Python's `__pycache__/`, which running the tests creates
- **Not done:** none
