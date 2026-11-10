# The books index as a view

## Status

- landed — 2026-11-10 ([entry](../history/2026-11-10-landed.md))

## Goal

The books index is rebuilt from the books' Status lines, by rule; `fieldbook-manage` bundles an
optional script that does it; the gate checks the script against the rule.

## Touches

- `skills/fieldbook-manage/` (`SKILL.md`, `assets/books/README.md`, `scripts/` new)
- `skills/fieldbook-bootstrap/assets/docs/books/README.md`
- `scripts/check.py`: the script's output, and the view checks
- `AGENTS.md` through the bootstrap: the code profile for scripts

## Acceptance

- the script uses only Python's standard library, and rebuilds this repository's index exactly
- the gate checks each book's Status, Where it stands and index line against its latest move
- the gate passes
- the owner's judgement

## Steps

- Apply ADRs [the index is a view](../../../adr/2026-11-07-the-books-index-is-a-rebuildable-view.md) and
  [the suite ships scripts](../../../adr/2026-11-07-the-suite-ships-scripts.md).

## Changed

- **Contracts:** manage G25 (the books index is a view)
- **ADRs:** [the index is a view](../../../adr/2026-11-07-the-books-index-is-a-rebuildable-view.md)
  and [the suite ships scripts](../../../adr/2026-11-07-the-suite-ships-scripts.md), applied
- **Packages:** `fieldbook-manage` (`scripts/books_index.py`, new; the index rule in `SKILL.md`;
  the index template's note), the bootstrap's copy of the index template, `scripts/check.py` (two
  checks: the index is what the books say; each plan's Status matches its entry's kind)
- **Beyond Touches:** `docs/books/README.md`, rebuilt by the script and given the template's note;
  `docs/books/skill-gaps/` (an entry and a Status link), for the mismatch the new check found
- **Not done:** the gate checks plans' Status against their entries, but a book's Where it stands
  only through the index it feeds. The code profile for scripts, which the ADR asks for, comes
  with the bootstrap rerun at the release: it asks the profile's language questions
