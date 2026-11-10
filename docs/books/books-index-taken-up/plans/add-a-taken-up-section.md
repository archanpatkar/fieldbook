# Add a Taken up section to the books index

## Status

- landed — 2026-11-07 ([entry](../history/2026-11-07-landed.md))

## Goal

The books index gets a **Taken up** section for books taken up or merged with nothing landed, and
`fieldbook-manage` says when a book's line moves there and out again.

## Touches

- `skills/fieldbook-manage/assets/books/README.md`
- `skills/fieldbook-bootstrap/assets/docs/books/README.md`
- `skills/fieldbook-manage/SKILL.md`: the Take up and Land moves
- `docs/books/README.md`
- this book

## Acceptance

- both template copies have the section between Partly landed and Proposed, and stay identical
- Take up moves a book's line to **Taken up**; Land moves it to **Partly landed** or **Landed**
- this repository's index lists this book under **Taken up**
- the owner's judgement

## Steps

- Add the section, with a one-line description, to both templates and to `docs/books/README.md`.
- Update the Take up and Land moves in `fieldbook-manage`.
- Check that the copies match and the links resolve.

## Changed

- **Contracts:** none
- **ADRs:** none
- **Packages:** `skills/fieldbook-manage/`, `skills/fieldbook-bootstrap/assets/`
- **Beyond Touches:** none
- **Not done:** the version stays 0.4.0; a release is open question 1
